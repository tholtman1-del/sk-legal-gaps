"""Export the public dashboard's data files (CSV and XML): python3 dashboard/export.py <outdir>

All findings are included, those rated high harm too (see "What this repository publishes" in DISCLOSURE.md)."""
import ast, csv, datetime, json, glob, os, re, sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
sys.path.insert(0, ".")
from sklegal.areas import AREAS
from sklegal.report import collect
from sklegal.currency import current_text_stems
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

# ---- checks made after verification (reports/review_notes.md)
BIRDS = ("234/2006 593/2006 17/2008 18/2008 19/2008 21/2008 22/2008 23/2008 24/2008 25/2008 26/2008 27/2008 30/2008 "
         "31/2008 437/2008 440/2008 434/2009 436/2009 438/2009 439/2009 189/2010 192/2010 193/2010 194/2010").split()
BIRD_NOTE = ("Dodatočná kontrola: § 68 zákona č. 543/2002 Z. z. od 1. mája 2010 dáva okresnému úradu právomoc určiť "
             "územné a časové obmedzenia, takže zistenie dnes neobstojí. Otvorené ostáva len obdobie pred týmto dátumom.")
NOTES = {
    "418/2010": "Dodatočná kontrola: § 16 ods. 5 prevažne opakuje § 4c ods. 7 zákona č. 364/2004 Z. z., táto časť zistenia je slabá.",
    "423/2021": "Časť textu § 31 zákona č. 338/2000 Z. z. v podkladoch chýbala.",
    "237/2010": "Predpis mohol byť zrušený (304/2026); treba overiť.",
    "776/2004": "Slov-Lex uvádza zákon č. 576/2004 Z. z. ako zrušujúci; predpis mohol zaniknúť.",
    "67/2025": "Časť obrany vychádzala zo znalosti Kódexu schengenských hraníc, ktorý v podkladoch nebol.",
    "106/2025": "Časť obrany vychádzala zo znalosti Kódexu schengenských hraníc, ktorý v podkladoch nebol.",
    "22/2010": "Ustanovenie zákona, z ktorého predpis vychádza (§ 16 ods. 4 zákona č. 162/1995 Z. z.), podľa údajov už neexistuje.",
}
SHEETS = json.load(open("dashboard/harky.json", encoding="utf-8"))
ON_CURRENT = current_text_stems()
STATUS = {"unchanged": "nezmenené", "changed": "zmenené", "gone": "vypustené", "not located": "nenájdené"}

def checks(v):
    c = (v or {}).get("human_checks") or []
    if isinstance(c, str):
        try:
            c = ast.literal_eval(c)
        except (ValueError, SyntaxError):
            c = [c]
    return [str(x) for x in c]

rows, seen = [], Counter()
full = []
for x in collect(Path("data")):
    f, rid = x["finding"], x["id"]
    r = recs[stem(rid)]
    i = seen[rid]; seen[rid] += 1
    cur = r.get("current_version")
    verdict, note = VER[x["verdict"]], NOTES.get(rid, "")
    text = f.get("regulation_quote", "") + f.get("explanation", "") + f["provision"]
    if rid in BIRDS and "tak urč" in text:
        note = BIRD_NOTE
        verdict = "Vyvrátené"
    full.append((x, r, f"{rid}#{i}", verdict, note))
    rows.append({"id": f"{rid}#{i}", "predpis": rid, "nazov": r["index_title"][:200],
                 "oblast": area_sk(rid), "v_platnosti": "áno" if r["in_force"] else "nie",
                 "ustanovenie": sk_prov(f["provision"])[:120] + NOW.get(x["current"], ""),
                 "typ": GAP.get(x["gap"], x["gap"]), "verdikt": verdict, "poznamka": note,
                 "skoda": LVL.get(f["harm_potential"], ""), "istota": LVL.get(f["confidence"], ""),
                 "odkaz": act_url(rid), "odkaz_posledne": act_url(rid, cur) if cur else "",
                 "zaklad": basis(r)})
order = {"Potvrdené": 0, "Oslabené": 1, "Čaká na overenie": 2, "Vyvrátené": 3}
rows.sort(key=lambda x: (order[x["verdikt"]], {"vysoká": 0, "stredná": 1, "nízka": 2}.get(x["skoda"], 3), x["predpis"]))
with open(OUT / "zistenia.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

# ---- sheets: the short list for a reviewer (confirmed, medium or high harm, in force, wording unchanged)
short = [t for t in full if t[3] == "Potvrdené" and t[0]["finding"]["harm_potential"] in ("medium", "high")
         and t[1]["in_force"] and t[0]["current"] == "unchanged"]
short.sort(key=lambda t: (t[0]["finding"]["harm_potential"] == "high", t[1]["year"], int(t[1]["num"])))

def sheet_for(rid, provision):
    mine = [s for s in SHEETS if s["predpis"] == rid]
    if len(mine) > 1:  # two findings on one regulation: match on the section number
        sec = re.search(r"§ *\d+\w*", provision).group(0)
        mine = [s for s in mine if re.search(r"§ *\d+\w*", s["ustanovenie"]).group(0) == sec]
    assert len(mine) == 1, (rid, provision, len(mine))
    return mine[0]

assert len(short) == len(SHEETS), (len(short), len(SHEETS))
sheets, numbers = [], {}
for n, (x, r, key, verdict, note) in enumerate(short, 1):
    s = sheet_for(x["id"], x["finding"]["provision"])
    numbers[key] = (n, s)
    links = [f"Vyhlásené znenie|{act_url(x['id'])}"]
    if r.get("current_version"):
        links.append(f"Posledné znenie|{act_url(x['id'], r['current_version'])}")
    sheets.append({"cislo": n, **{k: s[k] for k in ("predpis", "ustanovenie", "kratko", "problem", "predpis_hovori",
                                                    "zakon", "zakon_hovori", "obrana", "dosledok")},
                   "overit": " ;; ".join(s["overit"]), "nazov": r["index_title"],
                   "typ": GAP.get(x["gap"], x["gap"]),
                   "skoda": "vysoká možná škoda" if x["finding"]["harm_potential"] == "high" else "",
                   "znenie": "Citované z aktuálneho konsolidovaného znenia." if stem(x["id"]) in ON_CURRENT
                             else "Citované z vyhláseného znenia.",
                   "odkazy": " ;; ".join(links), "zaklad": basis(r)})
with open(OUT / "harky.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(sheets[0])); w.writeheader(); w.writerows(sheets)

# ---- XML with everything recorded about each finding
def clean(t):
    return re.sub("[^\x09\x0a\x0d\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]", "", str(t or ""))

def el(parent, tag, text=None, **attrs):
    node = ET.SubElement(parent, tag, {k.replace("xml_lang", "xml:lang"): clean(v) for k, v in attrs.items()})
    if text is not None:
        node.text = clean(text)
    return node

root = ET.Element("zistenia", {"vytvorene": datetime.date.today().isoformat(), "pocet": str(len(full))})
info = el(root, "o_subore")
el(info, "popis", "Kandidáti na medzery v zákonnom základe slovenských vykonávacích predpisov, vytvorení modelom AI. "
                  "Žiadne zistenie zatiaľ neposúdil človek. Nie sú to právne závery. "
                  "Ide o ukážku postupu, ktorý možno odborne overiť a ďalej rozvíjať.")
el(info, "verdikt", "Potvrdené / Oslabené / Vyvrátené: výsledok druhej relácie modelu, ktorá hájila vydavateľa predpisu.")
el(info, "jazyk", "Citáty sú v slovenčine. Rozbor, dôsledok, obrana a body na overenie sú v angličtine (xml:lang=en). "
                  "Prvky slovensky_harok majú zistenia vo výbere na posúdenie.")
el(info, "mozna_skoda", "Nízka / stredná / vysoká je odhad modelu, ktorý nikto neoveril.")
el(info, "posudok", "Do prvku posudok možno zapísať: ano / nie / neviem a komentár.")
order_x = {"Potvrdené": 0, "Oslabené": 1, "Vyvrátené": 3}
for x, r, key, verdict, note in sorted(full, key=lambda t: (t[2] not in numbers, numbers.get(t[2], (0,))[0],
                                                          order_x.get(t[3], 2), t[1]["year"], int(t[1]["num"]))):
    f, v, rid = x["finding"], x["verification"] or {}, x["id"]
    z = el(root, "zistenie", id=key, **({"vyber": str(numbers[key][0])} if key in numbers else {}))
    pr = el(z, "predpis", cislo=rid, v_platnosti="ano" if r["in_force"] else "nie")
    el(pr, "nazov", r["index_title"]); el(pr, "oblast", area_sk(rid))
    el(pr, "analyzovane_znenie", "konsolidované" if stem(rid) in ON_CURRENT else "vyhlásené")
    el(z, "ustanovenie", f["provision"])
    el(z, "typ_medzery", GAP.get(x["gap"], x["gap"]), kod=x["gap"])
    el(z, "verdikt", verdict)
    el(z, "mozna_skoda", LVL.get(f["harm_potential"], ""))
    el(z, "istota_analyzy", LVL.get(f["confidence"], ""))
    el(z, "dnesne_znenie", STATUS.get(x["current"], "neporovnané"))
    if note:
        el(z, "poznamka", note)
    el(z, "text_predpisu", f.get("regulation_quote"))
    sp = el(z, "splnomocnenie")
    el(sp, "ustanovenie", f.get("closest_delegation")); el(sp, "citat", f.get("delegation_quote"))
    el(z, "rozbor", f.get("explanation"), xml_lang="en")
    el(z, "dosledok", v.get("revised_practical_consequence") or f.get("practical_consequence"), xml_lang="en")
    el(z, "najlepsia_obrana", v.get("strongest_defence"), xml_lang="en")
    todo = el(z, "overit", xml_lang="en")
    for c in checks(v):
        el(todo, "bod", c)
    if f.get("uncited_basis_that_would_cover_it"):
        el(z, "necitovany_zaklad", f["uncited_basis_that_would_cover_it"], xml_lang="en")
    if key in numbers:
        s = numbers[key][1]
        h = el(z, "slovensky_harok", xml_lang="sk")
        for k in ("kratko", "problem", "obrana", "dosledok"):
            el(h, k, s[k])
        sk_todo = el(h, "overit")
        for c in s["overit"]:
            el(sk_todo, "bod", c)
    links = el(z, "odkazy")
    el(links, "odkaz", url=act_url(rid), popis="vyhlásené znenie")
    if r.get("current_version"):
        el(links, "odkaz", url=act_url(rid, r["current_version"]), popis="posledné znenie")
    for item in filter(None, basis(r).split(" ;; ")):
        label, url = item.rsplit("|", 1)
        el(links, "odkaz", url=url, popis=label)
    ans = el(z, "posudok"); el(ans, "vysledok"); el(ans, "komentar")
ET.indent(root)
ET.ElementTree(root).write(OUT / "zistenia.xml", encoding="utf-8", xml_declaration=True)
ET.parse(OUT / "zistenia.xml")  # fail here rather than publish a broken file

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
print(len(sheets), "sheets;", len(rows), "findings shown;", prog, corp)
