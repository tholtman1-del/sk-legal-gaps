"""Command-line entry point: sklegal {crawl,status,lint,analyze,verify,batches,report}."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import lint as L
from .areas import AREAS, parse_area_filter
from .corpus import CorpusBuilder, load_records


def _years(spec: str) -> list[int]:
    out = []
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-")
            out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return sorted(set(out), reverse=True)


def _path(data: Path, rid: str, sub: str) -> Path:
    n, y = rid.split("/")
    d = data / sub
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{y}-{int(n):04d}.json"


def cmd_crawl(a):
    from .slovlex import SlovLex
    sl = SlovLex(cache_dir=a.data / "cache", delay=a.delay)
    cb = CorpusBuilder(sl, out_dir=a.data / "records")
    entries = cb.index(_years(a.years))
    if a.kinds:
        entries = [e for e in entries if e.kind in a.kinds.split(",")]
    print(f"{len(entries)} regulations to build", file=sys.stderr)
    for i, e in enumerate(entries, 1):
        try:
            cb.build(e, force=a.force)
        except Exception as ex:  # keep crawling; report at the end of the line
            print(f"  ! {e.id}: {ex!r}", file=sys.stderr)
        if i % 25 == 0:
            print(f"  {i}/{len(entries)} (network requests so far: {sl.network_requests})", file=sys.stderr)


def cmd_status(a):
    """Recompute in-force status of stored records; rebuild those that newly count as in force."""
    from .slovlex import SlovLex
    sl = SlovLex(cache_dir=a.data / "cache", delay=a.delay)
    cb = CorpusBuilder(sl, out_dir=a.data / "records")
    want = set(_years(a.years)) if a.years else None
    recs = [r for r in load_records(a.data / "records") if not want or r["year"] in want]
    changed, rebuild = 0, []
    for i, r in enumerate(recs, 1):
        before = r["in_force"]
        try:
            cb.refresh_status(r)
        except Exception as ex:
            print(f"  ! {r['id']}: {ex!r}", file=sys.stderr)
            continue
        changed += before != r["in_force"]
        # Records that newly count as in force lack the check against today's version of the act.
        if r["in_force"] and any(c.get("anchor") and "current_found" not in c for c in r["citations"]):
            rebuild.append(r)
        else:
            _path(a.data, r["id"], "records").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        if i % 50 == 0:
            print(f"  {i}/{len(recs)} (network requests so far: {sl.network_requests})", file=sys.stderr)
    if rebuild:
        entries = {e.id: e for e in cb.index(sorted({r["year"] for r in rebuild}))}
        for r in rebuild:
            if r["id"] in entries:
                cb.build(entries[r["id"]], force=True)
    spent = sum(r.get("spent_amendment", False) for r in recs)
    print(f"{len(recs)} records: in-force status changed for {changed}, {spent} spent amendments, "
          f"{len(rebuild)} rebuilt")


def cmd_lint(a):
    res = L.lint_all(load_records(a.data / "records"), L.load_triage(Path("reports/triage.json")))
    (a.data / "lint.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    want = parse_area_filter(a.area)
    shown = [r for r in res if not want or want & set(r["areas"])]
    flagged = [r for r in shown if r["score"] > 0]
    print(f"{len(shown)} records{' in ' + ', '.join(sorted(want)) if want else ''}, {len(flagged)} with flags")
    print("\nby area (primary; a regulation may carry several tags):")
    per: dict[str, list[int]] = {}
    for r in shown:
        per.setdefault(r["area"], [0, 0])
        per[r["area"]][0] += 1
        per[r["area"]][1] += r["score"] > 0
    for ar, (n, f) in sorted(per.items(), key=lambda x: -x[1][0]):
        print(f"  {ar:22} {n:5} regulations, {f:4} flagged   {AREAS[ar]}")
    print()
    codes: dict[str, int] = {}
    for r in shown:
        for f in r["flags"]:
            codes[f["code"]] = codes.get(f["code"], 0) + 1
    for c, n in sorted(codes.items(), key=lambda x: -x[1]):
        print(f"  {c}: {n}")
    for r in flagged[: a.show]:
        print(f"\n[{r['score']}] {r['id']} [{','.join(r['areas'])}] {r['title'][:100]}")
        for f in r["flags"]:
            print(f"    {f['severity']:6} {f['code']}: {f['detail'][:220]}")


def _select(a) -> list[dict]:
    recs = {r["id"]: r for r in load_records(a.data / "records")}
    lint = json.loads((a.data / "lint.json").read_text(encoding="utf-8"))
    order = [x for x in lint if x["score"] >= a.min_score]
    if a.ids:
        want = set(a.ids.split(","))
        order = [x for x in lint if x["id"] in want]
    if a.kinds:
        order = [x for x in order if x["kind"] in a.kinds.split(",")]
    want = parse_area_filter(a.area)
    if want:
        order = [x for x in order if want & set(x.get("areas", []))]
    if a.in_force_only:
        order = [x for x in order if x["in_force"]]
    if not a.redo:
        order = [x for x in order if not _path(a.data, x["id"], "analysis").exists()]
    if a.limit:
        order = order[: a.limit]
    return [(recs[x["id"]], x["flags"]) for x in order if x["id"] in recs]


def cmd_analyze(a):
    from . import llm
    todo = _select(a)
    print(f"{len(todo)} regulations selected", file=sys.stderr)
    params = [(r["id"], llm.analysis_params(r, flags, a.model, a.effort)) for r, flags in todo]
    if a.dry_run:
        d = a.data / "prompts"
        d.mkdir(parents=True, exist_ok=True)
        total = 0
        for (rid, p), (r, flags) in zip(params, todo):
            text = llm.render_record(r, flags)
            total += len(text)
            _path(a.data, rid, "prompts").with_suffix(".txt").write_text(text, encoding="utf-8")
        print(f"wrote {len(params)} prompts to {d}; ~{total // 3:,} input tokens in total (rough, chars/3)")
        return
    import anthropic
    client = anthropic.Anthropic()
    if a.batch == "submit":
        bid = llm.submit_batch(client, params, a.data / "analysis_batch.json")
        print(f"submitted batch {bid}; run `sklegal analyze --batch collect` later")
        return
    if a.batch == "collect":
        for rid, res in llm.collect_batch(client, a.data / "analysis_batch.json").items():
            _path(a.data, rid, "analysis").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        return
    for rid, p in params:
        res = llm.run_live(client, p, fallbacks=not a.no_fallbacks)
        _path(a.data, rid, "analysis").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        n = len(res.get("findings", [])) if "_error" not in res else res["_error"]
        print(f"{rid}: {n} finding(s)", file=sys.stderr)


def cmd_verify(a):
    from . import llm
    import anthropic
    recs = {r["id"]: r for r in load_records(a.data / "records")}
    from .batches import add_back_references, add_full_sections
    from .slovlex import SlovLex
    sl = SlovLex(a.data / "cache")
    todo = []
    for p in sorted((a.data / "analysis").glob("*.json")):
        res = json.loads(p.read_text(encoding="utf-8"))
        y, n = p.stem.split("-")
        rid = f"{int(n)}/{y}"
        if "_error" in res or not res.get("findings"):
            continue
        if not a.redo and _path(a.data, rid, "verify").exists():
            continue
        todo.append((rid, llm.verify_params(add_back_references(add_full_sections(recs[rid], sl), sl), res, a.model, a.effort)))
    print(f"{len(todo)} regulations with findings to verify", file=sys.stderr)
    client = anthropic.Anthropic()
    if a.batch == "submit":
        print("submitted batch", llm.submit_batch(client, todo, a.data / "verify_batch.json"))
        return
    if a.batch == "collect":
        for rid, res in llm.collect_batch(client, a.data / "verify_batch.json").items():
            _path(a.data, rid, "verify").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        return
    for rid, p in todo:
        res = llm.run_live(client, p, fallbacks=not a.no_fallbacks)
        _path(a.data, rid, "verify").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{rid}: " + ", ".join(v["verdict"] for v in res.get("verdicts", [])) if "_error" not in res
              else f"{rid}: {res['_error']}", file=sys.stderr)


def cmd_batches(a):
    from . import batches as B
    if a.action == "make":
        made = B.make(a.stage or "analysis", a.data, max_chars=a.max_chars, max_items=a.max_items,
                      include_repealed=a.include_repealed, include_amendments=a.include_amendments)
        for m in made:
            print(f"{m['batch']}: {len(m['items'])} regulations, ~{m['approx_tokens']:,} tokens, {m['group']}"
                  + (f", {', '.join(m['areas'])}" if m.get("areas") else ""))
        print(f"{len(made)} new batch(es) under batches/; see batches/README.md")
    elif a.action == "check":
        c = B.check(a.stage, data=a.data)
        for s, errs in c["errors"].items():
            for e in errs:
                print(f"{s}: {e}")
        print(f"{a.stage}: {len(c['done'])} valid, {len(c['missing'])} missing, {len(c['errors'])} with errors"
              + (f" (missing: {', '.join(c['missing'])})" if c["missing"] else ""))
        if c["errors"] or c["missing"]:
            sys.exit(1)
    elif a.action == "status":
        rows = B.status(data=a.data)
        for bid, stage, done, n in rows:
            print(f"{bid} {stage:8} {done:3}/{n:<3} {'done' if done == n else ''}")
        print(f"{sum(r[2] == r[3] for r in rows)}/{len(rows)} batches complete")
    elif a.action == "import":
        print(B.import_results(data=a.data))


def cmd_report(a):
    from .report import write_report
    a.out.parent.mkdir(parents=True, exist_ok=True)
    s = write_report(a.data, a.out, include_rebutted=a.include_rebutted, areas=parse_area_filter(a.area))
    print(f"wrote {a.out}: {s}")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="sklegal", description=__doc__)
    ap.add_argument("--data", type=Path, default=Path("data"))
    sub = ap.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("crawl", help="download and assemble corpus records from Slov-Lex")
    c.add_argument("--years", default="2024-2026", help="e.g. 1993-2026 or 2020,2024")
    c.add_argument("--kinds", help="comma list: vyhlaska,nariadenie,vynos")
    c.add_argument("--delay", type=float, default=1.0, help="seconds between requests")
    c.add_argument("--force", action="store_true", help="rebuild records from cache")
    c.set_defaults(fn=cmd_crawl)

    c = sub.add_parser("status", help="recompute in-force status of stored records (spent amendments, "
                                      "scheduled repeals) without a full re-crawl")
    c.add_argument("--years", help="only records of these years, e.g. 2017-2026 (default: all)")
    c.add_argument("--delay", type=float, default=1.0, help="seconds between requests")
    c.set_defaults(fn=cmd_status)

    area_help = "comma list of areas: " + ", ".join(AREAS)

    c = sub.add_parser("lint", help="deterministic checks over all records")
    c.add_argument("--show", type=int, default=30)
    c.add_argument("--area", help=area_help)
    c.set_defaults(fn=cmd_lint)

    for name, fn in (("analyze", cmd_analyze), ("verify", cmd_verify)):
        c = sub.add_parser(name)
        c.add_argument("--model", default="claude-opus-5-5")
        c.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
        c.add_argument("--batch", choices=["submit", "collect"])
        c.add_argument("--no-fallbacks", action="store_true", help="disable server-side refusal fallbacks")
        c.add_argument("--redo", action="store_true")
        if name == "analyze":
            c.add_argument("--min-score", type=int, default=0, help="only records with lint score >= N")
            c.add_argument("--ids", help="comma list of ids like 5/2020")
            c.add_argument("--kinds")
            c.add_argument("--area", help=area_help)
            c.add_argument("--in-force-only", action="store_true")
            c.add_argument("--limit", type=int)
            c.add_argument("--dry-run", action="store_true", help="write prompts, call nothing")
        c.set_defaults(fn=fn)

    c = sub.add_parser("batches", help="work packets for running analyze/verify in Claude Code sessions")
    c.add_argument("action", choices=["make", "check", "status", "import"])
    c.add_argument("stage", nargs="?", help="make: analysis|verify|recheck|confirm; check: a batch id such as A001")
    c.add_argument("--max-chars", type=int, default=900_000, help="prompt characters per batch (~3 per token)")
    c.add_argument("--max-items", type=int, default=30)
    c.add_argument("--include-repealed", action="store_true")
    c.add_argument("--include-amendments", action="store_true")
    c.set_defaults(fn=cmd_batches)

    c = sub.add_parser("report", help="write the Markdown report")
    c.add_argument("--out", type=Path, default=Path("reports/candidates.md"))
    c.add_argument("--include-rebutted", action="store_true")
    c.add_argument("--area", help=area_help)
    c.set_defaults(fn=cmd_report)

    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
