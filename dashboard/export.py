"""Export the public dashboard's data files (CSV): python3 dashboard/export.py <outdir>

Findings with high harm potential are left out (DISCLOSURE.md)."""
import csv, json, glob, os, re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, ".")
from sklegal.areas import AREAS
from sklegal.report import collect
OUT = Path(sys.argv[1])
recs = {Path(p).stem: json.load(open(p)) for p in glob.glob("data/records/*.json")}
lint = {x["id"]: x for x in json.load(open("data/lint.json"))}
man = json.load(open("batches/manifest.json"))
triage = json.load(open("reports/triage.json"))
def area_sk(rid):
    a = lint.get(rid, {}).get("area", "other")
    return AREAS.get(a, a).split(" (")[0]

GAP = {"NO_STATUTORY_BASIS": "Bez zákonného základu", "EXCEEDS_DELEGATED_SCOPE": "Prekračuje splnomocnenie",
       "WRONG_ISSUER": "Nesprávny vydavateľ", "CONTRA_LEGEM": "V rozpore so zákonom",
       "OBLIGATION_OR_RIGHTS_LIMIT_WITHOUT_LAW": "Povinnosť alebo obmedzenie práv bez zákona",
       "CITED_BASIS_NONEXISTENT": "Citovaný základ neexistuje", "MISCITED_BASIS": "Nesprávne citovaný základ",
       "BASIS_LATER_REPEALED": "Základ neskôr zrušený", "OTHER": "Iné"}
VER = {"CONFIRMED": "Potvrdené", "WEAKENED": "Oslabené", "REBUTTED": "Vyvrátené", None: "Čaká na overenie"}
LVL = {"low": "nízka", "medium": "stredná", "high": "vysoká"}

def sk_prov(t):
    for a, b in [(r"(?i)whole (decree|regulation)", "celý predpis"), (r"\bsecond sentence", "druhá veta"),
                 (r"\bfirst sentence", "prvá veta"), (r"\blast sentence", "posledná veta"), (r"\bin particular\b", "najmä"),
                 (r"\bannex(es)?\b", "prílohy"), (r"\band\b", "a"), (r"\bwith\b", "s"), (r"\bas amended\b", "v znení zmien"),
                 (r"§§ (\d+) to (\d+)", r"§§ \1 až \2")]:
        t = re.sub(a, b, t)
    t = re.sub(r"(\d) to (\d)", r"\1 až \2", t)
    t = re.sub(r"\s*\([^)]*\b(of|organisation|process)\b.*$", "", t)
    return t.replace("s prílohy", "s prílohami")

# ---- findings
SL = "https://static.slov-lex.sk/static/SK/ZZ"
NOW = {"changed": " (dnes už v zmenenom znení)", "gone": " (dnes už vypustené)"}

def stem(rid):
    n, y = rid.split("/")
    return f"{y}-{int(n):04d}"

def act_url(target, version=None):
    n, y = target.split("/")
    return f"{SL}/{y}/{n}/{version or 'vyhlasene_znenie'}.html"

def basis(r):
    """The provisions the regulation cites as its authority, in the wording in force when it was issued."""
    out = {}
    for c in r.get("citations", []):
        t, a = c["target"], c.get("anchor") or ""
        ver = next((x["version"] for x in c.get("checks", []) if x.get("found")), None)
        if not ver:
            checked = r.get("acts", {}).get(t, {}).get("versions_checked") or []
            ver, a = (checked[0]["version"] if checked else None), ""
        url = act_url(t, ver) + (f"#{a}" if a else "")
        label = f"{c['label']}, č. {t}" if c.get("label") else f"predpis č. {t}"
        out[(t, c.get("label"))] = label + "|" + url
    return " ;; ".join(out.values())

high = 0
rows, seen = [], Counter()
for x in collect(Path("data")):
    f, rid = x["finding"], x["id"]
    if f["harm_potential"] == "high":
        high += 1
        continue
    r = recs[stem(rid)]
    i = seen[rid]; seen[rid] += 1
    cur = r.get("current_version")
    rows.append({"id": f"{rid}#{i}", "predpis": rid, "nazov": r["index_title"][:200],
                 "oblast": area_sk(rid), "v_platnosti": "áno" if r["in_force"] else "nie",
                 "ustanovenie": sk_prov(f["provision"])[:120] + NOW.get(x["current"], ""),
                 "typ": GAP.get(x["gap"], x["gap"]), "verdikt": VER[x["verdict"]],
                 "skoda": LVL.get(f["harm_potential"], ""), "istota": LVL.get(f["confidence"], ""),
                 "odkaz": act_url(rid), "odkaz_posledne": act_url(rid, cur) if cur else "",
                 "zaklad": basis(r)})
order = {"Potvrdené": 0, "Oslabené": 1, "Čaká na overenie": 2, "Vyvrátené": 3}
rows.sort(key=lambda x: (order[x["verdikt"]], {"stredná": 1, "nízka": 2}.get(x["skoda"], 3), x["predpis"]))
with open(OUT / "zistenia.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

# ---- key findings: hand-written summaries, with links and the verdict taken from the findings
key = list(csv.DictReader(open("dashboard/kluc.csv", encoding="utf-8")))
for k in key:
    rids = [p.strip() for p in k["predpis"].split(",")]
    same = [x for x in rows if x["predpis"] in rids and x["typ"] == k["typ"]] or [x for x in rows if x["predpis"] in rids]
    k["verdikt"] = min((x["verdikt"] for x in same), key=order.get)
    links, base = [], []
    for rid in rids:
        r = recs[stem(rid)]
        links.append(f"Vyhlásené znenie {rid}|{act_url(rid)}")
        if r.get("current_version"):
            links.append(f"Posledné znenie {rid}|{act_url(rid, r['current_version'])}")
        base += [b for b in basis(r).split(" ;; ") if b and b not in base]
    k["odkazy"], k["zaklad"] = " ;; ".join(links), " ;; ".join(base)
with open(OUT / "kluc.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(key[0])); w.writeheader(); w.writerows(key)

# ---- progress
inforce_base = {s for s, r in recs.items() if r["in_force"] and not r["is_amendment"]}
analysed = {Path(p).stem for p in glob.glob("results/analysis/*.json")}
with_findings = {stem(x["id"]) for x in collect(Path("data"))}
verified = with_findings - {stem(x["id"]) for x in collect(Path("data")) if not x["verdict"]}
abatches = [k for k, b in man.items() if b["stage"] == "analysis"]
def bdone(k):
    b = man[k]; d = Path("results") / b["stage"]
    return all((d / f"{s}.json").exists() for s in b["items"])
years = sorted({r["year"] for r in recs.values()})
prog = [
    {"krok": "1. Stiahnutie predpisov zo Slov-Lexu", "hotovo": len(years), "spolu": 2026 - 1993 + 1, "jednotka": "rokov (1993–2026)"},
    {"krok": "2. Automatická kontrola citácií", "hotovo": len(lint), "spolu": len(recs), "jednotka": "predpisov"},
    {"krok": "3. Ručné posúdenie označených predpisov", "hotovo": len(triage), "spolu": len(triage), "jednotka": "predpisov"},
    {"krok": "4. Analýza modelom", "hotovo": len(analysed & inforce_base), "spolu": len(inforce_base), "jednotka": "predpisov"},
    {"krok": "5. Kritické overenie zistení", "hotovo": len(verified & with_findings), "spolu": len(with_findings), "jednotka": "predpisov so zisteniami"},
]
with open(OUT / "postup.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(prog[0])); w.writeheader(); w.writerows(prog)

# ---- corpus
corp = [{"ukazovatel": "Predpisy v korpuse", "pocet": len(recs)},
        {"ukazovatel": "Z toho v platnosti", "pocet": sum(r["in_force"] for r in recs.values())},
        {"ukazovatel": "V platnosti, okrem novelizácií", "pocet": len(inforce_base)},
        {"ukazovatel": "Z nich označené automatickou kontrolou", "pocet": sum(1 for x in lint.values() if x["score"] > 0 and recs.get(x["id"].split("/")[1] + "-" + x["id"].split("/")[0].zfill(4), {}).get("in_force") and not recs[x["id"].split("/")[1] + "-" + x["id"].split("/")[0].zfill(4)]["is_amendment"])}]
with open(OUT / "korpus.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["ukazovatel", "pocet"]); w.writeheader(); w.writerows(corp)

# ---- triage
TR = {"orphan": "Osirelý: platí, základ zanikol, bez praktického účinku", "spent": "Vyčerpaný: jednorazové alebo časovo obmedzené opatrenie",
      "carried_over": "Zachovaný prechodným ustanovením nového zákona", "resolved": "Vyriešený: dotknutý text už neplatí",
      "candidate": "Kandidát na skutočnú medzeru", "false_positive": "Falošný poplach"}
c = Counter(v["verdict"] for v in triage.values())
with open(OUT / "posudenie.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["vysledok", "pocet"]); w.writeheader()
    for k, n in c.most_common(): w.writerow({"vysledok": TR[k], "pocet": n})
print(len(rows), "findings shown;", high, "withheld;", prog, corp)
