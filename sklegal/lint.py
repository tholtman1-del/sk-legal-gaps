"""Deterministic screening of corpus records.

These checks need no model and run in seconds over the whole corpus. They catch the
*mechanical* failure modes of an enabling citation. They cannot catch the failure in
Ringe & Folkerts' German cases: a provision whose subject matter the cited clause does
not cover. That takes reading, which the LLM stages do. Lint scores are used to order
the LLM queue and are reported next to LLM findings.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

from .areas import classify
from .parse import anchor_label, is_delegation

RENUMBERED_RATIO = 0.9  # keep in step with corpus.RENUMBERED_RATIO
REWORDED_SCORE = 0.75   # share of key words of the old delegation found in an enabling unit today


def _moved(c: dict) -> str | None:
    """Label of the unit the delegation moved to, by text similarity or by key words."""
    bm = c.get("current_best_match") or {}
    if bm.get("ratio", 0) >= RENUMBERED_RATIO and bm.get("anchor") != c.get("anchor"):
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


def _enabling(unit_text: str | None, lead_texts: list[str] | None) -> bool:
    return is_delegation(unit_text or "") or any(is_delegation(t) for t in lead_texts or [])


def _latest_check(c: dict) -> dict | None:
    return c["checks"][-1] if c.get("checks") else None


def lint_record(r: dict) -> list[Flag]:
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
        if "[z textu" in c.get("text", ""):
            flags.append(Flag("CITATION_FROM_TEXT", "info",
                              f"{label}: Slov-Lex has no link in the opening formula; citation read from the text"))
        # Recomputed from stored text so that improvements to the detector need no re-crawl.
        if last and last["found"] and not (
                is_delegation(last.get("unit_text", ""))
                or any(is_delegation(t) for t in last.get("lead_texts", []))
                or is_delegation(last.get("paragraf_text", ""))):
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
    for t in sorted(targets):
        st = (r.get("acts", {}).get(t) or {}).get("status")
        if not st:
            continue
        by = f" (repealed by {', '.join(st['repealed_by'])})" if st.get("repealed_by") else ""
        if not st["in_force"] and st.get("ends_on") and st.get("carried_over_by"):
            flags.append(Flag(
                "BASIS_CARRIED_OVER", "info",
                f"Cited act {t} ended on {st['ends_on']}{by}, but {', '.join(st['carried_over_by'])} keeps the "
                "regulation in force by a transitional clause",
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


def lint_all(records: list[dict]) -> list[dict]:
    out = []
    for r in records:
        fl = lint_record(r)
        ar = classify(r)
        out.append({"id": r["id"], "kind": r["kind"], "title": r["index_title"], "in_force": r["in_force"],
                    "area": ar["primary"], "areas": ar["areas"], "area_basis": ar["basis"],
                    "score": score(fl), "flags": [asdict(f) for f in fl]})
    out.sort(key=lambda x: (-x["score"], x["id"]))
    return out
