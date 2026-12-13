from datetime import date
from pathlib import Path

import pytest

from sklegal import parse as P
from sklegal.lint import lint_record

FX = Path(__file__).parent / "fixtures"


def test_regulation_header_and_citations():
    r = P.parse_regulation((FX / "regulation.html").read_text(encoding="utf-8"), "5/2020")
    assert r.kind_label == "VYHLÁŠKA"
    assert r.issued_on == "2019-12-27"
    assert [(c.target, c.anchor) for c in r.citations] == [
        ("338/2000", "paragraf-20c.odsek-5"), ("514/2009", "paragraf-36.odsek-2.pismeno-e")]
    assert r.citations[1].is_range and not r.citations[0].is_range
    assert r.relations["Predpis vykonáva"] == ["338/2000"]
    assert "§ 1" in r.body and "(1) Táto vyhláška sa vzťahuje na" in r.body and "a) pravidelnú dopravu," in r.body


def test_history_and_version_selection():
    vs = P.parse_history((FX / "statute.html").read_text(encoding="utf-8"))
    assert [v.version for v in vs] == ["vyhlasene_znenie", "20010101", "20200101"]
    assert vs[2].amended_by == "473/2019" and vs[2].valid_to is None
    assert P.version_on(vs, date(2019, 12, 27)).version == "20010101"
    assert P.version_on(vs, date(2026, 1, 1)).version == "20200101"
    assert P.version_on(vs, date(1999, 1, 1)) is None


def test_lead_texts_find_delegation_above_cited_letter():
    doc = P._doc((FX / "statute.html").read_text(encoding="utf-8"))
    el = P.find_element(doc, "paragraf-15.odsek-8.pismeno-a")
    assert not P.is_delegation(P.element_text(el))
    assert any(P.is_delegation(t) for t in P.lead_texts(el))


def test_find_delegations_skips_references():
    ds = P.find_delegations((FX / "statute.html").read_text(encoding="utf-8"))
    assert [d.anchor for d in ds] == ["paragraf-15.odsek-8"]
    assert ds[0].heading == "Povinnosti dopravcu"


@pytest.mark.parametrize("text,expected", [
    ("Podrobnosti ustanoví všeobecne záväzný právny predpis, ktorý vydá ministerstvo.", True),
    ("Vláda nariadením ustanoví výšku poplatku.", True),
    ("Vláda Slovenskej republiky je oprávnená vydávať aproximačné nariadenia v oblasti", True),
    ("Vláda môže prijať nariadením jedno alebo viac z týchto opatrení:", True),
    ("Všeobecne záväzný právny predpis, ktorý sa v Zbierke zákonov vyhlasuje uverejnením úplného znenia "
     "a ktorý vydá ministerstvo, ustanoví", True),
    ("(1) Úrad vlády ustanoví vykonávacím právnym predpisom podrobnosti o výberových konaniach", True),
    ("Ministerstvo školstva ustanoví všeobecne záväzným predpisom vzor žiadosti", True),
    ("Vláda Slovenskej republiky môže v čase mimoriadnej situácie ustanoviť nariadením vlády odchylne", True),
    ("Vláda Slovenskej republiky môže v súlade s osobitným predpisom nariadením vlády ustanoviť, že sa", True),
    ("môže ministerstvo všeobecne záväzným právnym predpisom prevoz tovaru obmedziť alebo zakázať", True),
    ("za podmienok, ktoré ustanoví ministerstvo vykonávacím predpisom, odstraňovať", True),
    ("povinnosti ustanovené týmto zákonom alebo všeobecne záväzným právnym predpisom vydaným na jeho vykonanie", False),
    ("Dopravca je povinný dodržiavať prepravný poriadok.", False),
    ("Úrad určí cenu rozhodnutím. Vyhláška sa nevzťahuje na", False),
])
def test_is_delegation(text, expected):
    assert P.is_delegation(text) is expected


def test_anchor_label():
    assert P.anchor_label("paragraf-36.odsek-2.pismeno-e") == "§ 36 ods. 2 písm. e)"


def _record(**over):
    base = {"id": "1/2026", "kind": "vyhlaska", "in_force": True, "index_title": "",
            "regulation": {"preamble": "Ministerstvo ustanovuje:", "relations": {}}, "citations": []}
    return base | over


def test_lint_flags():
    codes = lambda r: {f.code for f in lint_record(r)}
    assert "NO_PROVISION_CITED" in codes(_record())
    missing = {"target": "1/2000", "anchor": "paragraf-9", "label": "§ 9", "text": "§ 9",
               "checks": [{"version": "20200101", "found": False}]}
    assert "CITED_PROVISION_MISSING" in codes(_record(citations=[missing]))
    gone = {"target": "1/2000", "anchor": "paragraf-9", "label": "§ 9", "text": "§ 9", "current_found": False,
            "checks": [{"version": "20200101", "found": True,
                        "unit_text": "Podrobnosti ustanoví ministerstvo vyhláškou."}]}
    assert codes(_record(citations=[gone])) == {"BASIS_GONE_WHILE_IN_FORCE"}


def test_area_classification():
    from sklegal.areas import classify
    rec = lambda title, targets=(), issuer="Slovenskej republiky": {
        "index_title": title, "regulation": {"issuer": issuer},
        "citations": [{"target": t} for t in targets]}
    assert classify(rec("Vyhláška …", ["36/2005"]))["primary"] == "family"
    assert classify(rec("Nariadenie vlády o technických požiadavkách na výrobky"))["areas"] == ["goods_consumer"]
    r = classify(rec("Vyhláška o obchodnom registri", ["530/2003", "595/2003"]))
    assert r["areas"][:2] == ["business", "tax_finance"] and r["basis"] == "acts"
    r = classify(rec("Vyhláška, ktorou sa vykonávajú niektoré ustanovenia", [],
                     "Ministerstva pôdohospodárstva a rozvoja vidieka Slovenskej republiky"))
    assert r == {"primary": "agriculture_food", "areas": ["agriculture_food"], "basis": "issuer"}
    assert classify(rec("Vyhláška o niečom"))["primary"] == "other"


def test_area_from_cited_letter_of_approximation_act():
    from sklegal.areas import classify
    r = {"index_title": "Nariadenie vlády, ktorým sa mení nariadenie vlády č. 1/2016 Z. z.",
         "regulation": {"issuer": "Slovenskej republiky"},
         "citations": [{"target": "19/2002", "checks": [{"unit_text": "g) ochrany spotrebiteľa,"}]}]}
    assert classify(r) == {"primary": "goods_consumer", "areas": ["goods_consumer"], "basis": "cited_text"}


def test_find_element_without_text_segment():
    import lxml.html
    from sklegal.parse import find_element
    doc = lxml.html.fromstring('<html><body><div id="paragraf-62" class="paragraf">'
                               '<div id="paragraf-62.text" class="text">Ministerstvo ustanoví</div>'
                               '<div id="paragraf-62.text.pismeno-g" class="pismeno">'
                               '<div id="paragraf-62.text.pismeno-g.text" class="text">g) podrobnosti</div></div>'
                               '</div></body></html>')
    assert find_element(doc, "paragraf-62.pismeno-g").get("id") == "paragraf-62.text.pismeno-g"
    assert find_element(doc, "paragraf-62.pismeno-z") is None


def test_citations_from_text():
    from sklegal.parse import citations_from_text
    c = citations_from_text("Ministerstvo životného prostredia Slovenskej republiky podľa § 33 písm. n) zákona "
                            "č. 137/2010 Z. z. o ovzduší v znení zákona č. 194/2018 Z. z. ustanovuje:")
    assert [(x.target, x.anchor) for x in c] == [("137/2010", "paragraf-33.pismeno-n")]
