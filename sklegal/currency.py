"""Are the provisions challenged by findings still worded the same in the current text?

The analysis reads each regulation as originally published (`vyhlasene_znenie`), so a finding can
concern wording that a later amendment changed or removed. `python3 -m sklegal.currency` compares
every finding with the latest consolidated version and writes `reports/current_text_check.md`.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from lxml import html

from . import parse as P
from .slovlex import SlovLex

UNCHANGED, CHANGED, GONE, UNKNOWN = "unchanged", "changed", "gone", "not located"
_PARSER = html.HTMLParser(encoding="utf-8")
_LIST = r"(\d+[a-z]{0,2}(?:\s*(?:,|a|and|až|to|–|-)\s*\d+[a-z]{0,2})*)"
_LETTERS = r"([a-z]{1,2}\)(?:\s*(?:,|a|and)\s*[a-z]{1,2}\))*)"


def _numbers(spec: str) -> list[str]:
    """'1 až 3' -> ['1', '2', '3']; '7 a 8' -> ['7', '8']."""
    out: list[str] = []
    ranged = False
    for tok in re.findall(r"\d+[a-z]{0,2}|až|to|–|-", spec):
        if tok in ("až", "to", "–", "-"):
            ranged = True
            continue
        if ranged and out and tok.isdigit() and out[-1].isdigit():
            out += [str(n) for n in range(int(out[-1]) + 1, int(tok) + 1)]
        else:
            out.append(tok)
        ranged = False
    return out


def anchors(provision: str) -> list[str]:
    """Element ids named by a finding's free-text provision. Annexes are reported as 'prilohy'."""
    out: list[str] = []
    text = re.sub(r"\([^)]*(?:with|also|in conjunction)[^)]*\)", " ", provision)
    for part in re.split(r"(?=§)", text.replace("§§", "§")):
        m = re.match(rf"§\s*{_LIST}", part)
        if not m:
            continue
        pars = _numbers(m.group(1))
        rest = part[m.end():]
        odsek = re.search(rf"ods\.\s*{_LIST}", rest)
        if not odsek:
            letters = re.match(rf"\s*písm\.\s*{_LETTERS}", rest)
            for p in pars:
                if letters:
                    out += [f"paragraf-{p}.pismeno-{c}" for c in re.findall(r"[a-z]{1,2}(?=\))", letters.group(1))]
                else:
                    out.append(f"paragraf-{p}")
            continue
        letters = re.match(rf"\s*písm\.\s*{_LETTERS}", rest[odsek.end():])
        for o in _numbers(odsek.group(1)):
            base = f"paragraf-{pars[0]}.odsek-{o}"
            if letters:
                out += [f"{base}.pismeno-{c}" for c in re.findall(r"[a-z]{1,2}(?=\))", letters.group(1))]
            else:
                out.append(base)
    if re.search(r"pr[ií]loh|annex", provision, re.I):
        out.append("prilohy")
    if not out and re.search(r"whole|celá|celý", provision, re.I):
        out.append("predpis")
    return list(dict.fromkeys(out))


def _norm(el) -> str:
    return " ".join(el.text_content().split()).lower()


def _find(doc, anchor: str):
    hit = doc.xpath("//*[@id=$i]", i=anchor)
    if not hit and ".pismeno-" in anchor and ".odsek-" not in anchor:
        hit = doc.xpath("//*[@id=$i]", i=anchor.replace(".pismeno-", ".odsek-1.pismeno-"))
    return hit[0] if hit else None


def compare(original_html: str, current_html: str, provision: str) -> tuple[str, list[str]]:
    """Status of a finding's provision in the current text, with the anchors that differ."""
    old = html.fromstring(original_html.encode("utf-8"), parser=_PARSER)
    new = html.fromstring(current_html.encode("utf-8"), parser=_PARSER)
    whole = " ".join(_norm(e) for i in ("predpis", "prilohy") for e in new.xpath("//*[@id=$i]", i=i))
    located, differing, missing = 0, [], 0
    for a in anchors(provision):
        el = _find(old, a)
        if el is None:
            continue
        located += 1
        # without its own number, so that a renumbered but identical unit still counts as present
        text = re.sub(r"^(\(\d+[a-z]?\)|[a-z]{1,2}\)|§\s*\d+[a-z]?)\s*", "", _norm(el))
        if text not in whole:
            differing.append(a)
            missing += _find(new, a) is None
    if not located:
        return UNKNOWN, []
    if not differing:
        return UNCHANGED, []
    return (GONE if missing == located else CHANGED), differing


def versions(sl, year: int, num: int, today: str | None = None) -> tuple[str, str | None, str | None]:
    """(latest consolidated version or 'as published', original html, current html)."""
    from datetime import date
    today = today or date.today().strftime("%Y%m%d")
    history = sl.history(year, num) or ""
    dated = sorted(set(re.findall(rf"/SK/ZZ/{year}/{num}/(\d{{8}})", history)))
    past = [v for v in dated if v <= today]
    original = sl.version(year, num)
    current = sl.version(year, num, past[-1]) if past else original
    return (past[-1] if past else "as published"), original, current


def wording_note(sl, year: int, num: int, findings: list[dict]) -> str:
    """Text for a verification prompt: current wording of challenged units that differ from the original."""
    version, original, current = versions(sl, year, num)
    if not original or not current:
        return ""
    doc = html.fromstring(current.encode("utf-8"), parser=_PARSER)
    lines = []
    for i, f in enumerate(findings):
        status, differing = compare(original, current, f.get("provision", ""))
        for a in differing:
            el = _find(doc, a)
            now = " ".join(el.text_content().split())[:3000] if el is not None else "(no longer in the regulation)"
            lines.append(f"Finding {i}, {a}: {now}")
    if not lines:
        return ""
    return (f"\n\n<current_wording>\nThe regulation text above is as originally published. In the version of "
            f"{version} these challenged units differ. Judge the current wording.\n\n" + "\n\n".join(lines)
            + "\n</current_wording>")


FULL_CHARS = 150_000


def _squash(text: str) -> str:
    return " ".join(text.split())


class _Acts:
    """Current text of the cited statutes, parsed once per run."""

    def __init__(self, sl, today: str | None):
        self.sl, self.today, self.seen = sl, today, {}

    def get(self, target: str):
        if target not in self.seen:
            num, year = (int(x) for x in target.split("/"))
            version, _, current = versions(self.sl, year, num, self.today)
            self.seen[target] = (version, current, P._doc(current) if current else None)
        return self.seen[target]


def _unit_check(acts: _Acts, target: str, anchor: str, is_range: bool, shown: set) -> dict | None:
    """The cited unit and its section in the current version of the statute."""
    version, _, doc = acts.get(target)
    if doc is None:
        return None
    el = P.find_element(doc, anchor)
    if el is None and ".pismeno-" in anchor and ".odsek-" not in anchor:
        el = P.find_element(doc, anchor.replace(".pismeno-", ".odsek-1.pismeno-"))
    if el is None:
        return {"version": version, "found": False}
    unit = el.getparent() if is_range and el.getparent() is not None else el
    par = P.container_paragraf(el)
    check = {"version": version, "found": True, "unit_text": P.element_text(unit, FULL_CHARS),
             "lead_texts": P.lead_texts(unit), "paragraf_text": ""}
    if par is not unit:
        key = (target, par.get("id"))
        check["paragraf_text"] = (f"[the same section as shown above for act {target}]" if key in shown
                                  else P.element_text(par, FULL_CHARS))
        shown.add(key)
    return check


def current_record(r: dict, sl, today: str | None = None) -> dict | None:
    """The record rebuilt on the current consolidated text of an amended regulation, with the powers
    cited by the amending regulations. None when the text has not changed since publication."""
    year, num = r["year"], r["num"]
    version, original, current = versions(sl, year, num, today)
    if not original or not current or version == "as published":
        return None
    old, new = P.parse_regulation(original, r["id"]), P.parse_regulation(current, r["id"])
    if _squash(old.body) == _squash(new.body):
        return None

    acts, shown = _Acts(sl, today), set()
    out = json.loads(json.dumps(r))
    out["regulation"]["body"] = new.body
    out["regulation"]["title"] = new.title or out["regulation"]["title"]

    known = set()
    for c in out["citations"]:
        if not c.get("anchor"):
            continue
        known.add((c["target"], c["anchor"]))
        check = _unit_check(acts, c["target"], c["anchor"], c.get("is_range", False), shown)
        if check:
            c["checks"] = [k for k in c.get("checks", []) if k["version"] != check["version"]] + [check]
            c["current_found"] = check["found"]

    amending = list(dict.fromkeys(old.relations.get("Predpis je menený", [])
                                  + new.relations.get("Predpis je menený", [])))
    amendments = []
    for aid in amending:
        a_num, a_year = (int(x) for x in aid.split("/"))
        text = sl.version(a_year, a_num)
        try:
            amend = P.parse_regulation(text, aid) if text else None
        except ValueError:
            amend = None
        if amend is None:
            amendments.append({"id": aid, "kind": "", "preamble": "(text not available)"})
            continue
        amendments.append({"id": aid, "kind": amend.kind_label, "preamble": amend.preamble})
        for cite in amend.citations:
            if not cite.anchor or (cite.target, cite.anchor) in known:
                continue
            check = _unit_check(acts, cite.target, cite.anchor, cite.is_range, shown)
            if not check:
                continue
            known.add((cite.target, cite.anchor))
            out["citations"].append({"target": cite.target, "anchor": cite.anchor,
                                     "text": f"{cite.text} [cited by the amending instrument {aid}]",
                                     "label": P.anchor_label(cite.anchor), "is_range": cite.is_range,
                                     "checks": [check], "current_found": check["found"]})

    # delegations of the current statute versions that were not in the versions checked at issue
    for target in dict.fromkeys(c["target"] for c in out["citations"]):
        act_version, act_html, _ = acts.get(target)
        if not act_html:
            continue
        act = out["acts"].setdefault(target, {"versions_checked": [], "delegations": [],
                                              "current_version": act_version})
        if all(v["version"] != act_version for v in act["versions_checked"]):
            act["versions_checked"].append({"version": act_version})
        have = {_squash(d["text"]) for d in act["delegations"]}
        for d in P.find_delegations(act_html):
            if _squash(d.text) not in have:
                act["delegations"].append({"anchor": d.anchor, "heading": d.heading, "text": d.text})

    out["text_version"] = {"version": version, "amendments": amendments}
    return out


def current_text_stems(root: Path = Path(".")) -> set[str]:
    """Regulations whose analysis prompt already carries the current text."""
    return {p.stem for stage in ("analysis", "recheck") for p in (root / "batches" / stage).glob("*/*.txt")
            if "\n<text_version>" in p.read_text(encoding="utf-8")}


def check(data: Path = Path("data"), root: Path = Path("."), today: str | None = None) -> list[dict]:
    sl = SlovLex(data / "cache")
    on_current = current_text_stems(root)
    rows = []
    for path in sorted((root / "results" / "analysis").glob("*.json")):
        res = json.loads(path.read_text(encoding="utf-8"))
        if not res.get("findings") and not (root / "results" / "recheck" / path.name).exists():
            continue
        year, num = (int(x) for x in path.stem.split("-"))
        version, original, current = versions(sl, year, num, today)
        if path.stem in on_current:
            original = current
        def load(stage):
            p = root / "results" / stage / path.name
            return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}

        # same overlay as the report: re-check verdicts replace, its new findings follow the old ones
        recheck = load("recheck")
        verdicts = {v["finding_index"]: v["verdict"]
                    for d in (load("verify"), recheck) for v in d.get("verdicts", [])}
        verdicts |= {len(res["findings"]) + v["finding_index"]: v["verdict"]
                     for v in load("confirm").get("verdicts", [])}
        for i, f in enumerate(res["findings"] + recheck.get("new_findings", [])):
            status, differing = (compare(original, current, f.get("provision", ""))
                                 if original and current else (UNKNOWN, []))
            rows.append({"id": f"{num}/{year}", "index": i, "provision": f.get("provision", ""),
                         "verdict": verdicts.get(i, "unverified"), "status": status,
                         "differing": differing, "version": version})
    return rows


def report(rows: list[dict]) -> str:
    verdicts = ["CONFIRMED", "WEAKENED", "REBUTTED", "unverified"]
    statuses = [UNCHANGED, CHANGED, GONE, UNKNOWN]
    out = ["# Do the findings still match the current text?", "",
           "The analysis read each regulation as originally published. This compares each challenged "
           "provision with the latest consolidated version. **changed**: the original wording of at "
           "least one named unit is no longer there. **gone**: none of the named units exists any more.",
           "", "| Verdict | " + " | ".join(statuses) + " |", "|---" * (len(statuses) + 1) + "|"]
    for v in verdicts:
        out.append(f"| {v} | " + " | ".join(
            str(sum(r["verdict"] == v and r["status"] == s for r in rows)) for s in statuses) + " |")
    for status in (GONE, CHANGED, UNKNOWN):
        hits = [r for r in rows if r["status"] == status]
        out += ["", f"## {status} ({len(hits)})", "", "| Regulation | Provision | Verdict | Compared with |",
                "|---|---|---|---|"]
        out += [f"| {r['id']} | {r['provision'].replace('|', '/')} | {r['verdict']} | {r['version']} |"
                for r in hits]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    rows = check()
    Path("reports/current_text_check.md").write_text(report(rows), encoding="utf-8")
    Path("reports/current_text_check.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(report(rows).split("## ")[0])
