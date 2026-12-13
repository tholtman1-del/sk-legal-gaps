"""Build one JSON record per piece of secondary legislation.

A record holds everything the later stages need, so lint and LLM review never touch the network:
  * the regulation as published (preamble, cited enabling provisions, full body text);
  * for every cited act, the consolidated version(s) in force when the regulation was issued and
    when it took effect, with the text of each cited provision and of its enclosing §;
  * every enabling clause found in those versions (to spot an uncited, or missing, basis);
  * whether the cited provisions still exist in the act's current version.
"""

from __future__ import annotations

import json
from dataclasses import asdict
from datetime import date
from pathlib import Path

from . import parse as P
from .slovlex import SlovLex

MAX_DELEGATION_CHARS = 40000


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
        current = own_hist[-1] if own_hist else None
        repealed_by = reg.relations.get("Predpis je zrušený", [])
        in_force = bool(current and current.valid_to is None and not repealed_by)

        dates = [d for d in (date.fromisoformat(reg.issued_on) if reg.issued_on else None, eff) if d]
        targets = sorted({c.target for c in reg.citations})
        acts: dict[str, dict] = {}
        for t in targets:
            vers = self._versions_for(t, dates) if dates else []
            hist = self.history(t)
            cur = hist[-1] if hist else None
            acts[t] = {
                "versions_checked": [asdict(v) | {"valid_from": str(v.valid_from), "valid_to": str(v.valid_to)}
                                     for v in vers],
                "current_version": cur.version if cur else None,
                "current_valid_from": str(cur.valid_from) if cur else None,
                "delegations": [],
                "title": "",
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
                    if el is not None:
                        unit = el.getparent() if c.is_range and el.getparent() is not None else el
                        chk["unit_text"] = P.element_text(unit, 6000)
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
                    rec["current_found"] = (P.find_element(P._doc(h), c.anchor) is not None) if h else None
                    if h and rec["current_found"]:
                        el = P.find_element(P._doc(h), c.anchor)
                        rec["current_unit_is_delegation"] = P.is_delegation(P.element_text(
                            el.getparent() if c.is_range else el, 6000))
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
            "current_version": current.version if current else None,
            "citations": citations,
            "acts": acts,
            "source_url": f"https://static.slov-lex.sk/static/SK/ZZ/{entry.year}/{entry.num}/vyhlasene_znenie.html",
        }
        path.write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
        return record


def load_records(records_dir: str | Path = "data/records") -> list[dict]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(Path(records_dir).glob("*.json"))]
