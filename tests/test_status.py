from datetime import date

from sklegal import lint as L
from sklegal.parse import Version
from sklegal.status import spent_amendment, status

TODAY = date(2026, 12, 13)


def V(v, f, t=None):
    return Version(version=v, valid_from=date.fromisoformat(f) if f else None,
                   valid_to=date.fromisoformat(t) if t else None, amended_by=None)


def test_status_in_force_with_scheduled_end():
    hist = [V("vyhlasene_znenie", None), V("20241101", "2024-11-01", "2025-12-31"),
            V("20260101", "2026-01-01", "2027-06-30")]
    st = status(hist, {"Predpis je zrušený": ["260/2026"]}, TODAY)
    # The repealing act is published but not yet effective: still in force.
    assert st["in_force"] and st["ends_on"] == "2027-06-30" and st["repealed_by"] == ["260/2026"]


def test_status_repealed_and_not_yet_effective():
    assert not status([V("20240101", "2024-01-01", "2024-03-31")], None, TODAY)["in_force"]
    st = status([V("20270701", "2027-07-01")], None, TODAY)
    assert not st["in_force"] and st["starts_on"] == "2027-07-01"


def test_status_without_dated_versions_uses_relations():
    assert status([V("vyhlasene_znenie", None)], {}, TODAY)["in_force"]
    assert not status([V("vyhlasene_znenie", None)], {"Predpis je zrušený": ["1/2025"]}, TODAY)["in_force"]


def test_spent_amendment():
    gone = {"in_force": False, "ends_on": "2024-03-31"}
    live = {"in_force": True, "ends_on": None}
    future = {"in_force": False, "ends_on": None, "starts_on": "2027-01-01"}
    assert spent_amendment(True, {"474/2023": gone})
    assert not spent_amendment(True, {"474/2023": gone, "5/2020": live})
    assert not spent_amendment(True, {"5/2020": future})
    assert not spent_amendment(False, {"474/2023": gone})
    assert not spent_amendment(True, {})


def _rec(**kw):
    r = {"id": "1/2025", "kind": "nariadenie", "in_force": True, "index_title": "",
         "regulation": {"preamble": "", "relations": {}},
         "citations": [{"target": "40/1964", "anchor": "paragraf-449.odsek-2", "text": "", "label": "§ 449 ods. 2",
                        "checks": [{"version": "20241101", "found": True, "unit_text": "",
                                    "lead_texts": [], "paragraf_text": ""}]}],
         "acts": {"40/1964": {"status": {"in_force": True, "ends_on": "2027-06-30", "repealed_by": ["260/2026"]}}},
         "status": {"in_force": True, "ends_on": None}}
    r.update(kw)
    return r


def _codes(r):
    return {(f.code, f.severity) for f in L.lint_record(r)}


def test_lint_scheduled_repeal():
    assert ("BASIS_REPEAL_SCHEDULED", "low") in _codes(_rec())
    # Regulation repealed together with its basis: informational only.
    assert ("BASIS_REPEAL_SCHEDULED", "info") in _codes(_rec(status={"in_force": True, "ends_on": "2027-06-30"}))
    # An amendment ends with the act it amends (11/2025 amends 87/1995, repealed with the Civil Code).
    assert ("BASIS_REPEAL_SCHEDULED", "info") in _codes(_rec(amends={"87/1995": {"in_force": True, "ends_on": "2027-06-30"}}))


def test_lint_act_repealed_and_spent_amendment():
    r = _rec(acts={"40/1964": {"status": {"in_force": False, "ends_on": "2026-06-30", "repealed_by": []}}})
    assert ("BASIS_ACT_REPEALED", "medium") in _codes(r)
    r = _rec(in_force=False, spent_amendment=True, amends={"474/2023": {}})
    codes = _codes(r)
    assert ("AMENDMENT_SPENT", "info") in codes and not any(c.startswith("BASIS_") for c, _ in codes)


def test_lint_carried_over():
    st = {"in_force": False, "ends_on": "2026-06-11", "repealed_by": ["69/2026"], "carried_over_by": ["69/2026"]}
    codes = _codes(_rec(acts={"40/1964": {"status": st}}))
    assert ("BASIS_CARRIED_OVER", "info") in codes and ("BASIS_ACT_REPEALED", "medium") not in codes


def test_carry_over_found_in_sibling_act(tmp_path):
    from sklegal.corpus import CorpusBuilder
    from sklegal.slovlex import SlovLex
    page = ("<html><body><div>(23) Do nadobudnutia účinnosti vykonávacích právnych predpisov vydaných na základe "
            "tohto zákona, najneskôr do 31. marca 2027 zostávajú v platnosti a účinnosti a) vyhláška Ministerstva "
            "životného prostredia Slovenskej republiky č. 453/2000 Z. z., ktorou sa vykonávajú niektoré "
            "ustanovenia stavebného zákona</div></body></html>")
    (tmp_path / "static__SK__ZZ__2025__25__20251101.html.html").write_text(page, encoding="utf-8")
    (tmp_path / "static__SK__ZZ__2024__9__20240101.html.html").write_text(
        "<html><body>č. 453/2000 Z. z. sa mení takto</body></html>", encoding="utf-8")
    cb = CorpusBuilder(SlovLex(cache_dir=tmp_path), out_dir=tmp_path / "records")
    assert cb.carried_over_in_cache(["38/2025", "453/2000"], exclude={"200/2022"}) == ["25/2025"]


def test_delegation_match_finds_moved_and_reworded_clause():
    import lxml.html
    from sklegal.corpus import delegation_match
    html = """<html><body>
    <div id="paragraf-59.odsek-1" class="odsek"><div class="text">(1) Všeobecne záväzný právny predpis, ktorý vydá
      ministerstvo investícií, ustanoví</div>
      <div id="paragraf-59.odsek-1.pismeno-a" class="pismeno"><div class="text">a) jednotný formát elektronických správ,</div></div>
    </div>
    <div id="paragraf-59.odsek-2" class="odsek"><div class="text">(2) Všeobecne záväzný právny predpis, ktorý môže vydať
      ministerstvo investícií, ustanoví podrobnosti o</div>
      <div id="paragraf-59.odsek-2.pismeno-a" class="pismeno"><div class="text">a) uznaných spôsoboch autorizácie a o ich použití,</div></div>
    </div></body></html>"""
    m = delegation_match(lxml.html.fromstring(html), "j) uznané spôsoby autorizácie podľa § 23 ods. 2.")
    assert m["anchor"] == "paragraf-59.odsek-2.pismeno-a" and m["score"] >= 0.75


def test_lint_gone_provision_carried_over():
    c = {"target": "131/2002", "anchor": "paragraf-108a.odsek-9", "text": "", "label": "§ 108a ods. 9",
         "checks": [{"version": "20200901", "found": True, "unit_text": "x", "lead_texts": [], "paragraf_text": ""}],
         "current_found": False, "current_version": "20250201", "current_best_match": {"ratio": 0.59}}
    r = _rec(citations=[c], acts={}, carried_over_by=["172/2005"])
    codes = _codes(r)
    assert ("BASIS_CARRIED_OVER", "info") in codes and ("BASIS_GONE_WHILE_IN_FORCE", "medium") not in codes
