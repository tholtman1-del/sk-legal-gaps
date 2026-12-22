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
