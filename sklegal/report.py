"""Merge lint, analysis and verification results into a reviewable Markdown report."""

from __future__ import annotations

import json
from pathlib import Path

from .areas import AREAS

MATERIAL = {"NO_STATUTORY_BASIS", "EXCEEDS_DELEGATED_SCOPE", "WRONG_ISSUER", "CONTRA_LEGEM",
            "OBLIGATION_OR_RIGHTS_LIMIT_WITHOUT_LAW", "CITED_BASIS_NONEXISTENT"}
VERDICT_RANK = {"CONFIRMED": 0, "WEAKENED": 1, None: 2, "REBUTTED": 3}
LEVEL = {"high": 0, "medium": 1, "low": 2}


def _load_dir(d: Path) -> dict[str, dict]:
    out = {}
    for p in sorted(d.glob("*.json")):
        j = json.loads(p.read_text(encoding="utf-8"))
        y, n = p.stem.split("-")
        out[f"{int(n)}/{y}"] = j
    return out


def _current_text(path: Path = Path("reports/current_text_check.json")) -> dict:
    """(regulation, provision) -> status, as written by `python3 -m sklegal.currency`."""
    if not path.exists():
        return {}
    return {(x["id"], x["provision"]): x["status"] for x in json.loads(path.read_text(encoding="utf-8"))}


def collect(data: Path) -> list[dict]:
    lint = {x["id"]: x for x in json.loads((data / "lint.json").read_text(encoding="utf-8"))} \
        if (data / "lint.json").exists() else {}
    analyses = _load_dir(data / "analysis") if (data / "analysis").exists() else {}
    verifs = _load_dir(data / "verify") if (data / "verify").exists() else {}
    rechecks = _load_dir(data / "recheck") if (data / "recheck").exists() else {}
    confirms = _load_dir(data / "confirm") if (data / "confirm").exists() else {}
    current = _current_text()
    rows = []
    for rid, a in analyses.items():
        if "_error" in a:
            continue
        verdicts = {v["finding_index"]: v for v in verifs.get(rid, {}).get("verdicts", [])}
        # a re-check on the repaired text replaces the verdicts and may add findings, verified separately
        recheck = rechecks.get(rid, {})
        verdicts.update({v["finding_index"]: v for v in recheck.get("verdicts", [])})
        old = a.get("findings", [])
        verdicts.update({len(old) + v["finding_index"]: v | {"finding_index": len(old) + v["finding_index"]}
                         for v in confirms.get(rid, {}).get("verdicts", [])})
        for i, f in enumerate(old + recheck.get("new_findings", [])):
            v = verdicts.get(i)
            gap = (v or {}).get("revised_gap_type") or f["gap_type"]
            rows.append({
                "id": rid, "title": lint.get(rid, {}).get("title", ""),
                "area": lint.get(rid, {}).get("area", "other"), "areas": lint.get(rid, {}).get("areas", ["other"]),
                "in_force": lint.get(rid, {}).get("in_force"),
                "lint_score": lint.get(rid, {}).get("score", 0),
                "finding": f, "verdict": (v or {}).get("verdict"), "verification": v,
                "gap": gap, "material": gap in MATERIAL,
                "current": current.get((rid, f.get("provision", ""))),
            })
    rows.sort(key=lambda r: (VERDICT_RANK[r["verdict"]], not r["material"],
                             LEVEL[r["finding"]["confidence"]], -r["lint_score"], r["id"]))
    return rows


def _url(rid: str) -> str:
    n, y = rid.split("/")
    return f"https://static.slov-lex.sk/static/SK/ZZ/{y}/{n}/vyhlasene_znenie.html"


def _in(areas: set[str] | None, tags: list[str]) -> bool:
    return not areas or bool(areas & set(tags))


def write_report(data: Path, out: Path, include_rebutted: bool = False, areas: set[str] | None = None) -> dict:
    rows = [r for r in collect(data) if _in(areas, r["areas"])]
    lint = json.loads((data / "lint.json").read_text(encoding="utf-8")) if (data / "lint.json").exists() else []
    lint = [x for x in lint if _in(areas, x.get("areas", ["other"]))]
    analysed_ids = set(_load_dir(data / "analysis")) if (data / "analysis").exists() else set()
    analysed_ids &= {x["id"] for x in lint}
    analysed = len(analysed_ids)
    shown = [r for r in rows if include_rebutted or r["verdict"] != "REBUTTED"]
    public = [r for r in shown if r["finding"]["harm_potential"] != "high"]
    withheld = [r for r in shown if r["finding"]["harm_potential"] == "high"]

    counts: dict[str, int] = {}
    for r in rows:
        counts[r["verdict"] or "unverified"] = counts.get(r["verdict"] or "unverified", 0) + 1

    L = [
        "# Candidate gaps in the statutory basis of Slovak secondary legislation",
        "",
        "**Machine-generated candidates for expert review. None of these is a legal conclusion.** "
        "See `docs/LEGAL_BACKGROUND.md` for the legal test and `DISCLOSURE.md` before sharing.",
        "",
        f"* Regulations screened by lint: {len(lint)}; with at least one lint flag (score > 0): "
        f"{sum(1 for x in lint if x['score'] > 0)}",
        f"* Regulations analysed by the model: {analysed}",
        f"* Candidate findings: {len(rows)} ({', '.join(f'{k}: {v}' for k, v in sorted(counts.items()))})",
        f"* Shown below: {len(public)}; withheld for private disclosure (high harm potential): {len(withheld)}",
    ]
    if areas:
        L.append(f"* Areas: {', '.join(sorted(areas))}")
    L += ["", "## By area", "",
          "Primary area per regulation; a regulation may carry several tags "
          "(see `sklegal/areas.py`).", "",
          "| Area | Regulations | Lint-flagged | Analysed | Candidates shown |", "|---|---|---|---|---|"]
    for ar in AREAS:
        regs = [x for x in lint if x.get("area", "other") == ar]
        if not regs:
            continue
        ids = {x["id"] for x in regs}
        L.append(f"| {AREAS[ar]} | {len(regs)} | {sum(1 for x in regs if x['score'] > 0)} | "
                 f"{len(ids & analysed_ids)} | {sum(1 for r in public if r['area'] == ar)} |")
    L.append("")
    if withheld:
        L += ["## Withheld (high harm potential, details in data/ only)", "",
              "| Regulation | Gap type | Verdict |", "|---|---|---|"]
        L += [f"| {r['id']} | {r['gap']} | {r['verdict'] or 'unverified'} |" for r in withheld]
        L.append("")

    L += ["## Candidates", ""]
    public.sort(key=lambda r: list(AREAS).index(r["area"]))  # stable: keeps ranking within an area
    current_area = None
    for k, r in enumerate(public, 1):
        f, v = r["finding"], r["verification"] or {}
        if r["area"] != current_area:
            current_area = r["area"]
            L += [f"### {AREAS[current_area]}", ""]
        L += [
            f"#### {k}. {r['id']} Z. z.: {f['provision']} ({r['gap']}{', material' if r['material'] else ', formal'})",
            "",
            f"*{r['title']}*  ",
            f"Areas: {', '.join(r['areas'])}  ",
            f"Source: {_url(r['id'])}  ",
            f"In force: {r['in_force']} · Lint score: {r['lint_score']} · Analyst confidence: {f['confidence']} · "
            f"Harm potential: {f['harm_potential']} · **Verifier: {r['verdict'] or 'not run'}**"
            + (f" · **Current text: {r['current']}**" if r["current"] not in (None, "unchanged") else ""),
            "",
            f"> {f['regulation_quote']}",
            "",
            f"**Closest delegation:** {f['closest_delegation']}" + (f": „{f['delegation_quote']}“" if f['delegation_quote'] else ""),
            "",
            f"**Analysis:** {f['explanation']}",
            "",
        ]
        if f.get("uncited_basis_that_would_cover_it"):
            L += [f"**Uncited basis that might cover it:** {f['uncited_basis_that_would_cover_it']}", ""]
        L += [f"**Practical consequence:** {v.get('revised_practical_consequence') or f['practical_consequence']}", ""]
        if v:
            L += [f"**Strongest defence (verifier):** {v['strongest_defence']}", ""]
            if v.get("human_checks"):
                L += ["**Human checks before publication:**"] + [f"- [ ] {c}" for c in v["human_checks"]] + [""]

    L += ["## Lint-only flags (not yet analysed by the model)", "",
          "| Regulation | Area | Score | Flags |", "|---|---|---|---|"]
    for x in lint:
        if x["score"] >= 2 and x["id"] not in analysed_ids:
            L.append(f"| [{x['id']}]({_url(x['id'])}) | {x.get('area', 'other')} | {x['score']} | "
                     + "; ".join(f"{fl['code']}: {fl['detail'][:160]}" for fl in x["flags"] if fl["severity"] != "info")
                     .replace("|", "/") + " |")
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    return {"findings": len(rows), "shown": len(public), "withheld": len(withheld)}
