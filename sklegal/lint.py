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
from .parse import is_delegation

SEVERITY = {"high": 3, "medium": 2, "low": 1, "info": 0}


@dataclass
class Flag:
    code: str
    severity: str
    detail: str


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
            flags.append(Flag(
                "BASIS_GONE_WHILE_IN_FORCE", "medium",
                f"Regulation is still in force, but {label} no longer exists in the act's current version",
            ))
        elif r.get("in_force") and c.get("current_found") and c.get("current_unit_is_delegation") is False \
                and last and last.get("unit_is_delegation"):
            flags.append(Flag(
                "BASIS_NO_LONGER_ENABLING", "low",
                f"{label} still exists but no longer reads as an enabling clause",
            ))

    implemented = set(r["regulation"].get("relations", {}).get("Predpis vykonáva", []))
    cited_acts = {c["target"] for c in cites}
    extra = implemented - cited_acts
    if implemented and extra:
        flags.append(Flag(
            "RELATION_NOT_CITED", "info",
            f"Slov-Lex lists the regulation as implementing {', '.join(sorted(extra))}, not cited in the preamble",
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
