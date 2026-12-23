"""Work packets for running the model stages in Claude Code sessions instead of through the API.

`make` writes self-contained batches into the repository (prompt files plus instructions), so a fresh
session with only a clone of the repo, no API key and no `data/` folder, can work through one batch
and push its results to `results/`. `check` validates a batch's results against the same JSON
schemas the API pipeline uses; `import` copies valid results into `data/` for `sklegal report`.

Layout:
    batches/README.md              session protocol
    batches/ANALYST.md, VERIFIER.md  instructions and output schema (same text as the API prompts)
    batches/manifest.json          batch -> stage, ids, size
    batches/analysis/A001/TASK.md  the batch's checklist, plus one <yyyy-nnnn>.txt prompt per regulation
    results/analysis/<yyyy-nnnn>.json, results/verify/<yyyy-nnnn>.json   written by the sessions
"""

from __future__ import annotations

import csv
import json
import shutil
from pathlib import Path

from . import llm
from .currency import current_record, current_text_stems, wording_note
from .parse import _doc, container_paragraf, element_text, find_back_references, find_element
from .slovlex import SlovLex

STAGES = {"analysis": ("A", "ANALYST.md"), "verify": ("V", "VERIFIER.md"),
          "recheck": ("R", "RECHECKER.md"),
          "confirm": ("C", "VERIFIER.md")}  # verification of the findings a re-check added


def stem(rid: str) -> str:
    n, y = rid.split("/")
    return f"{y}-{int(n):04d}"


def rid_of(stem_: str) -> str:
    y, n = stem_.split("-")
    return f"{int(n)}/{y}"


# --------------------------------------------------------------------------------------
# Schema check (a small subset of JSON Schema: enough for ANALYSIS_SCHEMA and VERIFY_SCHEMA)
# --------------------------------------------------------------------------------------

def validate(obj, schema: dict, path: str = "$") -> list[str]:
    t = schema.get("type")
    errs: list[str] = []
    if t == "object":
        if not isinstance(obj, dict):
            return [f"{path}: expected an object"]
        props = schema.get("properties", {})
        for k in schema.get("required", []):
            if k not in obj:
                errs.append(f"{path}: missing '{k}'")
        for k, v in obj.items():
            if k.startswith("_") and path == "$":  # _meta and the like
                continue
            if k not in props:
                if schema.get("additionalProperties") is False:
                    errs.append(f"{path}: unexpected key '{k}'")
                continue
            errs += validate(v, props[k], f"{path}.{k}")
    elif t == "array":
        if not isinstance(obj, list):
            return [f"{path}: expected an array"]
        for i, v in enumerate(obj):
            errs += validate(v, schema["items"], f"{path}[{i}]")
    elif t == "string":
        if not isinstance(obj, str):
            errs.append(f"{path}: expected a string")
    elif t == "boolean":
        if not isinstance(obj, bool):
            errs.append(f"{path}: expected true/false")
    elif t == "integer":
        if not isinstance(obj, int) or isinstance(obj, bool):
            errs.append(f"{path}: expected an integer")
    if "enum" in schema and obj not in schema["enum"]:
        errs.append(f"{path}: {obj!r} is not one of {schema['enum']}")
    return errs


def check_result(stage: str, obj: dict, n_findings: int | None = None) -> list[str]:
    schema = {"analysis": llm.ANALYSIS_SCHEMA, "verify": llm.VERIFY_SCHEMA, "recheck": llm.RECHECK_SCHEMA,
              "confirm": llm.VERIFY_SCHEMA}[stage]
    errs = validate(obj, schema)
    if stage != "analysis" and not errs and n_findings is not None:
        got = sorted(v["finding_index"] for v in obj["verdicts"])
        if got != list(range(n_findings)):
            errs.append(f"$.verdicts: finding_index values {got}, expected 0..{n_findings - 1}, one each")
    return errs


def _findings_prompt(r: dict, sl, s: str, findings: list[dict], on_current: set[str], ask: str) -> str:
    """A prompt asking for verdicts on `findings`, on the same text basis as the analysis of `s`."""
    note = ""
    if s in on_current:
        rec = current_record(r, sl) or add_full_sections(r, sl)
    else:
        rec = add_full_sections(r, sl)
        note = wording_note(sl, *(int(x) for x in s.split("-")), findings)
    listed = "\n\n".join(f"### Finding {i}\n{json.dumps(f, ensure_ascii=False, indent=1)}"
                          for i, f in enumerate(findings))
    return (llm.render_record(add_back_references(rec, sl)) + note
            + f"\n\n<candidate_findings>\n{listed}\n</candidate_findings>\n\n{ask}")


# --------------------------------------------------------------------------------------
# Making batches
# --------------------------------------------------------------------------------------

def _done(stage: str, root: Path, data: Path) -> set[str]:
    out = set()
    for d in (root / "results" / stage, data / stage):
        if d.exists():
            out |= {p.stem for p in d.glob("*.json")}
    return out


def _pack(items: list[tuple[str, str, str]], max_chars: int, max_items: int) -> list[list[tuple[str, str, str]]]:
    """items: (stem, text, group). A new batch starts when the budget is used up or the group changes
    from the priority group to the rest."""
    batches, cur, size = [], [], 0
    for it in items:
        if cur and (size + len(it[1]) > max_chars or len(cur) >= max_items or cur[-1][2] != it[2]):
            batches.append(cur)
            cur, size = [], 0
        cur.append(it)
        size += len(it[1])
    if cur:
        batches.append(cur)
    return batches


FULL_SECTION_CHARS = 150_000
_CUT = "[TEXT SKRÁTENÝ"


def add_full_sections(r: dict, sl) -> dict:
    """The record with shortened cited units and enclosing sections replaced by their full text,
    so that powers listed late in a long section are not lost. A repeated section is shown once."""
    citations, shown = [], set()
    for c in r["citations"]:
        checks = []
        for k in c.get("checks", []):
            if k.get("found") and (_CUT in k.get("unit_text", "") or _CUT in k.get("paragraf_text", "")):
                num, year = c["target"].split("/")
                html_text = sl.version(int(year), int(num), k["version"])
                el = find_element(_doc(html_text), k.get("found_as") or c["anchor"]) if html_text else None
                if el is not None:
                    unit = el.getparent() if c.get("is_range") and el.getparent() is not None else el
                    par = container_paragraf(el)
                    k = k | {"unit_text": element_text(unit, FULL_SECTION_CHARS),
                             "paragraf_text": element_text(par, FULL_SECTION_CHARS) if par is not unit else ""}
                    if k["paragraf_text"]:
                        key = (c["target"], k["version"], par.get("id"))
                        if key in shown:
                            k["paragraf_text"] = f"[the same section as shown above for act {c['target']}]"
                        shown.add(key)
            checks.append(k)
        citations.append(c | {"checks": checks} if "checks" in c else c)
    return r | {"citations": citations}


def add_back_references(r: dict, sl) -> dict:
    """The record with units of each cited act's current version that refer to a cited provision."""
    refs = []
    for c in r["citations"]:
        version = (r["acts"].get(c["target"]) or {}).get("current_version")
        if not c.get("anchor") or not version:
            continue
        num, year = c["target"].split("/")
        html_text = sl.version(int(year), int(num), version)
        if not html_text:
            continue
        for label, text in find_back_references(html_text, c["anchor"]):
            refs.append({"target": c["target"], "cites": c["label"], "label": label, "text": text})
    return r | {"back_references": refs}


def make(stage: str, data: Path, root: Path = Path("."), max_chars: int = 900_000, max_items: int = 30,
         include_repealed: bool = False, include_amendments: bool = False) -> list[dict]:
    from .corpus import load_records
    prefix, guide = STAGES[stage]
    sl = SlovLex(data / "cache")
    recs = {r["id"]: r for r in load_records(data / "records")}
    lint = {x["id"]: x for x in json.loads((data / "lint.json").read_text(encoding="utf-8"))}
    done = _done(stage, root, data)
    bdir = root / "batches"
    manifest_path = bdir / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    queued = {s for b in manifest.values() if b["stage"] == stage for s in b["items"]}

    items = []
    if stage == "analysis":
        for rid, r in recs.items():
            s = stem(rid)
            if s in done or s in queued:
                continue
            if not include_repealed and not r["in_force"]:
                continue
            if not include_amendments and r["is_amendment"]:
                continue
            lx = lint.get(rid, {})
            flags = [f for f in lx.get("flags", [])]
            text = llm.render_record(current_record(r, sl) or add_full_sections(r, sl), flags)
            group = "flagged" if lx.get("score", 0) > 0 else "rest"
            first_act = r["citations"][0]["target"] if r["citations"] else ""
            key = (group != "flagged", -lx.get("score", 0) if group == "flagged" else 0,
                   lx.get("area", "other"), first_act, r["year"], r["num"])
            items.append((key, (s, text, group)))
    elif stage == "recheck":  # analyses whose prompt lacked text (parser fix) or annexes
        on_current = current_text_stems(root)
        missing: dict[str, int] = {}
        for name, cols in (("parser_fix_affected.tsv", ("body_chars_missing", "statute_chars_missing")),
                           ("annexes_missing.tsv", ("annex_characters",))):
            lines = (root / "reports" / name).read_text(encoding="utf-8").splitlines()
            for row in csv.DictReader([ln for ln in lines if not ln.startswith("#")], delimiter="\t"):
                missing[row["regulation"]] = missing.get(row["regulation"], 0) + sum(int(row[c] or 0) for c in cols)
        for s, chars in missing.items():
            if s in done or s in queued or rid_of(s) not in recs:
                continue
            res = json.loads((root / "results" / "analysis" / f"{s}.json").read_text(encoding="utf-8"))
            r = recs[rid_of(s)]
            if res["findings"]:
                text = _findings_prompt(r, sl, s, res["findings"], on_current,
                                        "Return one verdict per earlier finding, using its index, "
                                        "then any new findings.")
            else:  # nothing to re-judge: analyse afresh, on the current text like the later analyses
                flags = list(lint.get(r["id"], {}).get("flags", []))
                text = (llm.render_record(current_record(r, sl) or add_full_sections(r, sl), flags)
                        + "\n\nThere are no earlier findings: return an empty `verdicts` list and put any "
                          "gap in `new_findings`.")
            # findings to re-judge first, then the most text missing
            items.append(((not res["findings"], -chars, s), (s, text, "all")))
    elif stage == "confirm":  # findings added by a re-check, not yet verified
        on_current = current_text_stems(root)
        for p in sorted((root / "results" / "recheck").glob("*.json")):
            s = p.stem
            new = json.loads(p.read_text(encoding="utf-8")).get("new_findings")
            if s in done or s in queued or not new or rid_of(s) not in recs:
                continue
            text = _findings_prompt(recs[rid_of(s)], sl, s, new, on_current,
                                    "Return one verdict per finding, using its index.")
            items.append(((s,), (s, text, "all")))
    else:  # verify: analyses with findings and no verdicts yet
        ana_dirs = [root / "results" / "analysis", data / "analysis"]
        seen = set()
        on_current = current_text_stems(root)
        for d in ana_dirs:
            for p in sorted(d.glob("*.json")) if d.exists() else []:
                s = p.stem
                if s in seen or s in done or s in queued:
                    continue
                seen.add(s)
                res = json.loads(p.read_text(encoding="utf-8"))
                if "_error" in res or not res.get("findings") or rid_of(s) not in recs:
                    continue
                findings = "\n\n".join(f"### Finding {i}\n{json.dumps(f, ensure_ascii=False, indent=1)}"
                                       for i, f in enumerate(res["findings"]))
                rec, note = recs[rid_of(s)], ""
                if s in on_current:  # analysed on the current text: verify on the same
                    rec = current_record(rec, sl) or add_full_sections(rec, sl)
                else:
                    rec = add_full_sections(rec, sl)
                    note = wording_note(sl, *(int(x) for x in s.split("-")), res["findings"])
                text = (llm.render_record(add_back_references(rec, sl)) + note
                        + f"\n\n<candidate_findings>\n{findings}\n"
                        "</candidate_findings>\n\nReturn one verdict per finding, using its index.")
                items.append(((s,), (s, text, "all")))
    items.sort(key=lambda x: x[0])
    packed = _pack([x[1] for x in items], max_chars, max_items)

    n0 = max((int(k[1:]) for k in manifest if k.startswith(prefix)), default=0)
    made = []
    for i, batch in enumerate(packed, n0 + 1):
        bid = f"{prefix}{i:03d}"
        d = bdir / stage / bid
        d.mkdir(parents=True, exist_ok=True)
        for s, text, _ in batch:
            (d / f"{s}.txt").write_text(text, encoding="utf-8")
        chars = sum(len(t) for _, t, _ in batch)
        info = {"stage": stage, "items": [s for s, _, _ in batch], "chars": chars,
                "approx_tokens": chars // 3, "group": batch[0][2]}
        if stage == "analysis":
            areas = sorted({lint.get(rid_of(s), {}).get("area", "other") for s, _, _ in batch})
            info["areas"] = areas
        manifest[bid] = info
        (d / "TASK.md").write_text(_task_md(bid, stage, guide, batch), encoding="utf-8")
        made.append({"batch": bid, **info})
    bdir.mkdir(exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    write_guides(bdir)
    return made


def _task_md(bid: str, stage: str, guide: str, batch) -> str:
    lines = [
        f"# Batch {bid} ({stage}, {len(batch)} regulations)",
        "",
        f"Follow `batches/README.md`. Instructions and output schema: `batches/{guide}`.",
        f"Write one result per prompt to `results/{stage}/<same name>.json`, then run",
        f"`python3 -m sklegal.batches check {bid}`, commit only those result files and push.",
        "",
        "| # | Prompt | Regulation | Result |",
        "|---|---|---|---|",
    ]
    for i, (s, text, _) in enumerate(batch, 1):
        title = next((ln[len("title: "):] for ln in text.splitlines() if ln.startswith("title: ")), "")
        lines.append(f"| {i} | `{s}.txt` | {rid_of(s)}: {title[:90]} | `results/{stage}/{s}.json` |")
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------------------
# Guides for the sessions
# --------------------------------------------------------------------------------------

README = """\
# Session batches

The model stages of the pipeline (`analyze`, then `verify`) are split into batches that a Claude Code
session can do by hand, with no API key and no `data/` folder. Each batch folder holds one prompt
file per regulation (`<year>-<number>.txt`, the exact text the API pipeline would send) and a
`TASK.md` checklist. `manifest.json` lists every batch with its size.

## Protocol for a session working on batch `<ID>`

1. Read `batches/ANALYST.md` (for `A…` batches) or `batches/VERIFIER.md` (for `V…` batches) once.
   For `R…` (re-check) batches it is `batches/RECHECKER.md`. It is the system prompt of that stage
   and ends with the JSON schema of the answer.
   `C…` batches verify the findings a re-check added: follow `batches/VERIFIER.md`.
2. Open `batches/<stage>/<ID>/TASK.md`. For each prompt file, in order:
   * skip it if `results/<stage>/<same name>.json` already exists;
   * read the whole prompt file and do the work it describes, using only the material supplied
     (no web search: a missing statute goes into `limitations`, as in the API pipeline);
   * write the answer as one JSON object to `results/<stage>/<same name>.json`, with an extra
     top-level key `"_meta": {"mode": "session", "batch": "<ID>"}`;
   * write each file before starting the next, so the work survives context compaction.
3. Run `python3 -m sklegal.batches check <ID>` (standard library only). Fix every reported error.
4. Commit only the result files of this batch (`git add results/<stage>/`) with the message
   `<stage> batch <ID>`, and push to the branch the session was given. Do not edit prompts, code or
   other batches' results.

Precision matters far more than recall: most regulations have no gap, and an empty `findings` list
is the expected answer for them. A verifier session should not be the session that wrote the
analysis it checks.

## For the maintainer

* `sklegal batches make analysis` creates analysis batches for regulations in force that have no
  result yet (`--include-repealed`, `--include-amendments` to widen; `--max-chars`, `--max-items` to
  resize). Lint-flagged regulations come first, in their own batches; the rest are grouped by area
  and cited act, so a batch keeps returning to the same statutes.
* After results are merged: `sklegal batches import` copies valid results into `data/`, then
  `sklegal batches make verify` creates verifier batches for analyses with findings, and
  `sklegal report` writes `reports/candidates.md`.
* `sklegal batches status` shows which batches are done.
"""


def write_guides(bdir: Path) -> None:
    bdir.mkdir(parents=True, exist_ok=True)
    (bdir / "README.md").write_text(README, encoding="utf-8")
    for name, system, schema, task in (
        ("ANALYST.md", llm.ANALYST_SYSTEM, llm.ANALYSIS_SCHEMA,
         "Analyse this regulation as instructed and return the JSON result."),
        ("VERIFIER.md", llm.VERIFIER_SYSTEM, llm.VERIFY_SCHEMA,
         "Return one verdict per finding, using its index (`finding_index` 0, 1, …)."),
        ("RECHECKER.md", llm.RECHECKER_SYSTEM, llm.RECHECK_SCHEMA,
         "Return one verdict per earlier finding, using its index, then any new findings."),
    ):
        (bdir / name).write_text(
            f"<!-- generated from sklegal/llm.py by `sklegal batches make`; do not edit -->\n\n{system}\n"
            f"# Task for each prompt file\n\n{task}\n\n"
            "# Output: one JSON object per prompt file, matching this schema\n\n"
            "Every key is required; no other keys except a top-level `_meta`. Never write `null`: use an\n"
            "empty string for a text field that does not apply (e.g. no uncited basis), and in a verdict\n"
            "repeat the finding's own `gap_type` as `revised_gap_type` when it does not change.\n\n"
            f"```json\n{json.dumps(schema, ensure_ascii=False, indent=1)}\n```\n", encoding="utf-8")


# --------------------------------------------------------------------------------------
# Checking, status and import
# --------------------------------------------------------------------------------------

def _manifest(root: Path) -> dict:
    return json.loads((root / "batches" / "manifest.json").read_text(encoding="utf-8"))


def _n_findings(root: Path, data: Path, s: str, stage: str = "verify") -> int | None:
    src, key = ("recheck", "new_findings") if stage == "confirm" else ("analysis", "findings")
    for d in (root / "results" / src, data / src):
        p = d / f"{s}.json"
        if p.exists():
            return len(json.loads(p.read_text(encoding="utf-8")).get(key, []))
    return None


def check(bid: str, root: Path = Path("."), data: Path = Path("data")) -> dict:
    b = _manifest(root)[bid]
    stage = b["stage"]
    out = {"done": [], "missing": [], "errors": {}}
    for s in b["items"]:
        p = root / "results" / stage / f"{s}.json"
        if not p.exists():
            out["missing"].append(s)
            continue
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            out["errors"][s] = [f"not valid JSON: {e}"]
            continue
        errs = check_result(stage, obj, _n_findings(root, data, s, stage) if stage != "analysis" else None)
        if errs:
            out["errors"][s] = errs
        else:
            out["done"].append(s)
    return out


def status(root: Path = Path("."), data: Path = Path("data")) -> list[tuple[str, str, int, int]]:
    rows = []
    for bid, b in _manifest(root).items():
        c = check(bid, root, data)
        rows.append((bid, b["stage"], len(c["done"]), len(b["items"])))
    return rows


def import_results(root: Path = Path("."), data: Path = Path("data")) -> dict[str, int]:
    """Copy valid session results into data/<stage>/ (never over an existing API result unless it
    came from a session too)."""
    counts = dict.fromkeys([*STAGES, "invalid"], 0)
    for stage in STAGES:
        src = root / "results" / stage
        if not src.exists():
            continue
        dst = data / stage
        dst.mkdir(parents=True, exist_ok=True)
        for p in sorted(src.glob("*.json")):
            obj = json.loads(p.read_text(encoding="utf-8"))
            n = _n_findings(root, data, p.stem, stage) if stage != "analysis" else None
            if check_result(stage, obj, n):
                counts["invalid"] += 1
                continue
            target = dst / p.name
            if target.exists():
                old = json.loads(target.read_text(encoding="utf-8"))
                if old == obj or old.get("_meta", {}).get("mode") != "session":
                    continue
            shutil.copyfile(p, target)
            counts[stage] += 1
    return counts


def main(argv=None) -> None:
    """`python3 -m sklegal.batches check A001` / `status`: needs only the standard library, so a
    session can run it without installing the crawler's dependencies (lxml, requests, anthropic)."""
    import sys
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] == ["check"] and len(args) == 2:
        c = check(args[1])
        for s, errs in c["errors"].items():
            for e in errs:
                print(f"{s}: {e}")
        print(f"{args[1]}: {len(c['done'])} valid, {len(c['missing'])} missing, {len(c['errors'])} with errors"
              + (f" (missing: {', '.join(c['missing'])})" if c["missing"] else ""))
        sys.exit(1 if c["errors"] or c["missing"] else 0)
    if args[:1] == ["status"]:
        rows = status()
        for bid, stage, done, n in rows:
            print(f"{bid} {stage:8} {done:3}/{n:<3} {'done' if done == n else ''}")
        print(f"{sum(r[2] == r[3] for r in rows)}/{len(rows)} batches complete")
        return
    sys.exit("usage: python3 -m sklegal.batches check <BATCH> | status")


if __name__ == "__main__":
    main()
