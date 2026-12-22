from sklegal.currency import CHANGED, GONE, UNCHANGED, anchors, compare


def test_anchors_read_the_free_text_provision():
    assert anchors("§ 3 ods. 5") == ["paragraf-3.odsek-5"]
    assert anchors("§ 17 ods. 1 to 3") == [f"paragraf-17.odsek-{i}" for i in (1, 2, 3)]
    assert anchors("§ 2 ods. 1 písm. a) and b)") == ["paragraf-2.odsek-1.pismeno-a", "paragraf-2.odsek-1.pismeno-b"]
    assert anchors("§ 1 and annex") == ["paragraf-1", "prilohy"]


def _doc(*odseky):
    inner = "".join(f'<div id="paragraf-3.odsek-{n}">({n}) {t}</div>' for n, t in odseky)
    return f'<div id="predpis"><div id="paragraf-3">{inner}</div></div>'


def test_compare_tells_unchanged_changed_and_removed():
    old = _doc((1, "prvá veta"), (2, "druhá veta"))
    assert compare(old, _doc((1, "prvá veta"), (2, "druhá veta")), "§ 3 ods. 2")[0] == UNCHANGED
    assert compare(old, _doc((1, "prvá veta"), (2, "iné znenie")), "§ 3 ods. 2")[0] == CHANGED
    assert compare(old, _doc((1, "prvá veta")), "§ 3 ods. 2")[0] == GONE
    # the same wording under another number is still there
    assert compare(old, _doc((1, "druhá veta")), "§ 3 ods. 2")[0] == UNCHANGED


def test_current_record_uses_current_text_and_powers_of_amending_instruments(monkeypatch):
    from sklegal import currency
    from sklegal.parse import Citation, Regulation

    def reg(body, preamble="", cites=(), relations=None):
        return Regulation(id="x", kind_label="VYHLÁŠKA", issuer="", date_text="", issued_on=None, title="",
                          preamble=preamble, citations=list(cites), body=body, relations=relations or {})

    act = ('<div id="predpis"><div class="paragraf" id="paragraf-7"><div class="text">Ministerstvo ustanoví '
           'podrobnosti.</div></div></div>')
    pages = {
        "orig": reg("staré znenie", relations={"Predpis je menený": ["9/2020"]}),
        "cur": reg("nové znenie"),
        "amend": reg("", preamble="podľa § 7 zákona", cites=[Citation("1/2000", "paragraf-7", "§ 7")]),
    }
    html_by_key = {(2010, 5, "vyhlasene_znenie"): "orig", (2010, 5, "20200101"): "cur",
                   (2020, 9, "vyhlasene_znenie"): "amend", (2000, 1, "20000101"): act,
                   (2000, 1, "vyhlasene_znenie"): act}

    class Stub:
        def history(self, year, num):
            return {(2010, 5): "/SK/ZZ/2010/5/20200101", (2000, 1): "/SK/ZZ/2000/1/20000101"}.get((year, num), "")

        def version(self, year, num, version="vyhlasene_znenie"):
            return html_by_key.get((year, num, version))

    monkeypatch.setattr(currency.P, "parse_regulation", lambda text, rid: pages[text])
    record = {"id": "5/2010", "year": 2010, "num": 5, "citations": [], "acts": {},
              "regulation": {"body": "staré znenie", "title": "t"}}
    out = currency.current_record(record, Stub(), today="20260101")
    assert out["regulation"]["body"] == "nové znenie"
    assert out["text_version"]["amendments"][0]["preamble"] == "podľa § 7 zákona"
    assert out["citations"][0]["anchor"] == "paragraf-7" and out["citations"][0]["checks"][0]["found"]
    assert record["regulation"]["body"] == "staré znenie"

    pages["cur"] = reg("staré  znenie")
    assert currency.current_record(record, Stub(), today="20260101") is None
