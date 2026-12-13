"""Build one JSON record per piece of secondary legislation.

A record holds everything the later stages need, so lint and LLM review never touch the network:
  * the regulation as published (preamble, cited enabling provisions, full body text);
  * for every cited act, the consolidated version(s) in force when the regulation was issued and
    when it took effect, with the text of each cited provision and of its enclosing §;
  * every enabling clause found in those versions (to spot an uncited, or missing, basis);
  * whether the cited provisions still exist in the act's current version.
"""

from __future__ import annotations

import difflib
import json
import re
import subprocess
from dataclasses import asdict
from datetime import date, timedelta
from pathlib import Path

from . import parse as P
from . import status as S
from .slovlex import SlovLex

MAX_DELEGATION_CHARS = 40000
RENUMBERED_RATIO = 0.9


def in_force_today(hist: list[P.Version], today: date | None = None) -> P.Version | None:
    """The version in force today. Slov-Lex also lists versions that take effect in the future."""
    today = today or date.today()
    return P.version_on(hist, today) or (hist[-1] if hist else None)


def best_match(doc, text: str) -> tuple[float, str | None, str]:
    """Most similar unit (by own text) in a statute version: used to tell renumbering from repeal."""
    target = P.norm(text)[:600]
    best: tuple[float, str | None, str] = (0.0, None, "")
    if len(target) < 15:
        return best
    for el in doc.xpath('//div[contains(concat(" ", @class, " "), " text ")]'):
        t = P._own_text(el)[:600]
        if len(t) < 15 or ".citat" in (el.get("id") or ""):
            continue
        sm = difflib.SequenceMatcher(None, target, t, autojunk=False)
        if sm.real_quick_ratio() < best[0] or sm.quick_ratio() < max(best[0], 0.6):
            continue
        r = sm.ratio()
        if r > best[0]:
            best = (r, el.getparent().get("id"), t)
    return best


_STOP = {"podľa", "alebo", "ktorý", "ktorá", "ktoré", "ktorých", "ktorej", "ktorým", "tohto", "zákona", "ustanovenia",
         "odseku", "písmena", "spôsob", "podrobnosti", "ostatné", "ďalšie", "príslušn", "vrátane"}


def _stems(text: str) -> set[str]:
    """Crude Slovak stemming: first five letters of content words (uznané/uznaných -> uznan)."""
    words = re.findall(r"[a-záäčďéíĺľňóôŕšťúýž]{5,}", text.lower())
    return {w[:5] for w in words if w not in _STOP and w[:5] not in {s[:5] for s in _STOP}}


def delegation_match(doc, old_text: str) -> dict:
    """Best enabling unit in a statute version by shared key words: finds delegations that were moved
    *and* reworded, which `best_match` (character similarity) misses. Score = share of the old
    unit's stems found in the candidate."""
    old = _stems(P.norm(old_text).lstrip("()0123456789a-z) "))
    best = {"score": 0.0, "anchor": None, "label": None, "text": ""}
    if len(old) < 2:
        return best
    for el in doc.xpath('//div[contains(concat(" ", @class, " "), " text ")]'):
        own = P._own_text(el)
        if ".citat" in (el.get("id") or ""):
            continue
        unit = el.getparent()
        texts = [own]
        if P.is_delegation(own) and unit is not None and len(own) < 200:
            # a lead-in („Ministerstvo vydá … predpis, ktorým ustanoví“) with letters: score the whole unit
            texts.append(P.element_text(unit, 6000))
        # the whole unit is discounted slightly so that, on a tie, the more specific letter wins
        score = max(len(old & _stems(t)) / len(old) * (1 if i == 0 else 0.99) for i, t in enumerate(texts))
        if score <= best["score"] or score * len(old) < 2:
            continue
        if not (P.is_delegation(own) or any(P.is_delegation(t) for t in P.lead_texts(unit))):
            continue
        anchor = unit.get("id")
        best = {"score": round(score, 3), "anchor": anchor, "label": P.anchor_label(anchor) if anchor else None,
                "text": own[:500]}
    return best


_KEEP = re.compile(r"zostáva\w*\s+(?:v\s+platnosti|v\s+účinnosti|zachovan)|sa\s+považuj\w+\s+za\s+(?:všeobecne|vykonávac)")


_NUMWORDS = {"jedného": 1, "dvoch": 2, "troch": 3, "štyroch": 4, "piatich": 5, "šiestich": 6, "siedmich": 7,
             "ôsmich": 8, "deviatich": 9, "desiatich": 10, "jedenástich": 11, "dvanástich": 12}
_MONTHS = ["januára", "februára", "marca", "apríla", "mája", "júna", "júla", "augusta", "septembra",
           "októbra", "novembra", "decembra"]
_KEEP_IN_FORCE = re.compile(r"zostáva\w*\s+(?:v\s+platnosti|platn\w*)")


def keep_clause(text: str, num: str | int, year: str | int) -> dict | None:
    """A clause keeping regulation num/year in force, in the same numbered paragraph as its number („(12) … zostávajú v platnosti … h) Vyhláška … č. 91/2013 Z. z.“).
    Returns the paragraph text and any time limit it sets („najneskôr však do šiestich mesiacov odo dňa
    účinnosti tohto zákona“ → {"months": 6}; „najneskôr do 31. marca 2027“ → {"date": "2027-03-31"})."""
    for m in re.finditer(rf"č\.\s*{int(num)}/{year}\s*Z\.\s*z\.", text):
        heads = [h.start() for h in re.finditer(r"\(\d+\)\s", text[max(0, m.start() - 5000):m.start()])]
        u0 = max(0, m.start() - 5000) + heads[-1] if heads else max(0, m.start() - 600)
        nxt = re.search(r"\(\d+\)\s|§\s*\d+\w*\s+[A-ZÁČĎÉÍĽĹŇÓÔŔŠŤÚÝŽ]", text[m.end():m.end() + 5000])
        u1 = m.end() + (nxt.start() if nxt else 200)
        unit = text[u0:u1]
        if not _KEEP_IN_FORCE.search(unit):
            continue
        out = {"text": unit[:1500]}
        mm = re.search(r"najneskôr\s+(?:však\s+)?do\s+(\d+|\w+)\s+mesiac\w*\s+odo\s+dňa\s+(?:jeho\s+)?účinnosti", unit)
        if mm:
            n = int(mm.group(1)) if mm.group(1).isdigit() else _NUMWORDS.get(mm.group(1))
            if n:
                out["months"] = n
        md = re.search(r"najneskôr\s+(?:však\s+)?do\s+(\d{1,2})\.\s*(" + "|".join(_MONTHS) + r")\s+(\d{4})", unit) \
            or re.search(r"zostáva\w*\s+(?:v\s+platnosti|platn\w*)[^.;]{0,60}?\s+do\s+(\d{1,2})\.\s*("
                         + "|".join(_MONTHS) + r")\s+(\d{4})", unit)
        if md:
            out["date"] = str(date(int(md.group(3)), _MONTHS.index(md.group(2)) + 1, int(md.group(1))))
        return out
    return None


_PREV_ACT = r"doterajš\w+\s+(?:zákon\w*|predpis\w*|právn\w+\s+predpis\w*|úprav\w*)"


def repealer_generic_keep(text: str, repealed: str | None = None) -> dict | None:
    """A sentence of a repealing act keeping in force, without naming them, all regulations issued under
    the act it replaces: „Všeobecne záväzné právne predpisy vydané na základe doterajšieho zákona zostávajú
    v platnosti do nadobudnutia účinnosti všeobecne záväzných právnych predpisov vydaných na základe tohto
    zákona“ (362/2011 § 145 for 140/1998). Returns the sentence, any date limit, and whether the clause
    lasts only until the new act's own regulations take effect (a condition no date can settle)."""
    prev = _PREV_ACT
    if repealed:
        num, year = repealed.split("/")
        prev += rf"|(?:zákon\w*\s+)?(?:\w+\s+){{0,4}}č\.\s*{int(num)}/{year}"
    for s in re.split(r"(?<=[.;])\s+(?=\(\d|§|[A-ZÁČĎÉÍĽĹŇÓÔŔŠŤÚÝŽ])", text):
        # the subject must be a regulation, not permits or decisions issued under the old act
        if not (_KEEP_IN_FORCE.search(s) and re.search(
                rf"(?:predpis\w*|vyhlášk\w*|nariaden\w*\s+vlády|výnos\w*|opatren\w*)\s+(?:\S+\s+){{0,2}}?"
                rf"(?:vydan\w+|prijat\w+|ustanoven\w+)\s+(?:na\s+základe|podľa|na\s+vykonanie)\s+(?:{prev})", s)):
            continue
        out = {"text": s.strip()[:500]}
        md = re.search(r"\s+do\s+(\d{1,2})\.\s*(" + "|".join(_MONTHS) + r")\s+(\d{4})", s)
        if md:
            out["date"] = str(date(int(md.group(3)), _MONTHS.index(md.group(2)) + 1, int(md.group(1))))
        if re.search(r"do\s+(?:nadobudnutia\s+účinnosti|vydania)", s):
            out["until_replaced"] = True
        return out
    return None


_STOP_STEMS = {"slove", "repub", "minis", "ktoro", "ktorý", "ktoré", "podľa", "tohto", "zákon", "predp", "vyhlá",
               "ustan", "ďalši", "niekt", "zmene", "dopln", "naria", "vlády"}


def _stems(text: str) -> set[str]:
    return {w[:5] for w in re.findall(r"\w{5,}", (text or "").lower())} - _STOP_STEMS


# A deeming clause naming a general category, and the specific kinds a regulation's title names.
_DEEMED_CATEGORIES = [
    (r"chránen\w+\s+územ", r"chránen\w+\s+krajinn\w+\s+oblas|národn\w+\s+park|prírodn\w+\s+(?:rezerváci|pamiat)"
                           r"|chránen\w+\s+(?:are[aá]|územ|vtáč)|chránen\w+\s+strom"),
]


def repealer_deeming_clause(text: str, title: str) -> str | None:
    """A sentence of a repealing act deeming what was set under the old rules to be set under the new act,
    when it speaks of what the regulation's title is about: „(12) Ochranné pásma a ochranné podmienky
    určené podľa doterajších predpisov sa považujú za ochranné pásma určené podľa tohto zákona“
    (538/2005 § 50) for a decree declaring the protection zones of a spa. The content of such a
    regulation (an individual measure in the form of a regulation) lives on under the new act."""
    want = _stems(title)
    for s in re.split(r"(?<=[.;])\s+(?=\(\d|§|[A-ZÁČĎÉÍĽĹŇÓÔŔŠŤÚÝŽ])", text):
        m = re.search(r"(?:určen|uznan|vyhlásen|vydan|ustanoven|schválen|chránen|zriaden)\w*\s+(?:\S+\s+){0,2}?"
                      r"(?:podľa\s+(?:doterajš|predchádzajúc|pôvodn)\w+\s+(?:predpis|zákon|právn)\w*"
                      r"|do\s+(?:nadobudnutia\s+)?účinnosti\s+tohto\s+zákona)"
                      r"[^.;]{0,40}?\s+sa\s+považuj\w+\s+za", s)
        if not m:
            continue
        subject = re.sub(r"^\(\d+\)\s*", "", s[:m.start()]).strip()
        if not subject or re.match(r"(?:Povolen|Rozhodnut|Konani|Osvedčen|Licenci|Oprávnen|Zmluv|Žiadost)", subject):
            continue
        if len(_stems(subject) & want) >= 2 or any(re.search(a, subject, re.I) and re.search(b, title, re.I)
                                                   for a, b in _DEEMED_CATEGORIES):
            return s.strip()[:500]
    return None


def _add_months(d: date, n: int) -> date:
    y, m = divmod(d.month - 1 + n, 12)
    return date(d.year + y, m + 1, 1) - timedelta(days=1) if d.day == 1 else date(d.year + y, m + 1, min(d.day, 28))


def generic_carry_over(text: str, anchor: str) -> str | None:
    """A transitional sentence of the cited act itself that keeps rules issued under the cited section,
    e.g. „Vzory tlačív daňových priznaní ustanovených podľa § 15 v znení účinnom do 31. decembra 2019
    zostávajú v platnosti“ (563/2009 § 165i). It names the section, not the regulation's number."""
    m = re.match(r"paragraf-([0-9]+[a-z]*)", anchor or "")
    if not m:
        return None
    sec = re.compile(rf"§\s*{m.group(1)}(?![0-9a-z])")
    for s in re.split(r"(?<=[.;])\s+(?=\(\d|[A-ZÁČĎÉÍĽĹŇÓÔŔŠŤÚÝŽ])", text):
        if sec.search(s) and _KEEP.search(s) and re.search(r"v\s+znení\s+účinnom\s+do|vydan|ustanoven", s):
            return s.strip()[:400]
    return None


def _crude_text(raw: str) -> str:
    """Fast plain text of a cached page (tags stripped, entities for spaces resolved); enough for
    clause searches, ~50x faster than a full parse."""
    import html as _html
    return P.norm(_html.unescape(re.sub(r"<[^>]+>", " ", raw)))


# Nominative only: „… v znení vyhlášky č. 207/2018 Z. z. a vyhlášky č. 477/2021 Z. z.“ names amendments.
_REG_NOUN = r"(?:vyhláška|nariadenie|výnos|opatrenie|zákon|smernica|úprava|oznámenie|rozhodnutie)(?![a-zžščťľýáíéúäôňď])"
_REPEAL_ITEM_SPLIT = re.compile(r";|\s\d{1,2}\.\s+(?=[a-zľščťžýáíéúäôň])|\s[a-z]\)\s+|\s(?:a|ako aj)\s+(?=" + _REG_NOUN + ")")


def text_repeals(text: str) -> set[str]:
    """Regulations a promulgated text repeals in full in its own words: „Zrušuje sa vyhláška Ministerstva
    zdravotníctva … č. 62/1994 Z. z. …“ (252/1997 § 4) or „Zrušujú sa: 1. zákon č. 20/1966 Zb. …, 2. …“.
    Slov-Lex sometimes records such a repeal on neither page. Partial repeals („Zrušuje sa § 5
    vyhlášky …“, „… čl. I zákona …“, „… okrem § 3“) and the amending acts named after „v znení“ are not
    counted: only the first number of a list item that starts with the kind of regulation."""
    out: set[str] = set()
    for m in re.finditer(r"\bZrušuj(?:e|ú)\s+sa\s*:?\s*", text):
        seg = text[m.end():m.end() + 4000]
        end = re.search(r"\bnadobúda\w*\s+účinnos|\s§\s*\d+[a-z]?\s+(?:Tento|Táto|Toto|Účinnos)|\bČl\.\s*[IVX]+\b", seg)
        seg = seg[:end.start()] if end else seg[:1500]
        for item in _REPEAL_ITEM_SPLIT.split(seg):
            item = re.sub(r"^(?:\d{1,2}\.|[a-z]\))\s*", "", item.strip(" ,:"))
            if not re.match(_REG_NOUN, item) or re.search(r"\bokrem\b", item):
                continue
            first = re.search(r"č\.\s*(\d+)\s*/\s*(\d{4})", item)
            if first and not re.search(r"§|\bčl\.|\bčasť|\bpríloh|\bbod", item[:first.start()]):
                out.add(f"{int(first.group(1))}/{first.group(2)}")
    return out


def _files_containing(directory: Path, needle: str) -> list[Path]:
    """Cached version pages containing a fixed string (grep is much faster than reading in Python)."""
    try:
        out = subprocess.run(["grep", "-lFr", "--include=static__SK__ZZ__*__*__*.html*", needle, str(directory)],
                             capture_output=True, text=True, check=False).stdout
        return [Path(x) for x in out.splitlines()]
    except FileNotFoundError:  # no grep: slow path
        return [f for f in directory.glob("static__SK__ZZ__*__*__*.html*") if needle.encode() in f.read_bytes()]


def _split_id(act_id: str) -> tuple[int, int]:
    num, year = act_id.split("/")
    return int(year), int(num)


class CorpusBuilder:
    def __init__(self, client: SlovLex, out_dir: str | Path = "data/records"):
        self.sl = client
        self.out = Path(out_dir)
        self.out.mkdir(parents=True, exist_ok=True)
        self._hist: dict[str, list[P.Version]] = {}

    # -- index -------------------------------------------------------------------------

    def index(self, years: list[int]) -> list[P.IndexEntry]:
        entries = []
        for y in years:
            h = self.sl.year_index(y)
            if h:
                entries += [e for e in P.parse_year_index(h, y) if e.kind]
        return entries

    # -- helpers -----------------------------------------------------------------------

    def history(self, act_id: str) -> list[P.Version]:
        if act_id not in self._hist:
            y, n = _split_id(act_id)
            h = self.sl.history(y, n)
            self._hist[act_id] = P.parse_history(h) if h else []
        return self._hist[act_id]

    def _versions_for(self, act_id: str, dates: list[date]) -> list[P.Version]:
        """Versions of the act in force on each date; falls back to the published text."""
        hist = self.history(act_id)
        chosen: list[P.Version] = []
        for d in dates:
            v = P.version_on(hist, d)
            if v is None:
                # The act (or its relevant amendment) was not yet effective: use the nearest
                # later version, else the text as published.
                later = [x for x in hist if x.valid_from and x.valid_from > d]
                v = later[0] if later else next((x for x in hist if x.version == "vyhlasene_znenie"), None)
            if v and v.version not in {c.version for c in chosen}:
                chosen.append(v)
        return chosen

    def act_status(self, act_id: str) -> dict:
        """In force today, scheduled end and repealing act(s) of a cited act."""
        hist = self.history(act_id)
        cur = in_force_today(hist)
        h = self._text(act_id, cur.version) if cur else None
        return S.status(hist, P.parse_relations(h) if h else {})

    def repeal_index(self) -> dict[str, set[str]]:
        """repealed id -> acts whose relations panel says „Predpis ruší …“, over every cached page.
        Some regulations show no repeal (and no end date) on their own page: 134/2011 was repealed by
        § 15 of 392/2015, which only the repealer's page records. Built once per run (a grep plus a
        regex per page, a few seconds)."""
        if getattr(self, "_repeals", None) is None:
            idx: dict[str, set[str]] = {}
            for f in _files_containing(self.sl.cache_dir, "Predpis ruší"):
                m = re.match(r"static__SK__ZZ__(\d{4})__(\d+)", f.name)
                if not m:
                    continue
                act = f"{int(m.group(2))}/{m.group(1)}"
                h = f.read_text(encoding="utf-8", errors="replace")
                i = h.find("Predpis ruší")
                j = h.find("accordion_relations", i + 20)
                for y, n in re.findall(r"ZZ/(\d{4})/(\d+)/", h[i:j if j > 0 else i + 50000]):
                    rid = f"{int(n)}/{y}"
                    if rid != act:
                        idx.setdefault(rid, set()).add(act)
            # Repeals stated only in the repealer's promulgated text (252/1997 § 4 repeals 62/1994).
            for f in _files_containing(self.sl.cache_dir, "Zru"):  # "Zruš" may be an entity
                m = re.match(r"static__SK__ZZ__(\d{4})__(\d+)__vyhlasene_znenie", f.name)
                if not m:
                    continue
                act = f"{int(m.group(2))}/{m.group(1)}"
                for rid in text_repeals(_crude_text(f.read_text(encoding="utf-8", errors="replace"))):
                    if rid != act:
                        idx.setdefault(rid, set()).add(act)
            self._repeals = idx
        return self._repeals

    def repealed_in_cache(self, reg_id: str, today: date | None = None, also: list[str] = ()) -> list[str]:
        """Repealers of reg_id (from the repeal index, plus `also`) that have taken effect."""
        today = today or date.today()
        out = []
        for act in sorted(set(self.repeal_index().get(reg_id, ())) | set(also)):
            start = self.effective_from(act)
            if start and start <= today:
                out.append(act)
        return out

    def effective_from(self, act: str) -> date | None:
        """First effective date of an act: from its history, or, when Slov-Lex lists only the promulgated
        text (35/2025), from its own words „Táto vyhláška nadobúda účinnosť 1. marca 2025“."""
        dated = [v for v in self.history(act) if v.valid_from]
        if dated:
            return min(v.valid_from for v in dated)
        t = _crude_text(self._text(act, "vyhlasene_znenie") or "")
        m = re.search(r"\b(?:Tento|Táto|Toto)\s+(?:\w+\s+){1,3}?nadobúda\s+účinnosť\s+(\d{1,2}\.\s*\w+\s+\d{4})", t)
        return P.parse_sk_date(m.group(1)) if m else None

    def status_fields(self, is_amendment: bool, own_hist: list[P.Version], relations: dict,
                      reg_id: str | None = None) -> dict:
        """Record fields on the regulation's own status, including whether it is a spent amendment."""
        own = S.status(own_hist, relations)
        if reg_id and own["in_force"] and not own.get("ends_on"):
            # Open-ended history, yet a repealing act that has taken effect: Slov-Lex sometimes records the
            # repeal only in the relations panel (21/2009) or only on the repealer's page (134/2011).
            reps = self.repealed_in_cache(reg_id, also=own["repealed_by"])
            if reps:
                own = {**own, "in_force": False, "repealed_by": reps, "repeal_from_repealer": True}
        amends = {b: S.status(self.history(b)) for b in relations.get("Predpis mení", [])} if is_amendment else {}
        spent = S.spent_amendment(is_amendment, amends)
        return {"in_force": own["in_force"] and not spent, "status": own, "amends": amends,
                "spent_amendment": spent}

    def _keep_limit(self, act: str, clause: dict) -> str | None:
        if clause.get("date"):
            return clause["date"]
        if clause.get("months"):
            dated = [v for v in self.history(act) if v.valid_from]
            if dated:
                return str(_add_months(dated[0].valid_from, clause["months"]))
        return None

    def carried_over_by(self, ids: list[str], repealers: list[str], limits: dict | None = None,
                        repealed: str | None = None, conditions: dict | None = None,
                        title: str | None = None, deemed: dict | None = None) -> list[str]:
        """Repealing acts whose text keeps one of `ids` in force ("zostáva v platnosti"), by number or, for
        the act `repealed`, by a clause keeping every regulation issued under it."""
        found = []
        for rep in repealers:
            hist = self.history(rep)
            cur = in_force_today(hist)
            h = self._text(rep, cur.version) if cur else None
            if not h:
                continue
            t = P.norm(P._doc(h).text_content())
            for rid in ids:
                num, year = rid.split("/")
                cl = keep_clause(t, num, year)
                if cl:
                    found.append(rep)
                    if limits is not None and self._keep_limit(rep, cl):
                        limits[rep] = self._keep_limit(rep, cl)
                    break
            else:
                g = repealer_generic_keep(t, repealed) if repealed else None
                if g:
                    found.append(rep)
                    if limits is not None and g.get("date"):
                        limits[rep] = g["date"]
                    if conditions is not None and g.get("until_replaced"):
                        conditions[rep] = g["text"]
                    continue
                d = repealer_deeming_clause(t, title) if title else None
                if d:
                    found.append(rep)
                    if deemed is not None:
                        deemed[rep] = d
        return found

    def carried_over_in_cache(self, ids: list[str], exclude: set[str], limits: dict | None = None) -> list[str]:
        """Fallback: cached act versions (any act) with a clause keeping one of `ids` in force.

        The clause can sit in a sibling act of the same reform rather than in the repealing act
        (decree 453/2000 is kept alive by building act 25/2025, while 50/1976 was repealed by
        200/2022). Only what is already cached is searched, so coverage grows with the crawl.
        """
        found: set[str] = set()
        for rid in ids:
            num, year = rid.split("/")
            for f in _files_containing(self.sl.cache_dir, f"{num}/{year}"):
                m = re.match(r"static__SK__ZZ__(\d{4})__(\d+)__", f.name)
                act = f"{int(m.group(2))}/{m.group(1)}" if m else None
                if not act or act in exclude or act in found or act == rid:
                    continue
                raw = f.read_text(encoding="utf-8", errors="replace")
                if "zostáva" not in raw:
                    continue
                cl = keep_clause(_crude_text(raw), num, year)
                if cl:
                    found.add(act)
                    if limits is not None and self._keep_limit(act, cl):
                        limits[act] = self._keep_limit(act, cl)
        return sorted(found)

    def add_carry_over(self, record: dict) -> None:
        """Look for a transitional clause keeping the regulation alive when a cited act has lapsed or a
        cited provision has disappeared (the clause may sit in the repealing act or in any other act).
        Time limits set by the clause go to record["carry_over_until"] (act -> ISO date)."""
        ids = [record["id"], *record.get("amends", {})]
        found: set[str] = set()
        limits: dict[str, str] = {}
        conditions: dict[str, str] = {}
        deemed: dict[str, str] = {}
        for act, a in record["acts"].items():
            st = a.get("status") or {}
            if not st.get("in_force") and st.get("ends_on"):
                reps = st.get("repealed_by") or []
                st["carried_over_by"] = self.carried_over_by(ids, reps, limits, act, conditions,
                                                             (record.get("regulation") or {}).get("title"), deemed) or \
                    self.carried_over_in_cache(ids, set(reps) | set(record.get("amends", {})), limits)
                found |= set(st["carried_over_by"])
        if not found and any(c.get("current_found") is False for c in record["citations"]):
            found |= set(self.carried_over_in_cache(ids, set(record.get("amends", {})), limits))
        record["carried_over_by"] = sorted(found)
        record["carry_over_until"] = {k: v for k, v in limits.items() if k in found}
        record["carry_over_conditional"] = {k: v for k, v in conditions.items() if k in found}
        record["carry_over_deemed"] = {k: v for k, v in deemed.items() if k in found}

    def add_published_check(self, record: dict) -> None:
        """A cited unit found in no consolidated version: is it in the act as published? (Slov-Lex
        consolidations occasionally drop whole sections, e.g. §§ 51-53 of 530/2011.)"""
        for c in record["citations"]:
            checks = c.get("checks") or []
            if not c.get("anchor") or not checks or any(k["found"] for k in checks) or "found_in_published" in c:
                continue
            y, n = _split_id(c["target"])
            h = self.sl.version(y, n)
            el = P.find_element(P._doc(h), c["anchor"]) if h else None
            c["found_in_published"] = el is not None
            if el is not None:
                c["published_text"] = P.element_text(el, 3000)

    def add_generic_carry_over(self, record: dict) -> None:
        """Transitional clauses of the cited act itself, for citations whose delegation changed or vanished."""
        texts: dict[str, str | None] = {}
        for c in record["citations"]:
            c.pop("generic_carry_over", None)
            checks = [k for k in c.get("checks") or [] if k.get("found")]
            if not c.get("anchor") or not checks:
                continue
            gone = c.get("current_found") is False
            changed = len({P.is_delegation(k.get("unit_text", "")) or any(
                P.is_delegation(t) for t in k.get("lead_texts", [])) for k in checks}) > 1
            not_now = "current_unit_text" in c and not (P.is_delegation(c["current_unit_text"]) or any(
                P.is_delegation(t) for t in c.get("current_lead_texts", [])))
            if not (gone or changed or not_now):
                continue
            t = c["target"]
            if t not in texts:
                cur = (record["acts"].get(t) or {}).get("current_version")
                h = self._text(t, cur) if cur else None
                texts[t] = P.norm(P._doc(h).text_content()) if h else None
            g = generic_carry_over(texts[t], c["anchor"]) if texts[t] else None
            if g:
                c["generic_carry_over"] = g

    def refresh_status(self, record: dict) -> dict:
        """Recompute status fields of a stored record (cheap: histories and current pages only)."""
        hist = self.history(record["id"])
        rel = record["regulation"].get("relations", {})
        record.update(self.status_fields(record["is_amendment"], hist, rel, record["id"]))
        self.add_published_check(record)
        for t, a in record["acts"].items():
            a["status"] = self.act_status(t)
        if record["in_force"]:
            self.add_carry_over(record)
            self.add_delegation_match(record)
        self.add_generic_carry_over(record)
        return record

    def add_delegation_match(self, record: dict) -> None:
        """Key-word match against today's act, for citations whose text was not found verbatim."""
        for c in record["citations"]:
            bm = c.get("current_best_match")
            if not bm or bm.get("ratio", 0) >= RENUMBERED_RATIO or not c.get("current_version"):
                continue
            old = next((k for k in reversed(c["checks"]) if k["found"]), None)
            h = self._text(c["target"], c["current_version"])
            if old and h:
                c["current_delegation_match"] = delegation_match(P._doc(h), old.get("own_text") or old["unit_text"])

    def _text(self, act_id: str, version: str) -> str | None:
        y, n = _split_id(act_id)
        return self.sl.version(y, n, version)

    # -- build -------------------------------------------------------------------------

    def build(self, entry: P.IndexEntry, force: bool = False) -> dict | None:
        path = self.out / f"{entry.year}-{entry.num:04d}.json"
        if path.exists() and not force:
            return json.loads(path.read_text(encoding="utf-8"))

        html_text = self.sl.version(entry.year, entry.num)
        if not html_text:
            return None
        try:
            reg = P.parse_regulation(html_text, entry.id)
        except ValueError:
            return None  # e.g. items published only as a notice (výnos) without full text

        own_hist = self.history(entry.id)
        eff = next((v.valid_from for v in own_hist if v.valid_from), None)
        current = in_force_today(own_hist)
        repealed_by = reg.relations.get("Predpis je zrušený", [])
        st = self.status_fields(entry.is_amendment, own_hist, reg.relations, entry.id)
        in_force = st["in_force"]

        dates = [d for d in (date.fromisoformat(reg.issued_on) if reg.issued_on else None, eff) if d]
        targets = sorted({c.target for c in reg.citations})
        acts: dict[str, dict] = {}
        for t in targets:
            vers = self._versions_for(t, dates) if dates else []
            hist = self.history(t)
            cur = in_force_today(hist)
            acts[t] = {
                "versions_checked": [asdict(v) | {"valid_from": str(v.valid_from), "valid_to": str(v.valid_to)}
                                     for v in vers],
                "current_version": cur.version if cur else None,
                "current_valid_from": str(cur.valid_from) if cur else None,
                "delegations": [],
                "title": "",
                "status": self.act_status(t),
            }
            docs = {}
            for v in vers:
                h = self._text(t, v.version)
                if h:
                    docs[v.version] = h
            acts[t]["_docs"] = docs
            # Enabling clauses in the version in force when the regulation took effect.
            if docs:
                last = list(docs.values())[-1]
                try:
                    acts[t]["title"] = P.parse_regulation(last, t).title
                except ValueError:
                    pass
                dels, total = [], 0
                for d in P.find_delegations(last):
                    total += len(d.text)
                    if total > MAX_DELEGATION_CHARS:
                        dels.append({"anchor": "...", "heading": "",
                                     "text": "[ZOZNAM SKRÁTENÝ: ďalšie splnomocňovacie ustanovenia vynechané]"})
                        break
                    dels.append(asdict(d))
                acts[t]["delegations"] = dels

        citations = []
        for c in reg.citations:
            rec = asdict(c) | {"label": P.anchor_label(c.anchor) if c.anchor else None, "checks": []}
            if c.anchor:
                for ver, h in acts[c.target]["_docs"].items():
                    doc = P._doc(h)
                    el = P.find_element(doc, c.anchor)
                    chk = {"version": ver, "found": el is not None}
                    if el is None and re.match(r"paragraf-[^.]+\.pismeno-", c.anchor):
                        # "§ 66 písm. l)" where the § has numbered paragraphs: the letter sits in ods. 1
                        alt = c.anchor.replace(".pismeno-", ".odsek-1.pismeno-", 1)
                        el = P.find_element(doc, alt)
                        if el is not None:
                            chk = {"version": ver, "found": True, "found_as": alt}
                    if el is not None:
                        unit = el.getparent() if c.is_range and el.getparent() is not None else el
                        chk["unit_text"] = P.element_text(unit, 6000)
                        if unit is not el:  # a range („písm. f) až h)“): keep the first cited item for matching
                            chk["own_text"] = P.element_text(el, 3000)
                        chk["lead_texts"] = P.lead_texts(unit)
                        chk["unit_is_delegation"] = P.is_delegation(chk["unit_text"]) or any(
                            P.is_delegation(t) for t in chk["lead_texts"])
                        par = P.container_paragraf(el)
                        chk["paragraf_text"] = P.element_text(par, 12000) if par is not unit else ""
                        chk["paragraf_is_delegation"] = P.is_delegation(chk["paragraf_text"] or chk["unit_text"])
                    rec["checks"].append(chk)
                # Does the enabling provision still exist today?
                cur = acts[c.target]["current_version"]
                if in_force and cur:
                    h = self._text(c.target, cur)
                    cdoc = P._doc(h) if h else None
                    rec["current_version"] = cur
                    rec["current_found"] = (P.find_element(cdoc, c.anchor) is not None) if h else None
                    old = next((k for k in reversed(rec["checks"]) if k["found"]), None)
                    changed = False
                    if h and rec["current_found"] and old:
                        el = P.find_element(cdoc, c.anchor)
                        u = el.getparent() if c.is_range and el.getparent() is not None else el
                        changed = difflib.SequenceMatcher(
                            None, P.norm(old["unit_text"])[:600], P.norm(P.element_text(u, 6000))[:600]
                        ).ratio() < RENUMBERED_RATIO
                    if h and (not rec["current_found"] or changed):
                        if old:
                            own = old.get("own_text") or (
                                old["unit_text"].split("\n")[0] if not c.is_range else old["unit_text"])
                            ratio, anchor, text = best_match(cdoc, P.norm(own).lstrip("()0123456789a-z) "))
                            rec["current_best_match"] = {"ratio": round(ratio, 3), "anchor": anchor,
                                                         "label": P.anchor_label(anchor) if anchor else None,
                                                         "text": text[:500]}
                            if ratio < RENUMBERED_RATIO:
                                rec["current_delegation_match"] = delegation_match(
                                    cdoc, old.get("own_text") or old["unit_text"])
                    if h and rec["current_found"]:
                        el = P.find_element(cdoc, c.anchor)
                        unit = el.getparent() if c.is_range and el.getparent() is not None else el
                        rec["current_unit_text"] = P.element_text(unit, 6000)
                        rec["current_lead_texts"] = P.lead_texts(unit)
            citations.append(rec)

        for a in acts.values():
            a.pop("_docs", None)

        record = {
            "id": entry.id,
            "year": entry.year,
            "num": entry.num,
            "kind": entry.kind,
            "is_amendment": entry.is_amendment,
            "index_title": entry.title,
            "regulation": reg.to_dict() | {"citations": None},
            "effective_from": str(eff) if eff else None,
            "in_force": in_force,
            "repealed_by": repealed_by,
            **{k: v for k, v in st.items() if k != "in_force"},
            "current_version": current.version if current else None,
            "citations": citations,
            "acts": acts,
            "source_url": f"https://static.slov-lex.sk/static/SK/ZZ/{entry.year}/{entry.num}/vyhlasene_znenie.html",
        }
        if in_force:
            self.add_carry_over(record)
        self.add_generic_carry_over(record)
        self.add_published_check(record)
        path.write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
        return record


def load_records(records_dir: str | Path = "data/records") -> list[dict]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(Path(records_dir).glob("*.json"))]
