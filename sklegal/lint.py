"""Deterministic screening of corpus records.

These checks need no model and run in seconds over the whole corpus. They catch the
*mechanical* failure modes of an enabling citation. They cannot catch the failure in
Ringe & Folkerts' German cases: a provision whose subject matter the cited clause does
not cover. That takes reading, which the LLM stages do. Lint scores are used to order
the LLM queue and are reported next to LLM findings.
"""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass

from .areas import classify
from .parse import anchor_label, is_delegation

RENUMBERED_RATIO = 0.9  # keep in step with corpus.RENUMBERED_RATIO
REWORDED_SCORE = 0.75   # share of key words of the old delegation found in an enabling unit today


def _moved(c: dict) -> str | None:
    """Label of the unit the delegation moved to, by text similarity or by key words."""
    bm = c.get("current_best_match") or {}
    same_letter = bm.get("anchor") and bm["anchor"].split(".")[-1] == (c.get("anchor") or "").split(".")[-1] \
        and "." in bm["anchor"]
    if (bm.get("ratio", 0) >= RENUMBERED_RATIO or (same_letter and bm.get("ratio", 0) >= 0.8)) \
            and bm.get("anchor") != c.get("anchor"):
        return f"{bm['label']} ({bm['ratio']:.0%} identical)"
    dm = c.get("current_delegation_match") or {}
    if dm.get("score", 0) >= REWORDED_SCORE and dm.get("anchor") != c.get("anchor"):
        return f"{dm['label']} (reworded; {dm['score']:.0%} of key words shared: „{dm['text'][:120]}“)"
    return None

SEVERITY = {"high": 3, "medium": 2, "low": 1, "info": 0}


@dataclass
class Flag:
    code: str
    severity: str
    detail: str


def _other_live_basis(r: dict, c: dict, anchored: list[dict]) -> dict | None:
    """Another cited provision, of a different act still in force, that exists today and is enabling
    (aproximation decrees cite 19/2002 § 2(1) next to the act they implement: 116/2005)."""
    for o in anchored:
        if o is c or o["target"] == c["target"] or o.get("current_found") is False:
            continue
        if not (((r.get("acts", {}).get(o["target"]) or {}).get("status") or {}).get("in_force")):
            continue
        lc = _latest_check(o)
        unit = o.get("current_unit_text") or (lc or {}).get("unit_text")
        leads = o.get("current_lead_texts") or (lc or {}).get("lead_texts")
        if lc and lc.get("found") and _enabling(unit, leads):
            return o
    return None


def _enabling(unit_text: str | None, lead_texts: list[str] | None) -> bool:
    return is_delegation(unit_text or "") or any(is_delegation(t) for t in lead_texts or [])


def _latest_check(c: dict) -> dict | None:
    return c["checks"][-1] if c.get("checks") else None


def _expired_keep(r: dict) -> list[str]:
    """Transitional keep-alive clauses whose time limit has passed (the regulation lapsed by statute,
    whatever Slov-Lex says)."""
    from datetime import date
    today = str(date.today())
    return [f"{a} (until {d})" for a, d in sorted((r.get("carry_over_until") or {}).items()) if d < today]


def _live_bases(r: dict) -> list[str]:
    """Regulations amended by r that are still in force (an amendment's text lives on in them)."""
    if not r.get("is_amendment"):
        return []
    if r.get("amends"):
        return sorted(b for b, st in r["amends"].items() if st and st.get("in_force"))
    # No „Predpis mení“ relation: take the base from the title („… ktorou sa dopĺňa vyhláška … č. 67/2002 Z. z.“,
    # or a výnos known only by its file number „č. 206-2006/02288“); its status is then unknown.
    m = re.search(r"(?:mení|dopĺňa|menia|dopĺňajú)\s.*?č\.\s*([\d-]+/\d+)", r.get("index_title") or "")
    return [f"{m.group(1)} (from the title)"] if m else []


def is_extension_order(r: dict) -> bool:
    """Výnos extending a higher-level collective agreement (2/1991): it lasts only as long as the
    agreement it extends, so it is not a standing rule even though it is never formally repealed."""
    return "rozšírení záväznosti kolektívnej zmluvy" in (r.get("index_title") or "")


_YEAR_IN_TITLE = re.compile(r"\b(?:v|na|za)\s+(?:roku|rok|roky)\s+(\d{4})\b")


# „… na akademický rok 2009/2010 sú …“ in the first section: the last year named counts
_YEAR_IN_BODY = re.compile(r"\bna\s+(?:akademický\s+|kalendárny\s+|školský\s+|hospodársky\s+)?rok\s+(?:\d{4}/)?(\d{4})\b")


_PERIOD_IN_BODY = re.compile(r"\b(?:v|na)\s+(?:období|čase|obdobie|čas)\s+od\s+\d{1,2}\.\s*\w+\s+\d{4}\s+do\s+\d{1,2}\.\s*\w+\s+(\d{4})\b")


def past_year_in_title(r: dict) -> int | None:
    """A regulation for one named year („o sumách vianočného príspevku v roku 2010“): spent once the year
    is over, although never formally repealed."""
    from datetime import date
    body = (r.get("regulation") or {}).get("body", "")[:600]
    m = _YEAR_IN_TITLE.search(r.get("index_title") or "") or _YEAR_IN_BODY.search(body) or _PERIOD_IN_BODY.search(body)
    return int(m.group(1)) if m and int(m.group(1)) < date.today().year else None


_BASIS_CODES = {"BASIS_GONE_WHILE_IN_FORCE", "BASIS_ACT_REPEALED", "BASIS_NO_LONGER_ENABLING",
                "DELEGATION_CHANGED_BEFORE_EFFECT", "CITED_PROVISION_NOT_ENABLING"}


def lint_record(r: dict) -> list[Flag]:
    flags = _lint_record_inner(r)
    if not r.get("in_force"):
        # Historical defects of regulations no longer in force are worth recording, not ranking.
        flags = [Flag(f.code, "low", f"[not in force] {f.detail}") if f.severity in ("medium", "high") else f
                 for f in flags]
    if _live_bases(r):
        # An amendment's text now lives in the regulation it amended; a basis problem is judged there.
        flags = [Flag(f.code, "low", f"[amendment; judge on {', '.join(_live_bases(r))}] {f.detail}")
                 if f.code in _BASIS_CODES and f.severity in ("medium", "high") else f for f in flags]
    return flags


_AMOUNTS = re.compile(r"(?:upravuj\w+|o\s+zvýšení|o\s+úprave|zvyšuj\w+)\s+(?:\w+\s+){0,2}(?:sum|náhrad|dôchodk)",
                      re.I)


_TERRITORIAL = re.compile(r"o\s+(?:zmene\s+názvu|rozdelení|zlúčení|zrušení|zriadení)\s+(?:\w+\s+){0,2}obc", re.I)


_PURE_REPEAL = re.compile(
    r"(?:\s*(?:§\s*\d+\w*|Čl\.\s*[IVX\d]+)\s*)?\s*Zrušuj\w*\s+sa\b[^§]*?"
    r"(?:§\s*\d+\w*|Čl\.\s*[IVX\d]+)\s*(?:Tát\w+|Toto|Tento)\s+[^.]*?nadobúda\s+účinnos\w+[^§]*")


def is_pure_repealer(r: dict) -> bool:
    """A regulation whose body only repeals other regulations and sets its own effective date (175/2005:
    „§ 1 Zrušuje sa vyhláška … č. 156/2004 Z. z. … § 2 Táto vyhláška nadobúda účinnosť 1. mája 2005.“)."""
    return bool(_PURE_REPEAL.fullmatch((r.get("regulation") or {}).get("body") or ""))


def _lint_record_inner(r: dict) -> list[Flag]:
    if r.get("in_force") and _AMOUNTS.search(r.get("index_title") or ""):
        inner = [f for f in _lint_record(r) if f.severity != "info"]
        if any(f.code in ("BASIS_ACT_REPEALED", "BASIS_GONE_WHILE_IN_FORCE") for f in inner):
            return [Flag("AMOUNT_ADJUSTMENT_SUPERSEDED", "info",
                         "Adjusts amounts under a power or an act that has since lapsed: a one-off adjustment, "
                         f"spent once applied; later changes follow the new rules ({'; '.join(f.detail[:120] for f in inner)})")]
    if r.get("in_force") and past_year_in_title(r):
        inner = [f for f in _lint_record(r) if f.severity != "info"]
        if inner:
            return [Flag("TIME_LIMITED_BY_TITLE", "info",
                         f"Regulation for the year {past_year_in_title(r)} (title); treated as spent "
                         f"(other checks: {', '.join(sorted({f.code for f in inner}))})")]
    if r.get("in_force") and _expired_keep(r):
        return [Flag("CARRY_OVER_EXPIRED", "info",
                     f"Kept in force only for a limited time by {', '.join(_expired_keep(r))}: it has lapsed by "
                     "statute, although Slov-Lex shows no end date "
                     f"(other checks: {', '.join(sorted({f.code for f in _lint_record(r)})) or 'none'})")]
    if r.get("in_force") and _TERRITORIAL.search(r.get("index_title") or ""):
        inner = [f for f in _lint_record(r) if f.severity != "info"]
        if inner:
            return [Flag("ONE_OFF_TERRITORIAL_CHANGE", "info",
                         "Renames, divides, merges or transfers municipalities: a change made once on its effective "
                         f"date, whatever happened to the power since (other checks: "
                         f"{', '.join(sorted({f.code for f in inner}))})")]
    if r.get("in_force") and is_pure_repealer(r):
        inner = [f for f in _lint_record(r) if f.severity != "info"]
        if inner:
            return [Flag("REPEALER_SPENT", "info",
                         "Its only content is the repeal of other regulations, done once it took effect; "
                         f"nothing is left to apply (other checks: {', '.join(sorted({f.code for f in inner}))})")]
    if is_extension_order(r):
        return [Flag("COLLECTIVE_AGREEMENT_EXTENSION", "info",
                     "Extends a higher-level collective agreement for its term; not a standing rule "
                     f"(other checks: {', '.join(sorted({f.code for f in _lint_record(r)})) or 'none'})")]
    return _lint_record(r)


def _lint_record(r: dict) -> list[Flag]:
    flags: list[Flag] = []
    kind = r["kind"]
    strict = kind in ("vyhlaska", "vynos")  # Art. 123: needs an express statutory delegation
    cites = r["citations"]
    anchored = [c for c in cites if c.get("anchor")]

    if not anchored:
        flags.append(Flag(
            "NO_PROVISION_CITED", "high" if strict else "info",
            "Preamble links to no specific provision"
            + ("" if strict else " (a government regulation may rest on Art. 120(1) Constitution)")
            + f": „{r['regulation']['preamble'][:300]}“",
        ))

    for c in anchored:
        label = f"{c.get('label') or c['anchor']} ({c['target']})"
        checks = c.get("checks") or []
        if checks and not any(k["found"] for k in checks) and c.get("found_in_published"):
            flags.append(Flag(
                "CITED_PROVISION_NOT_CONSOLIDATED", "low",
                f"{label} is in the act as published but in none of Slov-Lex's consolidated versions "
                f"({', '.join(k['version'] for k in checks)}): probably a consolidation gap. Published text: "
                f"„{(c.get('published_text') or '')[:200]}“",
            ))
            continue
        if checks and not any(k["found"] for k in checks):
            flags.append(Flag(
                "CITED_PROVISION_MISSING", "high",
                f"{label} does not exist in any version in force on the issue or effective date "
                f"({', '.join(k['version'] for k in checks)}). Cited as „{c['text']}“",
            ))
            continue
        last = _latest_check(c)
        if last and last.get("found_as"):
            flags.append(Flag(
                "CITATION_IMPRECISE", "info",
                f"{label} cited without the paragraph number; the letter exists as "
                f"{anchor_label(last['found_as'])} (formal imprecision in the opening formula)",
            ))
        if "[odkaz opravený" in c.get("text", ""):
            flags.append(Flag("CITATION_LINK_FIXED", "info",
                              f"{label}: the Slov-Lex link points elsewhere than its text; the text was followed "
                              f"(„{c['text']}“)"))
        if "[z textu" in c.get("text", ""):
            flags.append(Flag("CITATION_FROM_TEXT", "info",
                              f"{label}: Slov-Lex has no link in the opening formula; citation read from the text"))
        # Recomputed from stored text so that improvements to the detector need no re-crawl.
        keep = c.get("generic_carry_over")
        if last and last["found"] and not (
                _enabling(last.get("unit_text"), last.get("lead_texts"))
                or is_delegation(last.get("paragraf_text", ""))):
            earlier = next((k for k in checks[:-1] if k.get("found")
                            and _enabling(k.get("unit_text"), k.get("lead_texts"))), None)
            if earlier:
                flags.append(Flag(
                    "DELEGATION_CHANGED_BEFORE_EFFECT", "info" if keep else ("medium" if strict else "low"),
                    f"{label} was an enabling clause when the regulation was issued (version {earlier['version']}) "
                    f"but no longer on its effective date (version {last['version']})"
                    + (f"; the act keeps rules issued under it: „{keep}“" if keep else ""),
                ))
            elif any(o is not c and _latest_check(o)
                     and _enabling(_latest_check(o).get("unit_text"), _latest_check(o).get("lead_texts"))
                     for o in anchored):
                flags.append(Flag(
                    "CITED_PROVISION_NOT_ENABLING", "low",
                    f"{label} contains no recognisable enabling language (version {last['version']}); another "
                    "cited provision is enabling, so it is probably cited for its subject matter",
                ))
            elif "[z textu" in c.get("text", ""):
                flags.append(Flag(
                    "CITED_PROVISION_NOT_ENABLING", "low",
                    f"{label} contains no recognisable enabling language (version {last['version']}); the "
                    "citation was read from unlinked text, where only the last unit before each act is taken",
                ))
            else:
                flags.append(Flag(
                    "CITED_PROVISION_NOT_ENABLING", "medium" if strict else "low",
                    f"{label} contains no recognisable enabling language (version {last['version']})",
                ))
        if r.get("in_force") and c.get("current_found") is False:
            bm = c.get("current_best_match") or {}
            moved = _moved(c)
            if moved:
                flags.append(Flag(
                    "BASIS_RENUMBERED", "info",
                    f"{label} is now {moved} in the version in force today; the delegation survives",
                ))
            elif r.get("carried_over_by"):
                flags.append(Flag(
                    "BASIS_CARRIED_OVER", "info",
                    f"{label} no longer exists today, but {', '.join(r['carried_over_by'])} keeps the regulation "
                    "in force by a transitional clause",
                ))
            elif keep:
                flags.append(Flag(
                    "BASIS_CARRIED_OVER", "info",
                    f"{label} no longer exists today, but the act keeps rules issued under it: „{keep}“",
                ))
            elif _live_bases(r):
                flags.append(Flag(
                    "AMENDMENT_BASIS_GONE", "low",
                    f"Amending regulation: {label} no longer exists today ({c.get('current_version')}). The amended "
                    f"text now lives in {', '.join(_live_bases(r))}; judge the gap on that regulation's record",
                ))
            elif [x for x in r.get("_rebased_by") or [] if x[1]["target"] == c["target"]]:
                a, o, _ = [x for x in r["_rebased_by"] if x[1]["target"] == c["target"]][0]
                flags.append(Flag(
                    "BASIS_REBASED", "info",
                    f"{label} no longer exists today, but the later amending regulation {a} was issued under "
                    f"{o.get('label')} ({o['target']}), still in force and enabling: the issuer re-based it",
                ))
            elif _other_live_basis(r, c, anchored):
                o = _other_live_basis(r, c, anchored)
                flags.append(Flag(
                    "BASIS_GONE_WHILE_IN_FORCE", "low",
                    f"{label} no longer exists in the version of the act in force today ({c.get('current_version')}), "
                    f"but the regulation also rests on {o.get('label')} ({o['target']}), still in force and enabling",
                ))
            else:
                flags.append(Flag(
                    "BASIS_GONE_WHILE_IN_FORCE", "medium",
                    f"Regulation is still in force, but {label} no longer exists in the version of the act in "
                    f"force today ({c.get('current_version')})"
                    + (f"; closest surviving text {bm['label']} is only {bm['ratio']:.0%} similar" if bm else ""),
                ))
        elif r.get("in_force") and c.get("current_found") and last and last.get("found") \
                and _enabling(last.get("unit_text"), last.get("lead_texts")) \
                and "current_unit_text" in c and not _enabling(c["current_unit_text"], c.get("current_lead_texts")):
            moved = _moved(c)
            if moved:
                flags.append(Flag(
                    "BASIS_RENUMBERED", "info",
                    f"{label} now holds other text; the delegation moved to {moved}",
                ))
            elif keep:
                flags.append(Flag(
                    "BASIS_CARRIED_OVER", "info",
                    f"{label} no longer reads as an enabling clause, but the act keeps rules issued under it: „{keep}“",
                ))
            else:
                flags.append(Flag(
                    "BASIS_NO_LONGER_ENABLING", "low",
                    f"{label} still exists but no longer reads as an enabling clause, and its former "
                    f"text was not found elsewhere in the act in force today ({c.get('current_version')})",
                ))

    flags += _status_flags(r, {c["target"] for c in anchored})

    implemented = set(r["regulation"].get("relations", {}).get("Predpis vykonáva", []))
    cited_acts = {c["target"] for c in cites}
    extra = implemented - cited_acts
    if implemented and extra:
        flags.append(Flag(
            "RELATION_NOT_CITED", "info",
            f"Slov-Lex lists the regulation as implementing {', '.join(sorted(extra))}, not cited in the preamble",
        ))
    return flags


def _status_flags(r: dict, targets: set[str]) -> list[Flag]:
    """Flags from the in-force status of the regulation, the acts it amends and the acts it cites."""
    flags: list[Flag] = []
    if r.get("spent_amendment"):
        flags.append(Flag(
            "AMENDMENT_SPENT", "info",
            f"Amending regulation whose base act(s) {', '.join(sorted(r.get('amends', {})))} are no longer in force; "
            "treated as not in force",
        ))
        return flags
    if not r.get("in_force"):
        return flags
    own_end = (r.get("status") or {}).get("ends_on")
    base_ends = [b.get("ends_on") for b in (r.get("amends") or {}).values()]
    if not own_end and base_ends and all(base_ends):
        own_end = max(base_ends)  # an amendment has effect only as long as the acts it amends
    live_cited = sorted(t for t in targets if ((r.get("acts", {}).get(t) or {}).get("status") or {}).get("in_force"))
    for t in sorted(targets):
        st = (r.get("acts", {}).get(t) or {}).get("status")
        if not st:
            continue
        by = f" (repealed by {', '.join(st['repealed_by'])})" if st.get("repealed_by") else ""
        if not st["in_force"] and st.get("ends_on") and st.get("carried_over_by"):
            flags.append(Flag(
                "BASIS_CARRIED_OVER", "info",
                f"Cited act {t} ended on {st['ends_on']}{by}, but {', '.join(st['carried_over_by'])} keeps the "
                "regulation in force by a transitional clause"
                + "".join(f" (until {d})" for a, d in sorted((r.get("carry_over_until") or {}).items()))
                + "".join(f" (only until regulations issued under {a} take effect: check for a replacement)"
                          for a in sorted(r.get("carry_over_conditional") or {}))
                + "".join(f" (by deeming what was set under the old rules to be set under {a}: „{d[:200]}“)"
                          for a, d in sorted((r.get("carry_over_deemed") or {}).items())),
            ))
        elif not st["in_force"] and st.get("ends_on") and (_live_bases(r) or live_cited):
            why = (f"the amended text lives on in {', '.join(_live_bases(r))}; judge it on that record"
                   if _live_bases(r) else f"other cited acts remain in force ({', '.join(live_cited)})")
            flags.append(Flag(
                "BASIS_ACT_REPEALED", "low",
                f"Cited act {t} ended on {st['ends_on']}{by}, but {why}",
            ))
        elif not st["in_force"] and st.get("ends_on") and [x for x in r.get("_rebased_by") or []
                                                           if (x[2] or "") > st["ends_on"]]:
            a, o, _ = [x for x in r["_rebased_by"] if (x[2] or "") > st["ends_on"]][0]
            flags.append(Flag(
                "BASIS_REBASED", "info",
                f"Cited act {t} ended on {st['ends_on']}{by}, but the later amending regulation {a} was issued "
                f"under {o.get('label')} ({o['target']}), still in force and enabling: the issuer re-based it",
            ))
        elif not st["in_force"] and st.get("ends_on"):
            flags.append(Flag(
                "BASIS_ACT_REPEALED", "medium",
                f"Regulation is still in force, but the cited act {t} ended on {st['ends_on']}{by}. "
                "No transitional clause keeping it in force was found in the repealing act; check other acts of "
                "the same reform (the clause can sit in a sibling act)",
            ))
        elif st["in_force"] and st.get("ends_on"):
            if own_end and own_end <= st["ends_on"]:
                flags.append(Flag(
                    "BASIS_REPEAL_SCHEDULED", "info",
                    f"Cited act {t} ends on {st['ends_on']}{by}; the regulation itself ends on {own_end}",
                ))
            else:
                flags.append(Flag(
                    "BASIS_REPEAL_SCHEDULED", "low",
                    f"Cited act {t} is scheduled to end on {st['ends_on']}{by}, but the regulation has no "
                    "scheduled end: it will outlive its basis unless repealed or carried over",
                ))
    return flags


def score(flags: list[Flag]) -> int:
    return sum(SEVERITY[f.severity] for f in flags)


TRIAGE_CLEARS = {"false_positive", "resolved", "spent", "carried_over"}


def apply_triage(fl: list[Flag], t: dict | None) -> list[Flag]:
    """Manual triage (reports/triage.json): a cleared record keeps its flags, downgraded to info."""
    if not t:
        return fl
    if t["verdict"] in TRIAGE_CLEARS:
        fl = [Flag(f.code, "info", f"[{f.severity} before triage] {f.detail}") for f in fl]
    elif t["verdict"] == "orphan":  # a real gap without practical effect: kept visible, not a candidate
        fl = [Flag(f.code, "low" if f.severity in ("medium", "high") else f.severity,
                   f"[{f.severity} before triage] {f.detail}" if f.severity in ("medium", "high") else f.detail)
              for f in fl]
    sev = "info" if t["verdict"] in TRIAGE_CLEARS else ("medium" if t["verdict"] == "candidate" else "low")
    return fl + [Flag("TRIAGED", sev, f"{t['verdict']}: {t['note']}")]


def load_triage(path) -> dict:
    import json
    from pathlib import Path
    p = Path(path)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def _live_enabling_citations(r: dict) -> list[dict]:
    """Citations of `r` to an act in force today whose cited provision exists today and is enabling."""
    out = []
    for c in r.get("citations") or []:
        if not c.get("anchor") or c.get("current_found") is False:
            continue
        if not (((r.get("acts", {}).get(c["target"]) or {}).get("status") or {}).get("in_force")):
            continue
        lc = _latest_check(c)
        unit = c.get("current_unit_text") or (lc or {}).get("unit_text")
        leads = c.get("current_lead_texts") or (lc or {}).get("lead_texts")
        if lc and lc.get("found") and _enabling(unit, leads):
            out.append(c)
    return out


def rebasing_index(records: list[dict]) -> dict[str, list[tuple[str, dict, str | None]]]:
    """For each regulation, the later regulations that amended it while citing a live enabling provision
    (NBS decree 607/2008, issued under the euro-era § 17e(5) of 566/1992, amended 465/2001, whose own
    § 17h basis was gone): the issuer re-based the amended regulation on the new delegation."""
    by_id = {r["id"]: r for r in records}
    idx: dict[str, list[tuple[str, dict, str | None]]] = {}
    for r in records:
        bases = set(r.get("amends") or {})
        for b in bases:
            if b in by_id:
                idx.setdefault(b, [])
        for c in _live_enabling_citations(r):
            for b in bases:
                idx.setdefault(b, []).append((r["id"], c, r.get("effective_from")))
    for r in records:
        for a in ((r.get("regulation") or {}).get("relations") or {}).get("Predpis je menený", []):
            am = by_id.get(a)
            if am and r["id"] not in (am.get("amends") or {}):
                for c in _live_enabling_citations(am):
                    idx.setdefault(r["id"], []).append((a, c, am.get("effective_from")))
    return {k: v for k, v in idx.items() if v}


def lint_all(records: list[dict], triage: dict | None = None) -> list[dict]:
    out = []
    reb = rebasing_index(records)
    for r in records:
        r["_rebased_by"] = reb.get(r["id"], [])
        fl = apply_triage(lint_record(r), (triage or {}).get(r["id"]))
        ar = classify(r)
        out.append({"id": r["id"], "kind": r["kind"], "title": r["index_title"], "in_force": r["in_force"],
                    "area": ar["primary"], "areas": ar["areas"], "area_basis": ar["basis"],
                    "score": score(fl), "flags": [asdict(f) for f in fl]})
    out.sort(key=lambda x: (-x["score"], x["id"]))
    return out
