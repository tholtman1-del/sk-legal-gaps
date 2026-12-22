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


def test_generic_carry_over_names_the_section():
    from sklegal.corpus import generic_carry_over
    text = ("§ 165i Prechodné ustanovenia k úpravám účinným od 1. januára 2020 (1) Vzory tlačív daňových priznaní "
            "ustanovených podľa § 15 v znení účinnom do 31. decembra 2019 zostávajú v platnosti pre príslušné "
            "zdaňovacie obdobia. (2) Ustanovenie § 155 ods. 1 písm. e) sa použije na uloženie sankcie.")
    assert "zostávajú v platnosti" in generic_carry_over(text, "paragraf-15.odsek-5")
    assert generic_carry_over(text, "paragraf-155.odsek-1") is None
    assert generic_carry_over(text, "paragraf-1") is None


def _vyhl(checks, **kw):
    c = {"target": "563/2009", "anchor": "paragraf-15.odsek-5", "text": "", "label": "§ 15 ods. 5", "checks": checks}
    c.update(kw)
    return _rec(kind="vyhlaska", citations=[c], acts={"563/2009": {"status": {"in_force": True, "ends_on": None}}})


OLD = {"version": "20190701", "found": True, "lead_texts": [], "paragraf_text": "",
       "unit_text": "(5) Vzory tlačív daňových priznaní ustanoví ministerstvo všeobecne záväzným právnym predpisom."}
NEW = {"version": "20200101", "found": True, "lead_texts": [], "paragraf_text": "",
       "unit_text": "(5) Vzory tlačív daňových priznaní určí ministerstvo a uverejní ich na svojom webovom sídle."}


def test_lint_delegation_changed_before_effect():
    assert ("DELEGATION_CHANGED_BEFORE_EFFECT", "medium") in _codes(_vyhl([OLD, NEW]))
    kept = _vyhl([OLD, NEW], generic_carry_over="… podľa § 15 v znení účinnom do 31. decembra 2019 zostávajú v platnosti")
    assert ("DELEGATION_CHANGED_BEFORE_EFFECT", "info") in _codes(kept)
    assert not any(c == "CITED_PROVISION_NOT_ENABLING" for c, _ in _codes(kept))


def test_lint_not_enabling_but_co_cited_with_enabling_provision():
    r = _vyhl([NEW])
    r["citations"].append({"target": "563/2009", "anchor": "paragraf-22", "text": "", "label": "§ 22",
                           "checks": [OLD | {"version": "20200101"}]})
    assert ("CITED_PROVISION_NOT_ENABLING", "low") in _codes(r)
    assert ("CITED_PROVISION_NOT_ENABLING", "medium") in _codes(_vyhl([NEW]))


def test_lint_gone_basis_of_amendment_points_to_base():
    r = _vyhl([OLD], current_found=False, current_version="20260101")
    assert ("BASIS_GONE_WHILE_IN_FORCE", "medium") in _codes(r)
    r.update(is_amendment=True, amends={"161/2016": {"in_force": True, "ends_on": None}})
    assert ("AMENDMENT_BASIS_GONE", "low") in _codes(r)


def test_triage_downgrades_cleared_records():
    fl = L.lint_record(_vyhl([OLD], current_found=False, current_version="20260101"))
    out = L.apply_triage(fl, {"verdict": "spent", "note": "time-limited"})
    assert {f.severity for f in out} == {"info"} and out[-1].code == "TRIAGED"
    out = L.apply_triage(fl, {"verdict": "candidate", "note": "x"})
    assert ("BASIS_GONE_WHILE_IN_FORCE", "medium") in {(f.code, f.severity) for f in out}


def test_lint_repealed_act_among_several_bases_is_low():
    r = _rec(citations=[
        {"target": "99/1963", "anchor": "paragraf-374.odsek-1", "text": "", "label": "§ 374 ods. 1", "checks": []},
        {"target": "757/2004", "anchor": "paragraf-92.odsek-1", "text": "", "label": "§ 92 ods. 1", "checks": []}],
        acts={"99/1963": {"status": {"in_force": False, "ends_on": "2016-06-30", "repealed_by": ["160/2015"]}},
              "757/2004": {"status": {"in_force": True, "ends_on": None}}})
    assert ("BASIS_ACT_REPEALED", "low") in _codes(r)
    r["acts"]["757/2004"]["status"]["in_force"] = False
    r["acts"]["757/2004"]["status"]["ends_on"] = "2020-01-01"
    assert ("BASIS_ACT_REPEALED", "medium") in _codes(r)


def test_lint_collective_agreement_extension_is_informational():
    r = _vyhl([NEW], current_found=False, current_version="20250701")
    r.update(kind="vynos", index_title="Výnos … o rozšírení záväznosti kolektívnej zmluvy vyššieho stupňa")
    assert _codes(r) == {("COLLECTIVE_AGREEMENT_EXTENSION", "info")}


def test_text_citations_added_for_unlinked_acts():
    from sklegal.parse import citations_from_text
    pre = ("podľa § 374 ods. 1 zákona č. 99/1963 Zb. Občiansky súdny poriadok, § 92 ods. 1 zákona č. 757/2004 Z. z. "
           "o súdoch a § 561 ods. 1 zákona č. 301/2005 Z. z. Trestný poriadok ustanovuje:")
    got = {(c.target, c.anchor) for c in citations_from_text(pre)}
    assert ("757/2004", "paragraf-92.odsek-1") in got and ("301/2005", "paragraf-561.odsek-1") in got


def test_keep_clause_in_list_with_time_limit():
    from sklegal.corpus import _add_months, keep_clause
    text = ("(11) Súhlas zostáva v platnosti. (12) Do nadobudnutia účinnosti vykonávacích právnych predpisov vydaných na "
            "základe tohto zákona zostávajú v platnosti a účinnosti, najneskôr však do šiestich mesiacov odo dňa "
            "účinnosti tohto zákona a) Opatrenie " + "x " * 400 + "h) Vyhláška Ministerstva vnútra Slovenskej "
            "republiky č. 91/2013 Z. z., ktorou sa ustanovujú podrobnosti. (13) Iné.")
    cl = keep_clause(text, 91, 2013)
    assert cl and cl["months"] == 6 and "(13)" not in cl["text"]
    assert keep_clause("(1) Zrušuje sa vyhláška č. 91/2013 Z. z. (2) Iné zostáva v platnosti.", 91, 2013) is None
    assert keep_clause("zostáva v platnosti najneskôr do 31. marca 2027 vyhláška č. 453/2000 Z. z.", 453, 2000)["date"] \
        == "2027-03-31"
    assert str(_add_months(date(2022, 2, 1), 6)) == "2022-07-31"


def test_lint_expired_carry_over():
    r = _rec(carried_over_by=["452/2021"], carry_over_until={"452/2021": "2022-07-31"})
    assert _codes(r) == {("CARRY_OVER_EXPIRED", "info")}


def test_keep_clause_platne_a_ucinne_do_date():
    from sklegal.corpus import keep_clause
    text = ("(3) Vyhláška Úradu č. 189/2011 Z. z. o rozsahu cenovej regulácie a vyhláška č. 216/2011 Z. z. vydané podľa "
            "doterajšieho predpisu zostávajú platné a účinné do 31. decembra 2013. (4) Úrad vydá predpis.")
    assert keep_clause(text, 216, 2011)["date"] == "2013-12-31"


def test_lint_missing_only_from_consolidations():
    r = _vyhl([NEW | {"found": False}], found_in_published=True, published_text="(6) … ustanoví … predpis")
    assert ("CITED_PROVISION_NOT_CONSOLIDATED", "low") in _codes(r)
    assert ("CITED_PROVISION_MISSING", "high") in _codes(_vyhl([NEW | {"found": False}]))


def test_repeal_index_reads_repealer_relations(tmp_path):
    from sklegal.corpus import CorpusBuilder
    from sklegal.slovlex import SlovLex
    page = ('<div class="accordion_section_relations"><button class="accordion_relations">Predpis ruší</button>'
            '<a href="/static/SK/ZZ/2011/134/">134/2011</a><a href="/static/SK/ZZ/2007/617/">617/2007</a></div>'
            '<div class="accordion_section_relations"><button class="accordion_relations">Predpis mení</button>'
            '<a href="/static/SK/ZZ/2001/575/">575/2001</a></div>')
    (tmp_path / "static__SK__ZZ__2015__392__20160101.html.html").write_text(page, encoding="utf-8")
    cb = CorpusBuilder(SlovLex(cache_dir=tmp_path), out_dir=tmp_path / "records")
    idx = cb.repeal_index()
    assert idx["134/2011"] == {"392/2015"} and "575/2001" not in idx


def test_version_on_closes_open_ended_version():
    from datetime import date
    from sklegal.parse import Version, version_on
    vs = [Version("20160101", date(2016, 1, 1), None, None), Version("20170101", date(2017, 1, 1), date(2018, 12, 31), None)]
    assert version_on(vs, date(2016, 6, 1)).version == "20160101"
    assert version_on(vs, date(2026, 12, 13)) is None


def test_text_repeals():
    from sklegal.corpus import text_repeals
    assert text_repeals("§ 4 Zrušuje sa vyhláška Ministerstva zdravotníctva Slovenskej republiky č. 62/1994 Z. z. "
                        "o postupe pri posudzovaní. § 5 Táto vyhláška nadobúda účinnosť 1. októbra 1997.") == {"62/1994"}
    assert text_repeals("Zrušujú sa: 1. zákon č. 20/1966 Zb. v znení zákona č. 196/1990 Zb., 2. vyhláška č. 46/1985 Zb. "
                        "o pohrebníctve, 3. § 5 vyhlášky č. 77/1990 Zb. § 82 Tento zákon") == {"20/1966", "46/1985"}
    # amendments named after „v znení“, partial repeals and lower-case amending points are not repeals
    assert text_repeals("(2) Zrušuje sa vyhláška č. 18/2017 Z. z. v znení vyhlášky č. 207/2018 Z. z. "
                        "a vyhlášky č. 477/2021 Z. z.") == {"18/2017"}
    assert not text_repeals("Zrušuje sa § 7 vyhlášky č. 1/2000 Z. z.") | text_repeals("Zrušuje sa čl. I zákona č. 1/2000 Z. z.")
    assert not text_repeals("Zrušuje sa vyhláška č. 5/1999 Z. z. okrem § 3.") | text_repeals("V § 2 sa zrušuje vyhláška č. 5/1999")


def test_repeal_index_reads_repealer_text(tmp_path):
    from sklegal.corpus import CorpusBuilder
    from sklegal.slovlex import SlovLex
    (tmp_path / "static__SK__ZZ__1997__252__vyhlasene_znenie.html.html").write_text(
        "<p>§ 4</p><p>Zru&#353;uje sa vyhl&aacute;&#353;ka Ministerstva zdravotn&iacute;ctva č. 62/1994 Z. z.</p>",
        encoding="utf-8")
    cb = CorpusBuilder(SlovLex(cache_dir=tmp_path), out_dir=tmp_path / "records")
    assert cb.repeal_index()["62/1994"] == {"252/1997"}


def test_lint_past_year_in_title():
    r = _vyhl([OLD], current_found=False, current_version="20260101")
    r["index_title"] = "Nariadenie vlády Slovenskej republiky o sumách vianočného príspevku v roku 2010"
    assert _codes(r) == {("TIME_LIMITED_BY_TITLE", "info")}


def test_preamble_found_in_irregular_markup():
    from sklegal.parse import parse_regulation
    html = ('<html><body><div id="predpis"><div id="predpis.oznacenie">448</div>'
            '<div id="predpis.clanok-1" class="clanok"><div id="predpis.clanok-1.odsek-1" class="odsek">'
            'Ministerstvo podľa <a class="citacnyOdkaz" href="/static/SK/ZZ/2004/205/#paragraf-6.odsek-14">'
            '§ 6 ods. 14 zákona č. 205/2004 Z. z.</a> ustanovuje:</div></div></div></body></html>')
    reg = parse_regulation(html, "448/2010")
    assert reg.preamble.endswith("ustanovuje:") and reg.citations[0].anchor == "paragraf-6.odsek-14"


def test_same_letter_renumbering_at_80_percent():
    c = {"anchor": "paragraf-6.odsek-12.pismeno-b",
         "current_best_match": {"ratio": 0.854, "anchor": "paragraf-6.odsek-6.pismeno-b", "label": "§ 6 ods. 6 písm. b)"}}
    assert L._moved(c)
    c["current_best_match"] = {"ratio": 0.854, "anchor": "paragraf-6.odsek-6.pismeno-c", "label": "§ 6 ods. 6 písm. c)"}
    assert not L._moved(c)


def test_link_pointing_to_wrong_section_follows_text():
    from sklegal.parse import _parse_citations, _doc
    el = _doc('<div>podľa <a class="citacnyOdkaz" href="/static/SK/ZZ/2008/245/#paragraf-90.odsek-10">'
              '§ 89 ods. 10 zákona č. 245/2008 Z. z.</a> ustanovuje:</div>')
    c = _parse_citations(el)[0]
    assert c.anchor == "paragraf-89.odsek-10" and "[odkaz opravený: paragraf-90.odsek-10]" in c.text


def test_osobitny_predpis_ktory_vyda_is_delegation():
    from sklegal.parse import is_delegation
    assert is_delegation("(2) Vzor formulára na získanie investičnej pomoci ustanoví osobitný predpis, ktorý vydá ministerstvo.")
    assert not is_delegation("Postupuje sa podľa osobitného predpisu.")


def test_year_in_body_and_amendment_downgrade():
    r = _vyhl([OLD], current_found=False, current_version="20260101")
    r["regulation"]["body"] = "§ 1 Limity súm … pre verejné vysoké školy na akademický rok 2009/2010 sú"
    assert _codes(r) == {("TIME_LIMITED_BY_TITLE", "info")}
    r = _vyhl([OLD, NEW])
    r.update(is_amendment=True, amends={"161/2016": {"in_force": True, "ends_on": None}})
    assert ("DELEGATION_CHANGED_BEFORE_EFFECT", "low") in _codes(r)


def test_link_fix_rebuilds_whole_anchor_from_text():
    from sklegal.parse import _parse_citations, _doc
    el = _doc('<div><a class="citacnyOdkaz" href="/static/SK/ZZ/2004/725/#paragraf-32.odsek-5">§ 33 ods. 4</a></div>')
    assert _parse_citations(el)[0].anchor == "paragraf-33.odsek-4"


def test_splnomocnuje_vydat_is_delegation():
    from sklegal.parse import is_delegation
    assert is_delegation("(2) Ministerstvo zdravotníctva po dohode s ministerstvom vnútra sa splnomocňuje vydať "
                         "všeobecne záväzný právny predpis na vykonanie § 70 ods. 4.")


def test_not_in_force_flags_capped_and_amount_adjustments():
    r = _vyhl([NEW])
    r["in_force"] = False
    assert ("CITED_PROVISION_NOT_ENABLING", "low") in _codes(r)
    r = _rec(index_title="Nariadenie vlády, ktorým sa upravujú sumy dávky v hmotnej núdzi",
             acts={"40/1964": {"status": {"in_force": False, "ends_on": "2013-12-31", "repealed_by": ["417/2013"]}}})
    assert _codes(r) == {("AMOUNT_ADJUSTMENT_SUPERSEDED", "info")}


def test_repealer_generic_keep_clause():
    from sklegal.corpus import repealer_generic_keep
    g = repealer_generic_keep(
        "(6) Iné. (7) Všeobecne záväzné právne predpisy vydané na základe doterajšieho zákona zostávajú v platnosti "
        "do nadobudnutia účinnosti všeobecne záväzných právnych predpisov vydaných na základe tohto zákona. (8) X.",
        "140/1998")
    assert g and g["until_replaced"] and g["text"].startswith("(7)")
    assert repealer_generic_keep("Vykonávacie predpisy vydané podľa zákona Národnej rady Slovenskej republiky "
                                 "č. 140/1998 Z. z. zostávajú v platnosti do 31. decembra 2012.", "140/1998")["date"] \
        == "2012-12-31"
    assert repealer_generic_keep("Vyhlášky vydané podľa zákona č. 141/1998 Z. z. zostávajú v platnosti.", "140/1998") is None
    assert repealer_generic_keep("Rozhodnutia vydané podľa doterajšieho zákona zostávajú v platnosti.", "140/1998") is None
    assert repealer_generic_keep("(5) Povolenia na využívanie prírodných liečivých zdrojov vydané podľa doterajších "
                                 "predpisov na dobu neurčitú zostávajú v platnosti do 31. decembra 2007.", "277/1994") is None


def test_lint_conditional_carry_over_says_so():
    r = _rec(carried_over_by=["362/2011"], carry_over_conditional={"362/2011": "(7) …"},
             acts={"40/1964": {"status": {"in_force": False, "ends_on": "2011-11-30", "repealed_by": ["362/2011"],
                                          "carried_over_by": ["362/2011"]}}})
    fl = [f for f in L.lint_record(r) if f.code == "BASIS_CARRIED_OVER"]
    assert fl and "only until regulations issued under 362/2011" in fl[0].detail


def test_pure_repealer_is_spent():
    body = ("§ 1\n    Zrušuje sa vyhláška Ministerstva zdravotníctva Slovenskej republiky č. 156/2004 Z. z., ktorou sa "
            "ustanovujú požiadavky na kozmetické výrobky.\n  § 2\n    Táto vyhláška nadobúda účinnosť 1. mája 2005.")
    r = _rec(kind="vyhlaska", regulation={"preamble": "", "relations": {}, "body": body},
             acts={"40/1964": {"status": {"in_force": False, "ends_on": "2006-05-31", "repealed_by": []}}})
    assert L.is_pure_repealer(r) and _codes(r) == {("REPEALER_SPENT", "info")}
    r["regulation"]["body"] = body.replace("§ 2", "§ 2\n Kozmetický výrobok musí byť bezpečný. § 3")
    assert not L.is_pure_repealer(r)


def test_vanished_basis_with_other_live_enabling_basis_is_low():
    cites = [{"target": "19/2002", "anchor": "paragraf-2.odsek-1.pismeno-k", "text": "", "label": "§ 2 ods. 1 písm. k)",
              "checks": [{"version": "20050101", "found": True, "unit_text": "Vláda môže vydať nariadenie vlády",
                          "lead_texts": ["Vláda môže vydať nariadenia na vykonanie"], "paragraf_text": ""}],
              "current_found": True},
             {"target": "488/2002", "anchor": "paragraf-3.odsek-2", "text": "", "label": "§ 3 ods. 2",
              "checks": [{"version": "20050101", "found": True, "unit_text": "", "lead_texts": [],
                          "paragraf_text": ""}],
              "current_found": False, "current_version": "20070201"}]
    acts = {"19/2002": {"status": {"in_force": True}}, "488/2002": {"status": {"in_force": True}}}
    r = _rec(citations=cites, acts=acts)
    assert ("BASIS_GONE_WHILE_IN_FORCE", "low") in _codes(r)
    acts["19/2002"]["status"]["in_force"] = False
    assert ("BASIS_GONE_WHILE_IN_FORCE", "medium") in _codes(_rec(citations=cites, acts=acts))


def test_repealer_deeming_clause():
    from sklegal.corpus import repealer_deeming_clause
    text = ("(4) Povolenia na využívanie prírodných liečivých zdrojov vydané podľa doterajších predpisov sa považujú "
            "za povolenia vydané podľa tohto zákona. (12) Ochranné pásma a ochranné podmienky určené podľa "
            "doterajších predpisov sa považujú za ochranné pásma určené podľa tohto zákona. (13) Iné.")
    got = repealer_deeming_clause(text, "ktorou sa vyhlasujú ochranné pásma prírodných liečivých zdrojov v Sulíne")
    assert got and got.startswith("(12)")
    assert repealer_deeming_clause(text, "ktorou sa ustanovujú podrobnosti o kúpeľnej starostlivosti") is None
    assert repealer_deeming_clause(text.split(" (12)")[0], "o povolení prírodných liečivých zdrojov") is None


def test_orphan_verdict_keeps_flag_visible_as_low():
    fl = L.apply_triage([L.Flag("BASIS_GONE_WHILE_IN_FORCE", "medium", "x")], {"verdict": "orphan", "note": "n"})
    assert {(f.code, f.severity) for f in fl} == {("BASIS_GONE_WHILE_IN_FORCE", "low"), ("TRIAGED", "low")}


def test_rebased_by_later_amendment():
    gone = {"target": "566/1992", "anchor": "paragraf-17h.odsek-1.pismeno-c", "text": "", "label": "§ 17h ods. 1 písm. c)",
            "checks": [{"version": "20011201", "found": True, "unit_text": "ustanoví Národná banka Slovenska vyhláškou",
                        "lead_texts": [], "paragraf_text": ""}], "current_found": False, "current_version": "20190901"}
    new = {"target": "566/1992", "anchor": "paragraf-17e.odsek-5", "text": "", "label": "§ 17e ods. 5",
           "checks": [{"version": "20090101", "found": True, "unit_text": "Podrobnosti ustanoví všeobecne záväzný "
                       "právny predpis, ktorý vydá Národná banka Slovenska", "lead_texts": [], "paragraf_text": ""}],
           "current_found": True}
    acts = {"566/1992": {"status": {"in_force": True}}}
    base = _rec(id="465/2001", kind="vyhlaska", citations=[gone], acts=acts,
                regulation={"preamble": "", "relations": {"Predpis je menený": ["607/2008"]}})
    am = _rec(id="607/2008", kind="vyhlaska", citations=[new], acts=acts, effective_from="2009-01-01")
    out = {x["id"]: x for x in L.lint_all([base, am])}
    assert ("BASIS_REBASED", "info") in {(f["code"], f["severity"]) for f in out["465/2001"]["flags"]}


def test_one_off_territorial_change():
    r = _rec(index_title="Nariadenie vlády Slovenskej republiky o zmene názvu obcí Šutovce a Sliače",
             acts={"40/1964": {"status": {"in_force": False, "ends_on": "2002-01-01", "repealed_by": []}}})
    assert _codes(r) == {("ONE_OFF_TERRITORIAL_CHANGE", "info")}


def test_time_limited_by_period_in_body():
    body = ("§ 1 Porovnateľný zárobok na posudzovanie podstatného poklesu zárobku v období od 1. júla 1997 do 30. "
            "júna 1998 sa zvyšuje o 36 %.")
    r = _rec(regulation={"preamble": "", "relations": {}, "body": body},
             acts={"40/1964": {"status": {"in_force": False, "ends_on": "2003-12-31", "repealed_by": []}}})
    assert L.past_year_in_title(r) == 1998 and ("TIME_LIMITED_BY_TITLE", "info") in _codes(r)


def test_batch_result_validation():
    from sklegal.batches import check_result, _pack
    ok = {"regulation_summary": "s", "basis_assessment": [], "findings": [], "limitations": "",
          "_meta": {"mode": "session", "batch": "A001"}}
    assert check_result("analysis", ok) == []
    bad = dict(ok, findings=[{"provision": "§ 1"}], extra=1)
    errs = check_result("analysis", bad)
    assert any("missing 'gap_type'" in e for e in errs) and any("unexpected key 'extra'" in e for e in errs)
    v = {"verdicts": [{"finding_index": 1, "verdict": "CONFIRMED", "strongest_defence": "", "revised_gap_type": "OTHER",
                       "revised_practical_consequence": "", "human_checks": []}]}
    assert check_result("verify", v, 1)  # index 1 for a single finding
    assert check_result("verify", {"verdicts": [dict(v["verdicts"][0], finding_index=0)]}, 1) == []
    items = [("a", "x" * 5, "flagged"), ("b", "x" * 5, "flagged"), ("c", "x" * 5, "rest"), ("d", "x" * 20, "rest")]
    assert [[s for s, _, _ in b] for b in _pack(items, max_chars=12, max_items=30)] == [["a", "b"], ["c"], ["d"]]


def test_prompt_says_when_the_cited_act_is_repealed():
    from sklegal.llm import render_record

    record = {
        "id": "119/1993", "index_title": "t", "kind": "vyhláška", "in_force": True, "repealed_by": [],
        "effective_from": "1993-05-27", "source_url": "u", "is_amendment": False, "kind": "vyhlaska", "kind_label": "k", "year": 1993, "num": 119,
        "regulation": {"kind_label": "Vyhláška", "title": "t", "preamble": "p", "issued_on": "1993-05-01", "date_text": "d", "kind": "k",
                       "issuer": "i", "designation": "č", "body": "b", "footnotes": []},
        "citations": [{"anchor": "paragraf-9", "label": "§ 9", "target": "567/1992", "text": "§ 9",
                       "checks": [], "current_found": True}],
        "acts": {"567/1992": {"title": "a", "versions_checked": [], "delegations": [],
                              "status": {"in_force": False, "ends_on": "1995-12-31", "repealed_by": ["303/1995"]}}},
    }
    text = render_record(record, [])
    assert "NO LONGER IN FORCE (repealed by 303/1995, last day in force 1995-12-31)" in text
    assert "provision still exists" not in text


def test_annexes_outside_the_regulation_element_are_part_of_the_body():
    from sklegal.parse import parse_regulation

    html = (
        '<div id="predpis"><div class="paragraf" id="paragraf-1"><div class="text">Telo predpisu.</div></div></div>'
        '<div class="prilohy" id="prilohy"><div class="priloha Skupina">'
        '<div class="prilohaOznacenie">Príloha č. 1</div><div class="text">Text prílohy.</div></div></div>'
    )
    body = parse_regulation(f"<html><body>{html}</body></html>", "1/2000").body
    assert "Telo predpisu." in body and "Príloha č. 1" in body and "Text prílohy." in body
    assert body.count("Text prílohy.") == 1


def test_back_references_find_powers_granted_elsewhere_in_the_act():
    from sklegal.parse import find_back_references

    unit = '<div id="{}"><div class="text">{}</div></div>'
    html = ('<div id="predpis">'
            + '<div id="paragraf-26">' + unit.format("paragraf-26.odsek-6", "Ministerstvo ustanoví zoznam podľa § 26 ods. 6.") + "</div>"
            + unit.format("paragraf-68.pismeno-j", "určuje obmedzenie činností podľa § 26 ods.\xa05 a 6,")
            + unit.format("paragraf-70", "konanie podľa § 26 ods. 60 a § 126 ods. 6")
            + "</div>")
    found = find_back_references(html, "paragraf-26.odsek-6")
    assert [label for label, _ in found] == ["§ 68 písm. j)"]


def test_full_sections_restore_powers_listed_late_in_a_long_section():
    from sklegal.batches import add_full_sections
    items = "".join(f'<div class="pismeno" id="paragraf-9.odsek-2.pismeno-{c}"><div class="text">{c * 9000}</div></div>' for c in "ab")
    html_text = ('<div id="predpis"><div class="paragraf" id="paragraf-9">'
                 f'<div class="odsek" id="paragraf-9.odsek-2"><div class="text">Ministerstvo ustanoví</div>{items}</div></div></div>')

    class Stub:
        def version(self, year, num, version):
            return html_text

    cut = "[TEXT SKRÁTENÝ: vynechaných 1 znakov]"
    cite = {"target": "1/2000", "anchor": "paragraf-9.odsek-2.pismeno-a", "is_range": False,
            "checks": [{"version": "20000101", "found": True, "unit_text": "a)", "paragraf_text": cut}]}
    out = add_full_sections({"citations": [cite, cite]}, Stub())["citations"]
    assert "b" * 9000 in out[0]["checks"][0]["paragraf_text"]
    assert "same section" in out[1]["checks"][0]["paragraf_text"]


def test_text_held_directly_by_an_element_is_rendered():
    from lxml import html
    from sklegal import parse as P

    el = html.fromstring(
        '<div><div class="oznacenaPolozka" id="paragraf-1.odsek-1">'
        '<div class="text">V pásme II. je zakázané:</div>'
        '<div class="neoznacenaPolozka">– vykonávanie <a href="#">banskej</a> činnosti<sup>1</sup>.</div>'
        '<div class="text2">Ministerstvo ustanoví <b>výnimky</b>.</div></div></div>')
    assert [x.strip() for x in P.render(el)] == [
        "V pásme II. je zakázané:", "– vykonávanie banskej činnosti1.", "Ministerstvo ustanoví výnimky."]
