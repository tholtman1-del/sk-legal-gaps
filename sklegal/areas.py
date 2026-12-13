"""Tag each regulation with legal areas (family, goods/consumers, business/companies, …).

Slov-Lex has no subject classification, so areas are derived from, in this order:
  1. the parent acts the regulation cites (most reliable);
  2. keywords in the regulation's title (for an amending regulation, the title includes the
     title of the regulation it amends);
  3. keywords in the text of the cited provisions. This matters for "approximation" regulations
     under Act 19/2002, whose cited letter names the field, e.g. "g) ochrany spotrebiteľa";
  4. the issuing ministry or body (fallback only, used when 1–3 find nothing).
A regulation can belong to several areas; `primary` is the first one found.

The tables below are deliberately plain so they are easy to extend: add an act number or
a keyword and re-run `sklegal lint`.
"""

from __future__ import annotations

import re

AREAS = {
    "family": "Rodina a deti (family and children)",
    "social_labour": "Práca a sociálne zabezpečenie (labour and social security)",
    "goods_consumer": "Výrobky a ochrana spotrebiteľa (goods, products, consumers)",
    "business": "Obchodné spoločnosti a podnikanie (companies and business)",
    "tax_finance": "Dane a financie (tax and finance)",
    "health": "Zdravotníctvo (health)",
    "agriculture_food": "Pôdohospodárstvo a potraviny (agriculture and food)",
    "energy": "Energetika a sieťové odvetvia (energy and networks)",
    "transport": "Doprava (transport)",
    "environment": "Životné prostredie (environment)",
    "construction_regional": "Stavebníctvo a regionálny rozvoj (construction and regional development)",
    "education": "Školstvo a veda (education and research)",
    "justice": "Justícia a trestné právo (courts and criminal law)",
    "interior": "Vnútro a verejná správa (interior and public administration)",
    "defence": "Obrana (defence)",
    "culture_sport": "Kultúra a šport (culture and sport)",
    "digital": "Informatizácia a elektronické komunikácie (digital government, telecoms)",
    "other": "Ostatné (other)",
}

# Parent act ("num/year") -> areas. Acts cited by many unrelated regulations (the
# Constitution 460/1992, the approximation act 19/2002) are deliberately absent.
ACTS = {
    # family and children
    "36/2005": ["family"],     # zákon o rodine
    "600/2003": ["family"],    # prídavok na dieťa
    "571/2009": ["family"],    # rodičovský príspevok
    "305/2005": ["family"],    # sociálnoprávna ochrana detí a sociálna kuratela
    "201/2008": ["family"],    # náhradné výživné
    "383/2013": ["family"],    # príspevok pri narodení dieťaťa
    # labour and social security
    "311/2001": ["social_labour"],  # Zákonník práce
    "461/2003": ["social_labour"],  # sociálne poistenie
    "5/2004": ["social_labour"],    # služby zamestnanosti
    "448/2008": ["social_labour"],  # sociálne služby
    "417/2013": ["social_labour"],  # pomoc v hmotnej núdzi
    "447/2008": ["social_labour"],  # kompenzácia ťažkého zdravotného postihnutia
    "663/2007": ["social_labour"],  # minimálna mzda
    "124/2006": ["social_labour"],  # bezpečnosť a ochrana zdravia pri práci
    "43/2004": ["social_labour"],   # starobné dôchodkové sporenie
    # goods, products and consumers
    "108/2024": ["goods_consumer"],  # ochrana spotrebiteľa
    "250/2007": ["goods_consumer"],  # ochrana spotrebiteľa (previous act)
    "56/2018": ["goods_consumer"],   # posudzovanie zhody výrobku
    "264/1999": ["goods_consumer"],  # technické požiadavky na výrobky (previous act)
    "128/2002": ["goods_consumer"],  # štátna kontrola vnútorného trhu
    "18/1996": ["goods_consumer"],   # ceny
    "152/1995": ["goods_consumer", "agriculture_food"],  # potraviny
    # companies and business
    "513/1991": ["business"],  # Obchodný zákonník
    "40/1964": ["business"],   # Občiansky zákonník (contracts, property)
    "455/1991": ["business"],  # živnostenský zákon
    "530/2003": ["business"],  # obchodný register
    "7/2005": ["business"],    # konkurz a reštrukturalizácia
    "431/2002": ["business"],  # účtovníctvo
    "343/2015": ["business"],  # verejné obstarávanie
    # tax and finance
    "595/2003": ["tax_finance"],  # daň z príjmov
    "222/2004": ["tax_finance"],  # daň z pridanej hodnoty
    "563/2009": ["tax_finance"],  # daňový poriadok
    "530/2011": ["tax_finance"],  # spotrebné dane
    "523/2004": ["tax_finance"],  # rozpočtové pravidlá verejnej správy
    "483/2001": ["tax_finance"],  # banky
    "566/2001": ["tax_finance"],  # cenné papiere
    "39/2015": ["tax_finance"],   # poisťovníctvo
    # health
    "576/2004": ["health"], "578/2004": ["health"], "580/2004": ["health"], "581/2004": ["health"],
    "362/2011": ["health"],  # lieky a zdravotnícke pomôcky
    "355/2007": ["health"],  # ochrana verejného zdravia
    "538/2005": ["health"],  # prírodné liečivé vody a kúpele
    "57/2018": ["business"],  # regionálna investičná pomoc
    # agriculture and food
    "39/2007": ["agriculture_food"],   # veterinárna starostlivosť
    "280/2017": ["agriculture_food"],  # poskytovanie podpory v pôdohospodárstve
    "229/1991": ["agriculture_food"],  # úprava vlastníckych vzťahov k pôde
    "503/2003": ["agriculture_food"],  # navrátenie vlastníctva k pozemkom
    # energy
    "250/2012": ["energy"], "251/2012": ["energy"], "309/2009": ["energy"],
    "218/2013": ["energy"],  # núdzové zásoby ropy
    # transport
    "56/2012": ["transport"], "514/2009": ["transport"], "338/2000": ["transport"],
    "8/2009": ["transport"], "106/2018": ["transport"], "143/1998": ["transport"],
    # environment
    "79/2015": ["environment"], "364/2004": ["environment"], "543/2002": ["environment"],
    "137/2010": ["environment"], "24/2006": ["environment"],
    # construction and regional development
    "50/1976": ["construction_regional"], "200/2022": ["construction_regional"],
    "201/2022": ["construction_regional"],
    "222/2022": ["construction_regional"],  # štátna podpora nájomného bývania
    # education
    "245/2008": ["education"], "131/2002": ["education"], "138/2019": ["education"],
    # justice
    "757/2004": ["justice"], "300/2005": ["justice"], "301/2005": ["justice"], "160/2015": ["justice"],
    # interior
    "404/2011": ["interior"],
    "73/1998": ["interior"],   # štátna služba príslušníkov Policajného zboru, NBÚ, …
    # digital
    "95/2019": ["digital"],
    "452/2021": ["digital"],  # elektronické komunikácie
    "69/2018": ["digital"],   # kybernetická bezpečnosť
}

# Title keywords -> area. Checked against the lower-cased title.
KEYWORDS = [
    (r"rodin|\bdieť|\bdeti\b|detí\b|výživn|materstv|rodičovsk|náhradn\w* starostlivos", "family"),
    (r"výrobk|spotrebiteľ|posudzovan\w* zhody|\bceny\b|cenách|technick\w* požiadavk|technických predpisov"
     r"|sprístupňovan\w*[^,]{0,60} na trhu|nebezpečenstvom výbuchu|tlakov\w* (nádob|zariaden)", "goods_consumer"),
    (r"obchodn\w* (register|spoločnos)|podnikan|živnost|konkurz|účtovn|verejn\w* obstarávan"
     r"|investičn\w* pomoc", "business"),
    (r"\bdan[eií]\b|\bdaň|\bdaňov|poplatk|rozpočt|úver|bank", "tax_finance"),
    (r"mzd|zamestnan|sociáln\w* (poisten|služb)|dôchod|hmotnej núdz", "social_labour"),
    (r"zdravot|liek|lekár|nemocn|kúpe", "health"),
    (r"potravin|veterin|poľnohospod|pôdohospod|lesn|rybár|odrôd|pestovan\w* rastl|pozemk", "agriculture_food"),
    (r"elektrin|plyn|tepl|energ|ropy", "energy"),
    (r"doprav|vozidl|cestn|železni|letec|plavb", "transport"),
    (r"odpad|vod[ayn]|ovzduš|prírod|životn\w* prostred", "environment"),
    (r"stavebn|územn\w* plán|bytov|bývan", "construction_regional"),
    (r"elektronick\w* komunikác|poštov|frekvenčn|kybernetick", "digital"),
    (r"škol|pedagog|vzdeláv|študent", "education"),
    (r"súd|exekú|notár|trestn|väzb", "justice"),
]

# Issuer substring (genitive, as printed under the title) -> area. Order matters:
# "pôdohospodárstva" must be tested before "hospodárstva".
ISSUERS = [
    ("práce, sociálnych vecí a rodiny", "social_labour"),
    ("financií", "tax_finance"),
    ("národnej banky", "tax_finance"),
    ("zdravotníctva", "health"),
    ("pôdohospodárstva", "agriculture_food"),
    ("dopravy", "transport"),
    ("hospodárstva", "business"),
    ("pre reguláciu sieťových odvetví", "energy"),
    ("jadrového dozoru", "energy"),
    ("normalizáciu, metrológiu", "goods_consumer"),
    ("životného prostredia", "environment"),
    ("školstva", "education"),
    ("spravodlivosti", "justice"),
    ("vnútra", "interior"),
    ("obrany", "defence"),
    ("kultúry", "culture_sport"),
    ("cestovného ruchu a športu", "culture_sport"),
    ("investícií, regionálneho rozvoja a informatizácie", "digital"),
    ("elektronických komunikácií", "digital"),
    ("národného bezpečnostného úradu", "interior"),
]


def classify(record: dict) -> dict:
    """Return {"primary": area, "areas": [...], "basis": "acts"|"title"|"cited_text"|"issuer"|"none"}."""
    found: list[str] = []
    basis = "none"
    for c in record.get("citations", []):
        for a in ACTS.get(c["target"], []):
            if a not in found:
                found.append(a)
    if found:
        basis = "acts"
    title = (record.get("index_title") or "").lower()
    for pat, a in KEYWORDS:
        if re.search(pat, title) and a not in found:
            found.append(a)
            basis = basis if basis != "none" else "title"
    if not found:
        for c in record.get("citations", []):
            last = (c.get("checks") or [{}])[-1]
            text = (last.get("unit_text") or "").lower()
            for pat, a in KEYWORDS:
                if text and re.search(pat, text) and a not in found:
                    found.append(a)
                    basis = "cited_text"
    if not found:
        issuer = (record.get("regulation", {}).get("issuer") or "").lower()
        for sub, a in ISSUERS:
            if sub in issuer:
                found.append(a)
                basis = "issuer"
                break
    if not found:
        found = ["other"]
    return {"primary": found[0], "areas": found, "basis": basis}


def parse_area_filter(spec: str | None) -> set[str] | None:
    if not spec:
        return None
    want = {s.strip() for s in spec.split(",") if s.strip()}
    unknown = want - set(AREAS)
    if unknown:
        raise SystemExit(f"unknown area(s): {', '.join(sorted(unknown))}. Choose from: {', '.join(AREAS)}")
    return want
