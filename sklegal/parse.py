"""Parse Slov-Lex static HTML into plain data structures."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field
from datetime import date, timedelta

from lxml import html as lxml_html

# --------------------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------------------

_WS = re.compile(r"\s+")
MONTHS = {
    "januára": 1, "februára": 2, "marca": 3, "apríla": 4, "mája": 5, "júna": 6,
    "júla": 7, "augusta": 8, "septembra": 9, "októbra": 10, "novembra": 11, "decembra": 12,
}

# Kinds of secondary legislation we screen. Keys are lower-case title prefixes in the year index.
SECONDARY_KINDS = {
    "vyhláška": "vyhlaska",          # ministry / central body decree (Art. 123 Constitution)
    "výnos": "vynos",                # ministry order (Art. 123), published by notice
    "nariadenie vlády": "nariadenie",  # government regulation (Art. 120)
}


def norm(s: str | None) -> str:
    return _WS.sub(" ", (s or "").replace("\xa0", " ")).strip()


def parse_sk_date(s: str) -> date | None:
    m = re.search(r"(\d{1,2})\.\s*([a-záäčďéíĺľňóôŕšťúýž]+)\s+(\d{4})", s or "", re.I)
    if not m or m.group(2).lower() not in MONTHS:
        return None
    return date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1)))


def _doc(html_text: str):
    return lxml_html.fromstring(html_text)


def _classes(el) -> list[str]:
    return (el.get("class") or "").split()


# --------------------------------------------------------------------------------------
# Year index and history pages
# --------------------------------------------------------------------------------------

@dataclass
class IndexEntry:
    year: int
    num: int
    title: str
    kind: str | None  # one of SECONDARY_KINDS values, or None for other items

    @property
    def id(self) -> str:
        return f"{self.num}/{self.year}"

    @property
    def is_amendment(self) -> bool:
        return bool(re.search(r"\bktor(ou|ým)\s+sa\s+(mení|dopĺňa|menia)", self.title))


def parse_year_index(html_text: str, year: int) -> list[IndexEntry]:
    doc = _doc(html_text)
    out = []
    for tr in doc.iter("tr"):
        tds = tr.findall("td")
        if len(tds) < 2:
            continue
        m = re.match(r"(\d+)/(\d{4})", norm(tds[0].text_content()))
        if not m or int(m.group(2)) != year:
            continue
        title = norm(tds[1].text_content())
        low = title.lower()
        kind = next((v for k, v in SECONDARY_KINDS.items() if low.startswith(k)), None)
        out.append(IndexEntry(year=year, num=int(m.group(1)), title=title, kind=kind))
    return out


@dataclass
class Version:
    version: str           # "vyhlasene_znenie" or "YYYYMMDD"
    valid_from: date | None
    valid_to: date | None  # None = open-ended (still the current version)
    amended_by: str | None  # "num/year" of the act that produced this version


def _iso(s: str | None) -> date | None:
    return date.fromisoformat(s) if s else None


def parse_history(html_text: str) -> list[Version]:
    doc = _doc(html_text)
    out = []
    for tr in doc.xpath('//tr[contains(@class,"effectivenessHistoryItem")]'):
        iri = tr.get("data-iri", "")
        version = iri.rstrip("/").split("/")[-1]
        amended_by = None
        for a in tr.xpath(".//td[3]//a"):
            m = re.search(r"ZZ/(\d{4})/(\d+)/", a.get("href", ""))
            if m:
                amended_by = f"{int(m.group(2))}/{m.group(1)}"
        out.append(Version(
            version=version,
            valid_from=_iso(tr.get("data-ucinnostod")),
            valid_to=_iso(tr.get("data-ucinnostdo")),
            amended_by=amended_by,
        ))
    return out


def version_on(versions: list[Version], d: date) -> Version | None:
    """Consolidated version in force on date d (None if d precedes the first effective version).
    A version without an end date ends when a later version starts: Slov-Lex lists 291/2014's
    version of 1 Jan 2016 as open-ended although versions to 31 Dec 2018 follow it."""
    dated = sorted((v for v in versions if v.valid_from), key=lambda v: v.valid_from)
    for i, v in enumerate(dated):
        end = v.valid_to
        if end is None and i + 1 < len(dated):
            end = dated[i + 1].valid_from - timedelta(days=1)
        if v.valid_from <= d and (end is None or d <= end):
            return v
    return None


def parse_relations(html_text: str) -> dict[str, list[str]]:
    """The 'Vzťahy' panel: e.g. {'Predpis vykonáva': ['338/2000', ...], 'Predpis je zrušený': [...]}."""
    doc = _doc(html_text)
    rel: dict[str, list[str]] = {}
    for sec in doc.xpath('//div[contains(@class,"accordion_section_relations")]'):
        btn = sec.xpath('.//button[contains(@class,"accordion_relations")]')
        if not btn:
            continue
        label = norm(btn[0].text_content())
        ids = []
        for a in sec.xpath('.//a[@href]'):
            m = re.search(r"ZZ/(\d{4})/(\d+)/", a.get("href", ""))
            if m:
                ids.append(f"{int(m.group(2))}/{m.group(1)}")
        rel.setdefault(label, []).extend(ids)
    return rel


# --------------------------------------------------------------------------------------
# Rendering legal text to readable plain text
# --------------------------------------------------------------------------------------

MAX_TABLE_ROWS = 25


def _render_table(tbl, indent: str) -> list[str]:
    rows = []
    for tr in tbl.iter("tr"):
        cells = [norm(td.text_content()) for td in tr if td.tag in ("td", "th")]
        if any(cells):
            rows.append(indent + "| " + " | ".join(cells) + " |")
    if len(rows) > MAX_TABLE_ROWS:
        omitted = len(rows) - MAX_TABLE_ROWS
        rows = rows[:MAX_TABLE_ROWS] + [f"{indent}[TABUĽKA SKRÁTENÁ: vynechaných {omitted} riadkov]"]
    return rows


def _own_text(el) -> str:
    """Text of an element, skipping nested tables (rendered separately)."""
    parts = []

    def walk(e):
        if e.tag == "table":
            return
        if e.text:
            parts.append(e.text)
        for c in e:
            walk(c)
            if c.tail:
                parts.append(c.tail)

    walk(el)
    return norm("".join(parts))


_INLINE = {"a", "abbr", "b", "br", "em", "font", "i", "small", "span", "strong", "sub", "sup", "u", "var"}


def _is_inline(el) -> bool:
    """Markup inside running text (a link, emphasis, an index), not a structural element."""
    return (el.tag in _INLINE and not any(c.endswith(("Oznacenie", "Nadpis")) or c in ("text", "NADPIS")
                                          for c in _classes(el))
            and next(el.iter("div", "table"), None) is None)


def render(el, depth: int = 0) -> list[str]:
    """Render a Slov-Lex structural element (paragraf, odsek, článok, bod, ...) as indented lines.

    Text does not only sit in `.text` elements: unlabelled items (`neoznacenaPolozka`, the "–" lines),
    the closing words after a list (`text2`) and free blocks (`blokTextu`) hold it directly."""
    lines: list[str] = []
    pending_label = ""
    indent = "  " * depth
    loose = [el.text or ""]

    def flush():
        nonlocal pending_label
        t = norm("".join(loose))
        loose.clear()
        if t:
            lines.append(indent + (pending_label + " " if pending_label else "") + t)
            pending_label = ""

    for child in el:
        if not isinstance(child.tag, str):
            loose.append(child.tail or "")
            continue
        if _is_inline(child):
            loose.append(" " if child.tag == "br" else child.text_content())
            loose.append(child.tail or "")
            continue
        flush()
        loose.append(child.tail or "")
        if child.tag == "table":
            lines += _render_table(child, indent)
            continue
        cls = _classes(child)
        if any(c.endswith("Oznacenie") for c in cls):
            pending_label = norm(child.text_content())
            # Headline-level labels (§ 5, Čl. I, Príloha) go on their own line.
            if any(c in cls for c in ("paragrafOznacenie", "clanokOznacenie", "prilohaOznacenie",
                                      "castOznacenie", "hlavaOznacenie", "dielOznacenie",
                                      "predpisOznacenie")):
                if pending_label:
                    lines.append(indent + pending_label)
                pending_label = ""
            continue
        if any(c.endswith("Nadpis") for c in cls) or "NADPIS" in cls:
            t = norm(child.text_content())
            if t:
                lines.append(indent + t)
            continue
        if "text" in cls:
            t = _own_text(child)
            if t or pending_label:
                lines.append(indent + (pending_label + " " if pending_label else "") + t)
            pending_label = ""
            for tbl in child.iter("table"):
                lines += _render_table(tbl, indent + "  ")
            continue
        nested = "Skupina" in cls
        lines += render(child, depth + 1 if nested else depth)
    flush()
    return lines


# --------------------------------------------------------------------------------------
# Secondary legislation (regulation) pages
# --------------------------------------------------------------------------------------

CITE_HREF = re.compile(r"SK/ZZ/(\d{4})/(\d+)/?(?:[^#]*)?(?:#(.+))?$")


@dataclass
class Citation:
    target: str            # "num/year" of the cited act
    anchor: str | None     # e.g. "paragraf-20c.odsek-5" (None = whole act)
    text: str              # link text as printed, e.g. "§ 36 ods. 2 písm. e) až h) zákona č. 514/2009 Z. z."

    @property
    def is_range(self) -> bool:
        return " až " in f" {self.text} "


@dataclass
class Regulation:
    id: str
    kind_label: str
    issuer: str
    date_text: str
    issued_on: str | None
    title: str
    preamble: str
    citations: list[Citation] = field(default_factory=list)
    body: str = ""
    relations: dict[str, list[str]] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return asdict(self)


def _parse_citations(el) -> list[Citation]:
    cites = []
    for a in el.xpath('.//a[contains(@class,"citacnyOdkaz")]'):
        m = CITE_HREF.search(a.get("href", ""))
        if not m:
            continue
        text, anchor = norm(a.text_content()), m.group(3) or None
        # Slov-Lex link pointing to a different § than its own text („§ 89 ods. 10“ -> #paragraf-90.odsek-10,
        # 319/2008): trust the text, which is the published wording.
        mt = re.match(r"§\s*(\d+[a-z]*)(?:\s+ods\.\s*(\d+[a-z]*))?(?:\s+písm\.\s*([a-z]{1,2})\))?", text)
        ma = re.match(r"paragraf-(\d+[a-z]*)(?=\.|$)", anchor or "")
        if mt and ma and mt.group(1) != ma.group(1) and len(re.findall(r"§", text)) == 1:
            text += f" [odkaz opravený: {anchor}]"
            anchor = f"paragraf-{mt.group(1)}" + (f".odsek-{mt.group(2)}" if mt.group(2) else "") + \
                (f".pismeno-{mt.group(3)}" if mt.group(3) else "")
        cites.append(Citation(target=f"{int(m.group(2))}/{m.group(1)}", anchor=anchor, text=text))
    return cites


_TEXT_CITE = re.compile(
    r"§\s*(?P<par>\d+[a-z]*)(?:\s+ods\.\s*(?P<ods>\d+[a-z]*))?(?:\s+písm\.\s*(?P<pism>[a-z]{1,2})\))?"
    r"[^§]{0,300}?(?:zákona|zákonníka|poriadku)[^§]{0,80}?č\.\s*(?P<num>\d+)/(?P<year>\d{4})")


def citations_from_text(preamble: str) -> list[Citation]:
    """Fallback when Slov-Lex left the opening formula without links: read '§ X ods. Y písm. z) zákona č. N/YYYY'.
    Only the first unit before each act reference is taken; lists ('písm. l) a o)') are not expanded."""
    out = []
    for m in _TEXT_CITE.finditer(preamble):
        anchor = f"paragraf-{m['par']}" + (f".odsek-{m['ods']}" if m["ods"] else "") + \
                 (f".pismeno-{m['pism']}" if m["pism"] else "")
        out.append(Citation(target=f"{int(m['num'])}/{m['year']}", anchor=anchor,
                            text=norm(m.group(0))[:200] + " [z textu, bez odkazu]"))
    return out


_ENACTING = re.compile(r"(ustanovuj\w*|nariaďuj\w*|vydáva|vydávajú|ustanovujú)\s*:\s*$", re.I)


def _find_preamble(root):
    """The opening formula ("… podľa § X zákona č. … ustanovuje:").

    Usually the direct child `predpis.text`, but some regulations put it in `predpis.odsek-1`;
    the signature block further down can reuse ids, so only direct children before the first
    article or section are considered.
    """
    candidates = []
    for c in root:
        cid = c.get("id", "")
        if cid.startswith(("predpis.clanok", "paragraf-", "predpis.paragraf", "predpis.cast")):
            break
        if cid in ("predpis.text", "predpis.odsek-1"):
            candidates.append(c)
    for c in candidates:
        if _ENACTING.search(norm(c.text_content())):
            return c
    # Irregular markup: the formula glued into the title block (312/2010) or placed in Čl. I (448/2010).
    for i, el in enumerate(root.iter("div")):
        if i > 60:
            break
        t = norm(_own_text(el))
        if "podľa" in t and _ENACTING.search(t):
            return el
    return candidates[0] if candidates else None


def parse_regulation(html_text: str, reg_id: str) -> Regulation:
    doc = _doc(html_text)
    root = doc.get_element_by_id("predpis", None)
    if root is None:
        raise ValueError(f"{reg_id}: no #predpis element")

    def t(i):
        e = doc.get_element_by_id(i, None)
        return norm(e.text_content()) if e is not None else ""

    pre_el = _find_preamble(root)
    preamble = norm(pre_el.text_content()) if pre_el is not None else ""
    citations = _parse_citations(pre_el) if pre_el is not None else []
    if preamble:  # acts named in the text but not linked (all of them, or only some, as in 84/2015),
        # or linked only as a whole act without a section anchor (397/2014)
        linked = {c.target for c in citations if c.anchor}
        citations += [c for c in citations_from_text(preamble) if c.target not in linked]

    body_root = _copy(root)
    drop = {"predpis.oznacenie", "predpis.typ", "predpis.podnadpis", "predpis.datum", "predpis.nadpis"}
    if pre_el is not None:
        drop.add(pre_el.get("id"))
    for e in list(body_root):
        if e.get("id") in drop:
            body_root.remove(e)
    body_lines: list[str] = render(body_root)
    # Annexes (prílohy) live outside #predpis on the published-text pages.
    annexes = doc.get_element_by_id("prilohy", None)
    if annexes is not None and root not in annexes.iterancestors():
        body_lines += render(annexes)
    # Footnotes (poznámky pod čiarou) live outside #predpis on some pages.
    notes = doc.get_element_by_id("poznamky", None)
    if notes is not None and notes.getparent() is not root:
        body_lines += ["POZNÁMKY POD ČIAROU"] + render(notes)

    date_text = t("predpis.datum")
    issued = parse_sk_date(date_text)
    return Regulation(
        id=reg_id,
        kind_label=t("predpis.typ"),
        issuer=t("predpis.podnadpis"),
        date_text=date_text,
        issued_on=issued.isoformat() if issued else None,
        title=t("predpis.nadpis"),
        preamble=preamble,
        citations=citations,
        body="\n".join(body_lines).strip(),
        relations=parse_relations(html_text),
    )


# --------------------------------------------------------------------------------------
# Statutes: locating cited provisions and delegation clauses
# --------------------------------------------------------------------------------------

# Phrases that, in Slovak drafting practice, mark an enabling (delegating) clause, e.g.
#   "... ustanoví všeobecne záväzný právny predpis, ktorý vydá ministerstvo."
#   "Vláda nariadením ustanoví ..."   "Podrobnosti ... ustanoví ministerstvo vyhláškou."
_FORM = (r"(?:všeobecne\s+záväzn\w*\s+(?:právn\w*\s+)?predpis\w*|vykonávac\w*\s+(?:právn\w*\s+)?predpis\w*"
         r"|vyhlášk\w*|výnos\w*|nariaden\w*\s+vlády|nariadením|nariadenia)")
# Finite verb forms only: "ustanovené" (past participle) describes existing law, not a delegation.
_VERB = (r"(?:ustanov(?:í|ia|uje|ujú)|upraví|upravia|určí|určia|vydá|vydajú|vydáva|vydávajú|prijme|prijmú|vyhlási|vyhlásia"
         r"|splnomocň\w+\s+[^.;]{0,60}?(?:vydať|vydávať|ustanoviť|upraviť)"
         r"|(?:môže|môžu|je\s+oprávnen\w*|sú\s+oprávnen\w*)\s+[^.;]{0,120}?"
         r"(?:vydávať|vydať|ustanoviť|prijať|upraviť|určiť))\b")
_SAME_SENTENCE = r"[^.;]{0,400}?"
DELEGATION_RE = re.compile(
    rf"(?:{_VERB}{_SAME_SENTENCE}{_FORM}"
    rf"|{_FORM}{_SAME_SENTENCE}{_VERB}"
    # "Vláda môže … nariadením vlády ustanoviť …", "môže ministerstvo … predpisom … obmedziť alebo zakázať"
    rf"|(?:môže|môžu){_SAME_SENTENCE}{_FORM}{_SAME_SENTENCE}\w+ť\b"
    r"|splnomocňovac\w*"
    # „ustanoví osobitný predpis, ktorý vydá ministerstvo“ (561/2007 § 18(2))
    rf"|{_VERB}\s+osobitn\w*\s+(?:právn\w*\s+)?predpis\w*,?\s+ktor\w+\s+vydá)",
    re.I,
)
# References to "a regulation issued to implement this act" are not delegations.
_NOT_DELEGATION_RE = re.compile(r"vydan\w*\s+na\s+(?:jeho|ich|vykonanie)", re.I)


def is_delegation(text: str) -> bool:
    if not DELEGATION_RE.search(text):
        return False
    stripped = _NOT_DELEGATION_RE.sub("", text)
    return bool(DELEGATION_RE.search(stripped))


def find_element(doc, anchor: str):
    """Element for a citation anchor. Links omit the `.text` segment Slov-Lex puts in the ids of units
    inside a § without numbered paragraphs (`paragraf-62.pismeno-g` -> `paragraf-62.text.pismeno-g`)."""
    el = doc.get_element_by_id(anchor, None)
    if el is not None:
        return el
    top = anchor.split(".")[0]
    for cand in doc.xpath(f'//*[starts-with(@id, "{top}.")]'):
        cid = cand.get("id")
        if cid.endswith((".text", ".oznacenie", ".nadpis")):
            continue
        if re.sub(r"\.text(?=\.|$)", "", cid) == anchor:
            return cand
    return None


def lead_texts(el) -> list[str]:
    """Own lead-in text of each ancestor unit up to the enclosing §, nearest first.

    For "§ 15 ods. 8 písm. a)" this returns the text of odsek 8 ("... ustanoví ministerstvo
    vyhláškou: ...") and of § 15 itself, without the sibling letters and paragraphs.
    """
    out = []
    cur = el.getparent()
    while cur is not None:
        for c in cur:
            if isinstance(c.tag, str) and "text" in _classes(c):
                t = _own_text(c)
                if t:
                    out.append(t)
                break
        last = cur.get("id", "").split(".")[-1]
        if last.startswith("paragraf-") or last.startswith("clanok-") or cur.get("id") == "predpis":
            break
        cur = cur.getparent()
    return out


def container_paragraf(el):
    """Nearest ancestor-or-self that is a § (paragraf) or článok."""
    cur = el
    while cur is not None:
        cid = cur.get("id", "")
        last = cid.split(".")[-1]
        if last.startswith("paragraf-") or last.startswith("clanok-"):
            return cur
        cur = cur.getparent()
    return el


def element_text(el, limit: int = 12000) -> str:
    text = "\n".join(render_self(el))
    if len(text) > limit:
        text = text[:limit] + f"\n[TEXT SKRÁTENÝ: vynechaných {len(text) - limit} znakov]"
    return text


def render_self(el) -> list[str]:
    """Render an element including its own label/heading."""
    wrapper = lxml_html.Element("div")
    wrapper.append(_copy(el))
    return render(wrapper)


def _copy(el):
    from copy import deepcopy
    return deepcopy(el)


@dataclass
class Delegation:
    anchor: str
    heading: str
    text: str


_TEXT_HOLDERS = ".//div[" + " or ".join(
    f'contains(concat(" ", @class, " "), " {c} ")' for c in ("text", "text2", "neoznacenaPolozka")) + "]"


def _is_quoted_block(el) -> bool:
    """Wording an amending article inserts into another act: held outside `.text` and opened by a quote."""
    return "text" not in _classes(el) and _own_text(el).startswith("„")


def find_delegations(html_text: str) -> list[Delegation]:
    """All smallest units (odsek/písmeno/paragraf text) of a statute that look like enabling clauses."""
    doc = _doc(html_text)
    root = doc.get_element_by_id("predpis", None)
    if root is None:
        return []
    out: list[Delegation] = []
    seen: set[str] = set()
    for el in root.xpath(_TEXT_HOLDERS):
        t = _own_text(el)
        if not t or not is_delegation(t) or _is_quoted_block(el):
            continue
        unit = el.getparent()
        anchor = unit.get("id", "")
        if not anchor or anchor in seen or ".citat" in anchor:  # skip text quoted inside amendments
            continue
        seen.add(anchor)
        par = container_paragraf(unit)
        heading = ""
        for c in par:
            if any(x.endswith("Nadpis") for x in _classes(c)):
                heading = norm(c.text_content())
                break
        out.append(Delegation(anchor=anchor, heading=heading, text=element_text(unit, 8000)))
    return out


def _reference_pattern(anchor: str) -> re.Pattern | None:
    """How other provisions of the same act would refer to this unit."""
    parts = dict(p.split("-", 1) for p in anchor.split(".") if "-" in p)
    par = parts.get("paragraf", "").split("~")[0]
    if not par:
        return None
    odsek = parts.get("odsek", "").split("~")[0]
    letter = parts.get("pismeno", "").split("~")[0]
    rx = rf"§\s*{re.escape(par)}(?![0-9a-z])"
    if odsek:  # also inside lists: "§ 26 ods. 5 a 6"
        rx += rf"\s+ods\.\s*(?:\d+[a-z]?\s*(?:,|a|až|alebo)\s*)*{re.escape(odsek)}(?![0-9a-z])"
    if letter:
        rx += rf"\s+písm\.\s*{re.escape(letter)}\)"
    return re.compile(rx)


def find_back_references(html_text: str, anchor: str, limit: int = 6) -> list[tuple[str, str]]:
    """(label, text) of units elsewhere in the act that mention the unit at `anchor`. A power tied to a
    delegation is often granted there, e.g. to an authority that sets conditions under the regulation."""
    rx = _reference_pattern(anchor)
    root = _doc(html_text).get_element_by_id("predpis", None)
    if rx is None or root is None:
        return []
    own = anchor.split(".")[0]
    out: list[tuple[str, str]] = []
    seen: set[str] = set()
    for el in root.xpath(_TEXT_HOLDERS):
        if not rx.search(_own_text(el)) or _is_quoted_block(el):
            continue
        unit = el.getparent()
        uid = unit.get("id", "")
        if not uid or uid in seen or ".citat" in uid or own in uid.split("."):
            continue
        seen.add(uid)
        out.append((anchor_label(uid), "\n".join(lead_texts(unit) + [element_text(unit, 1500)])))
        if len(out) >= limit:
            break
    return out


def anchor_label(anchor: str) -> str:
    """'paragraf-36.odsek-2.pismeno-e' -> '§ 36 ods. 2 písm. e)'."""
    parts = []
    for p in anchor.split("."):
        k, _, v = p.partition("-")
        v = v.split("~")[0]
        parts.append({"paragraf": f"§ {v}", "odsek": f"ods. {v}", "pismeno": f"písm. {v})",
                      "clanok": f"čl. {v}", "bod": f"bod {v}"}.get(k, p))
    return " ".join(parts)
