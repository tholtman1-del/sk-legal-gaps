# Pilot run: Collection of Laws 2023–2026

**Date:** 13 Dec 2026 · **Scope:** every government regulation (*nariadenie vlády*) and ministerial
decree (*vyhláška*) published with full text in 2023–2026 · **Stages run:** crawl and lint.
The LLM stages (`analyze`, `verify`) were **not** run, because no API credentials were available
in the environment used. Everything below comes from the deterministic stages plus a manual
check of each remaining flag.

## Corpus

| | |
|---|---|
| Regulations screened | 6,042 (every vyhláška, nariadenie vlády, výnos and opatrenie of 1993–2026) |
| Still in force (13 Dec 2026) | 2,779, of which 1,379 are not amending regulations |
| Pages cached from static.slov-lex.sk | ~16,900 (rebuilding from cache needs no requests) |
| Crawl time | the first pilot (2023–2026, 743 records) took ~45 min; 1993–2022 took several hours, run year by year |

Area counts are in `reports/candidates.md` ("By area").

### Outcome of the full run (1993–2026)

* 2,104 records carry some lint flag; almost all are info or low (spent amendments, renumbered
  provisions, carry-overs, time-limited measures).
* 53 records were triaged by hand (`reports/triage.json`): 3 **candidates**, 19 orphans, 18 spent,
  8 carried over, 4 resolved, 1 false positive.
* After triage, only the three candidates keep a medium flag: **29/2023**, **323/2008** (as amended
  by 542/2021) and **164/2003**. No record has a high flag.
* Most real gaps in older law are *orphans*: still listed as in force, with the basis gone and the
  subject now governed elsewhere. They are legal-hygiene findings, not live conflicts.
* The run also found errors in Slov-Lex's status data: repeals recorded on neither page
  (62/1994 by 252/1997 § 4, 11 records in all), open-ended versions followed by later ones
  (291/2014), and repealers with no dated history (35/2025). The tool now corrects for all three.

## Lint results, and what the pilot taught the detector

The first lint pass flagged 329 regulations. Nearly all were **artefacts**, which led to five
fixes now in the code:

1. **Newer drafting wording.** Recent acts delegate through a *"vykonávací (právny) predpis"*
   rather than a *"všeobecne záväzný právny predpis"*. They also put long phrases between
   *"môže"* and *"nariadením vlády ustanoviť"*.
2. **Future versions.** Slov-Lex lists consolidated versions that take effect in the future
   (some as late as 2029). "Current" must mean *in force today*.
3. **Renumbering.** Amendments often renumber paragraphs: 8/2009 § 77(8) became § 77(6), and
   245/2008 § 155(11) became § 155(9). The builder now searches the act in force today for the
   cited text, and reports `BASIS_RENUMBERED` (info) when it finds a ≥ 90% match elsewhere.
4. **Like-for-like comparison.** The "then" enabling check counted lead-in text. The "now" check
   did not.
5. **Layout.** Some regulations carry their opening formula in `predpis.odsek-1`, and the
   signature block reuses ids. The parser now selects the formula by position and wording.

After the fixes:

| Flag | Count | After manual check |
|---|---|---|
| `CITED_PROVISION_MISSING` | 0 | Every cited provision exists in a version in force on the issue or effective date. |
| `BASIS_RENUMBERED` (info) | 19 | Delegation survives under a new number. |
| `BASIS_GONE_WHILE_IN_FORCE` | 2 | **2 candidates** (below). |
| `BASIS_NO_LONGER_ENABLING` | 4 | 1 reworded and moved (358/2023 → 576/2004 § 9b(19)); 3 amendments to a since-repealed regulation on prisoners' pay (subject moved to the ministry under 475/2005 § 102(1)). |
| `CITED_PROVISION_NOT_ENABLING` | 2 | 11/2025 implements Civil Code § 449(2) under Art. 120(1), which is permissible for a government regulation. 127/2026 is a repeal (see the row above). |
| `NO_PROVISION_CITED` | 1 | 371/2023 uses the Art. 120(1) formula *"na vykonanie zákona č. 5/2004 Z. z."*, which is permissible. |

**Conclusion:** mechanical citation defects are rare in recent Slovak legislation. The opening
formulas are machine-generated and linked, and none of the 743 cites a provision that did not
exist. As in the German study, the interesting question is substantive: does the cited
delegation *cover* each provision? Only the LLM stage can answer it.

## Candidates for expert review

All unverified. See `DISCLOSURE.md` before sharing.

### A. Basis removed while the regulation remains in force

1. **29/2023 Z. z.** (Ministry of Health decree on "circumstances worthy of special
   consideration" for the special price regulation of medicines). It cites **§ 21(15) of Act
   No. 363/2011 Z. z.** That provision is absent from the version in force from 1 Nov 2026. The
   act's transitional provision § 98k refers to proceedings under § 21 "v znení účinnom do
   31. októbra 2026". To check: whether the amending act repealed the decree expressly or
   impliedly, or replaced the scheme.
2. **22/2024 Z. z.** (amending the government regulation on the accommodation allowance). It cites
   **§ 27k(9) of Act No. 91/2010 Z. z.** (tourism support). No delegation on accommodation
   allowances remains in the version in force today. To check: whether the scheme was moved to
   another act (cf. 480/2002 § 36a) and the base regulation was repealed.

Whether a Slovak regulation lapses when its enabling provision is repealed, or stays valid until
repealed or annulled, is one of the open **[verify]** points in `LEGAL_BACKGROUND.md`.

### B. Delegation addressed to a different (predecessor) body

3. **The Ukrainian food-import decrees of the Ministry of Economy.** 131/2023 (ban; amended
   by 158/2023 and repealed by 167/2023), and 364/2023 (follow-up ban, still in force; amended
   by 447/2023 and 17/2025). They rest
   on **§ 56(1)(a) of Act No. 42/1980 Zb.** That delegation empowers the *Federal Ministry of
   Foreign Trade of the ČSSR*. This is a `WRONG_ISSUER`-type question: the obvious defence is
   succession of competences, which must be checked against the competence act. Trade measures
   also fall within the EU's exclusive competence. This series was widely reported at the time;
   it is listed as a test that the pipeline surfaces known contested instruments, not as a
   discovery.

## In-session analysis of 15 regulations (13 Dec 2026)

There was no API key, so the analyst and verifier steps were done by hand in a Claude Code
session, not by `sklegal analyze`/`verify`. The inputs were the `analyze --dry-run` prompts plus
extra statute text fetched from Slov-Lex. The results are in the pipeline's JSON format
(`data/analysis/`, `data/verify/`, each with a `_meta` note) and the report is in
`reports/candidates.md`. **Independence is reduced:** the same model, in the same context, both
wrote and attacked each finding.

Sample: the 4 lint candidates, plus 3 family, 4 goods/consumer and 4 business regulations.
Result: 10 findings in 7 regulations. 4 were CONFIRMED and 6 WEAKENED. None is high-harm.

| Regulation | Finding | Verdict |
|---|---|---|
| 29/2023 (MZ, medicine price regulation) | Basis abolished by Act 258/2026, but the decree is never repealed and still listed as in force | CONFIRMED (legal hygiene, low harm) |
| 22/2024 | No finding: spent amendment, base regulation repealed. **Tool artefact** | – |
| 131/2023, 364/2023 (MH, Ukrainian food bans) | Conflict with exclusive EU trade competence; federal-ministry delegation (WRONG_ISSUER, weakened to MISCITED_BASIS) | CONFIRMED / WEAKENED |
| 352/2025 (NV, emergency social subsidies) | § 3ya(6) presumes that the § 8a budget-rule conditions of *another* statute (523/2004) are met, which § 15a of 544/2010 does not allow; emergency clause used for general regional social-service costs | CONFIRMED / WEAKENED |
| 11/2025 (NV, Civil Code funeral costs) | Ties "reasonable" funeral costs to the € 2,324.40 social-insurance cap. A possible cap on a tort claim in an Art. 120(1) regulation, only until the new Civil Code 260/2026 takes effect (1 Jul 2027) | WEAKENED |
| 237/2026 (MF, fuel price cap) | Undefined "nákupná cena" (intra-group transfer price) weakens the margin cap | WEAKENED |
| 112/2026 (MH, footwear labelling) | REACH carve-out not found in Directive 94/11/EC; practically empty | WEAKENED |
| 222/2026, 5/2025, 174/2026, 143/2026, 178/2026, 421/2025, 247/2025 | No finding | – |

What this shows: in this sample, the most interesting results came from **reading the
regulation against other statutes** (523/2004 for 352/2025, the new Civil Code for 11/2025). No
citation check can catch those, and the lint had flagged neither regulation.

### Status refresh (same day)

`sklegal status` recomputed in-force status for all 743 records. The status of 76 records
changed. 32 amendments are now marked as spent (their base regulation has lapsed). 24 records
that had been wrongly counted as not in force were rebuilt with the check against the version
of the act in force today.

New lint results:

* **BASIS_ACT_REPEALED** (whole cited act repealed): three hits, all explained by transitional clauses.
  - 151/2024 and its amendment 36/2025 (accommodation allowance for refugees) rest on asylum
    act 480/2002. That act was repealed by 69/2026 from 12 Jun 2026, but § 90 of 69/2026 keeps
    151/2024 in force until the new implementing regulation under § 69(18). The tool now detects
    this (`BASIS_CARRIED_OVER`).
  - 38/2025 amends decree 453/2000 under the old building act 50/1976 (repealed from 1 Apr 2025).
    The building act **25/2025**, not the act that repealed 50/1976 (200/2022), keeps 453/2000 in
    force "najneskôr do 31. marca 2027". The tool now also searches every cached act for such a
    clause and finds 25/2025. Note that Slov-Lex shows no end date for 453/2000, although the
    statute gives one.
* **BASIS_REPEAL_SCHEDULED**: 11/2025. Informational: the amended regulation 87/1995 is repealed
  together with the 1964 Civil Code on 30 Jun 2027 (§ 1919 item 6 of 260/2026).
* 352/2025: the government's emergency situation of 26 Feb 2022 (influx from Ukraine) was still
  declared in December 2025, according to the Ministry of Interior's monthly situation report
  12/2025. The timing condition of § 15a of 544/2010 was therefore met.

### Triage of the 1993–2026 flags (13 Dec 2026)

Verdicts are in `reports/triage.json`, and `lint` applies them.

| Record | Flag | Verdict |
|---|---|---|
| 29/2019 | `CITED_PROVISION_MISSING` | Cites „§ 66 písm. l) a o)“ of 221/2006 where the § has paragraphs; the letters are in ods. 1. Now `CITATION_IMPRECISE` (info). |
| 197/2018 | `NO_PROVISION_CITED` | Slov-Lex has no link in the opening formula; the citation is now read from the text. |
| 367/2019, 63/2017 | `CITED_PROVISION_NOT_ENABLING` | 563/2009 § 15(5) stopped delegating tax-return forms to a decree on 1 Jan 2020, which is also the effective date of 367/2019. § 165i(1) keeps forms set under the old § 15 valid. **Carried over** (new generic detector). |
| 223/2021 | `CITED_PROVISION_NOT_ENABLING` | Cites the outgoing § 4(2) of the customs act in order to delete the cash-declaration form. Consistent: **false positive**. |
| 161/2016, 36/2017, 197/2017 | `BASIS_GONE_WHILE_IN_FORCE` | The export-refund delegation (§ 31(1) of 199/2004) is gone, and so is the implementing text in 161/2016. **Resolved**. |
| 253/2020 | `BASIS_GONE_WHILE_IN_FORCE` | COVID-era temporary protection, extendable only until 31 Dec 2020. **Spent**. |
| 287/2019 | `CITED_PROVISION_NOT_ENABLING` | Co-cites a substantive § 3(3) next to the enabling § 22 of 18/1996. Now low automatically. |
| 110/2016 | `BASIS_GONE_WHILE_IN_FORCE` | Sports act 440/2015 § 100(1)(f)–(h) are now § 100(1)(a)–(c) (Ministry of Sport). The tool matched the whole paragraph instead of the cited letters; this is fixed, and the record now shows `BASIS_RENUMBERED`. |
| 215–218/2015, 280/2015 | `BASIS_GONE_WHILE_IN_FORCE` | Orders extending a collective agreement to a sector; they last as long as the agreement. Now `COLLECTIVE_AGREEMENT_EXTENSION` (info). |
| 84, 222, 449/2015, 292/2015 | `BASIS_ACT_REPEALED` | The Civil Procedure Code 99/1963 lapsed in 2016, but other cited acts (757/2004, 301/2005, 233/1995) and the amended decrees are still in force. Now low. |
| 394/2014, 85/2014 | `BASIS_ACT_REPEALED` / `BASIS_GONE_WHILE_IN_FORCE` | Pay tariffs for 2015 and the SO₂ quota for 2015: **spent** one-year measures. |
| 253/2014, 252/2014, 254/2014, 397/2014 | `CITED_PROVISION_NOT_ENABLING` / `NO_PROVISION_CITED` | Detector gaps, now fixed: „vyhlási … všeobecne záväzným právnym predpisom“ is now read as a delegation; a co-cited provision of any act counts; acts linked without an anchor are read from the text. |
| 91/2013 | `BASIS_ACT_REPEALED` | 452/2021 kept it for at most six months; it lapsed on 31 Jul 2022 (replaced by 224/2024). Now `CARRY_OVER_EXPIRED`. |
| 11/2013 | `BASIS_ACT_REPEALED` | Tourism investment-aid form under the replaced 561/2007: **spent**. |
| 422/2012 | `BASIS_GONE_WHILE_IN_FORCE` | 314/2012 § 6(8) became § 6(7), reworded into a lead-in plus letters; matched now. |
| 189, 216–219/2011 | `BASIS_ACT_REPEALED` | 250/2012 § 43(3): „zostávajú platné a účinné do 31. decembra 2013“. Lapsed by statute (`CARRY_OVER_EXPIRED`). |
| 134/2011, 135/2011 | `BASIS_GONE_WHILE_IN_FORCE` | Repealed by 392/2015 § 15. The repeal is shown only on the repealer's page; the repeal index now catches it. |
| 536/2011 | `CITED_PROVISION_MISSING` | § 53(6) of 530/2011 is in the published text but missing from every Slov-Lex consolidation. Now `CITED_PROVISION_NOT_CONSOLIDATED` (low). |
| 461/2011 | `BASIS_ACT_REPEALED` | KURS 2001 changes under the old building act; 200/2022 § 40b(4) applies binding parts approved under the old rules until a new KURS (due 31 Mar 2027). **Carried over** (implicitly). |
| 409/2010 | `BASIS_ACT_REPEALED` | Christmas allowance „v roku 2010“. Now `TIME_LIMITED_BY_TITLE` (info). |
| 312/2010, 448/2010 | `NO_PROVISION_CITED` | Irregular markup (formula in the title block / in Čl. I); the parser now finds it. |
| 21/2009 | `BASIS_ACT_REPEALED` | Repealed by 357/2015; the history has no end date. A repeal by an act in effect now overrides an open-ended history. |
| 365/2009 | `BASIS_GONE_WHILE_IN_FORCE` | 581/2004 § 6(12)(b) became § 6(6)(b) (85% similar, same letter): renumbered. |
| 246/2009 | `BASIS_GONE_WHILE_IN_FORCE` | Čl. I repealed by NBS measure 180/2012 § 18 before the basis vanished; only a spent amending article remains. **Resolved**. |
| 323/2009, 324/2009 | `BASIS_ACT_REPEALED` | One-year amounts (academic year 2010/2011; benefit amounts under the replaced 599/2003). **Spent**. |
| 523/2008, 549–550/2008, 40/2008 | `DELEGATION_CHANGED_BEFORE_EFFECT` / `BASIS_ACT_REPEALED` | Amending regulations: a basis problem is judged on the amended regulation. All basis flags of an amendment are now low; the base is read from the title when Slov-Lex has no „Predpis mení“ relation. |
| 420/2008, 336/2008 | `BASIS_ACT_REPEALED` | Tuition limits „na akademický rok 2009/2010“ (now recognised from the body) and benefit amounts in Slovak crowns: **spent**. |
| 319/2008, 48/2008, 57/2015 | `CITED_PROVISION_NOT_ENABLING` / `MISSING` | The Slov-Lex link points to a different § than its own text (§ 89 → #paragraf-90). The text is followed now (`CITATION_LINK_FIXED`). |
| 342/2008 | `CITED_PROVISION_NOT_ENABLING` | „ustanoví osobitný predpis, ktorý vydá ministerstvo“ is now read as a delegation. |
| 418/2006 | `BASIS_ACT_REPEALED` | One-off write-off of tax-penalty arrears on 1 Jan 2007 under 511/1992: **spent**. |
| 619/2006 | `BASIS_GONE_WHILE_IN_FORCE` | MF form for the monthly report of spirits in consumer packaging. 52/2009 abolished the reporting duty and the form delegation (105/2004 § 44(18)–(19)) from 1 Mar 2009. Still listed as in force: **orphan**. |
| 487/2006 | `BASIS_ACT_REPEALED` | Blood-traceability decree under 140/1998. 362/2011 § 143(7) keeps regulations under the old act *until regulations under the new act take effect*, and an MZ opatrenie of 2 Jan 2016 (73/2016) replaced it. The tool now detects such unnamed carry-over clauses in the repealing act and notes the condition. **Orphan** (lapsed in 2016, still listed as in force). |
| 450/2005 | `BASIS_ACT_REPEALED` | Another one-off write-off of tax-penalty arrears under 511/1992 § 103(9): **spent**. |
| 175/2005 | `BASIS_ACT_REPEALED` | Its only content is the repeal of decree 156/2004. Now `REPEALER_SPENT` (info), which also covers 13 other pure repealers. |
| 41, 47, 116, 505/2005 | `BASIS_GONE_WHILE_IN_FORCE` | Animal-health decrees "na vykonanie § 3" of veterinary act 488/2002, whose Čl. I was repealed by 39/2007 § 56. Their main basis is the approximation-decree authorisation 19/2002 § 2(1)(k), still in force, and 39/2007 cites 41/2005 and 505/2005 as applicable law. Now low. Many of them transpose directives since replaced by the EU Animal Health Law (2016/429); whether they still have content is a question of EU law, not of the domestic basis. |
| 55–58, 144, 162, 239, 551, 553, 554/2005 | `BASIS_ACT_REPEALED` | MZ decrees recognising mineral springs and declaring spa protection zones under 277/1994. Spa act 538/2005 § 50(1) and (12) deem springs recognised and zones set under the old rules to be recognised and set under the new act. **Carried over**; detected now (deeming clause matched by key words of the title). A first version of the generic carry-over detector wrongly read § 50(5), which concerns *permits*, as keeping the decrees until 2007. |
| 153/2004 | `BASIS_GONE_WHILE_IN_FORCE` | End-of-life-vehicle recycling targets under waste act 223/2001, whose Čl. I was repealed by 79/2015. The new act carries the same targets in its annex. **Orphan**. |
| 681/2004 | `BASIS_GONE_WHILE_IN_FORCE` | MF criteria for "accepted market practice" under 566/2001 § 132(6). § 132 was removed on 1 Jul 2016 when the EU Market Abuse Regulation took over (MAR Art. 13). **Orphan**. |
| 59/2003 | `BASIS_ACT_REPEALED` | MŠ list of school types for a pay increment under the public-service act 313/2001, replaced by 553/2003 in 2004 with no equivalent rule. **Orphan**. |
| 268/2003 | `BASIS_GONE_WHILE_IN_FORCE` | One of a yearly series raising compensation for lost earnings (Civil Code § 447(3)); since Aug 2004 increases follow social-insurance law. Now `AMOUNT_ADJUSTMENT_SUPERSEDED` (the rule now also covers adjustments of compensations and pensions whose power lapsed). |
| 138, 292, 431, 433, 530/2001 | `BASIS_ACT_REPEALED` | Protected landscape areas and national nature monuments declared under 287/1994. 543/2002 § 104(18): „Chránené územia vyhlásené do účinnosti tohto zákona sa považujú za chránené územia vyhlásené (ustanovené) podľa tohto zákona“. **Carried over**; the deeming detector now reads this phrasing and maps „chránené územia“ to the specific kinds. |
| 596/2001 | `BASIS_ACT_REPEALED` | Heritage reserves (Bardejov, Bratislava, Levoča …) under 27/1987; 49/2002 deems reserves „chránené podľa predchádzajúcich právnych predpisov“ to be reserves under the new act. **Carried over** (detected). |
| 456, 464, 465/2001 | `BASIS_GONE_WHILE_IN_FORCE` | NBS cash-handling decrees under 566/1992 § 17h, rewritten for the euro on 1 Jan 2008. NBS amended them by 607/2008, issued under the new § 17b(5), § 17e(5) and § 17f(10). Now `BASIS_REBASED` (info): a later amendment issued under a live enabling provision re-bases the regulation. |
| 183/1997, 194/1996 | `BASIS_ACT_REPEALED` | Earnings increases „v období od 1. júla 1997 do 30. júna 1998“ / „v čase od 1. júla 1996 do 30. júna 1997“. Now `TIME_LIMITED_BY_TITLE`: a past period in the opening text counts like a past year. |
| 13/1997 | `BASIS_ACT_REPEALED` | Import plant-health inspections under 285/1995 (as 41/2002). **Orphan**. |
| 224/1997, 257/1997 | `BASIS_GONE_WHILE_IN_FORCE` / `BASIS_ACT_REPEALED` | Revitalisation-project content under the 1997 revitalisation act (scheme closed in 2000); state guarantee for state financial institutions, all converted into joint-stock companies by 483/2001 § 121, which itself preserved existing guarantees. **Spent**. |
| 149, 223, 263, 281/1998 | `BASIS_ACT_REPEALED` | Binding parts of four regional spatial plans (ÚP VÚC Trenčín, Žilina, Banská Bystrica, Košice) under 50/1976. 200/2022 § 40(3)–(4): planning documentation approved under the old rules stays a basis until replaced, but lapses on 1 Apr 2032 unless replaced by 31 Mar 2032. **Carried over** (with a deadline). |
| 366, 367, 368/1998 | `BASIS_ACT_REPEALED` | Further energy decrees under 70/1998 (qualifications, licence applications, data). **Orphans**. |
| 4/1998, 53/1998 | `BASIS_ACT_REPEALED` | Customs-duty exemption for contributions in kind under the 1996 customs act (customs are EU law since 2004); training of animal-protection inspectors under 115/1995. **Orphans**. |
| 192/1998 | `BASIS_ACT_REPEALED` | Tax holiday for producers established in 1998: **spent**. |
| 14/1999, 265/1999 | `BASIS_ACT_REPEALED` | Energy decrees under 70/1998 (seats of the State Energy Inspection's regional inspectorates; gas connection and metering), repealed with the act in 2005 by 656/2004 without a carry-over. **Orphans**. |
| 74/2001, 197/2000 | `BASIS_GONE_WHILE_IN_FORCE` | One-off renaming and division of municipalities (221/1996 § 3–4, rewritten in 2002): **spent**. Now `ONE_OFF_TERRITORIAL_CHANGE` (info) automatically. |
| 316/2001 | `BASIS_ACT_REPEALED` | Pre-accession (SAPARD-era) agricultural development programmes: **spent**. |
| 528/2002 | `BASIS_ACT_REPEALED` | KURS 2001 binding part; 200/2022 § 40b(4), as for 461/2011. **Carried over**. |
| 41/2002 | `BASIS_ACT_REPEALED` | Plant-health control decree under 285/1995 (repealed 2005); the subject is now governed by 405/2011 and EU Regulation 2016/2031. **Orphan**. |
| 93/2002 | `BASIS_GONE_WHILE_IN_FORCE` | Prior-consent applications for the central securities depository; 566/2001 § 102 removed in Dec 2016 (EU CSD Regulation). **Orphan**. |
| 1995 | – | No medium or high flags. |
| 62/1994 | `BASIS_ACT_REPEALED` | Repealed by § 4 of the successor decree 252/1997, a repeal Slov-Lex records on neither page. The repeal index now also reads „Zrušuje sa vyhláška … č. N/Y“ from promulgated texts (whole regulations only, not „§ …“ or the amendments listed after „v znení“). This flips 11 records across the corpus to not in force, e.g. 19/2000 (35/2025), 417/2004 (77/2016), 239/2007 (160/2008), 366/2015 (89/2024). |
| 135/1994 | `NO_PROVISION_CITED` (high) | Expulsion decree under „§ 391a ods. 3 Trestného poriadku“ (cited by name only; the old Code 141/1961). The new Code 301/2005 regulates execution of expulsion itself (§§ 441–444) and delegates no decree. **Orphan**. |
| 2/1994, 266/1994 | `BASIS_ACT_REPEALED` | Contaminant limits in food under the public-health act 20/1966 (now the Food Codex and EU law); bodies certifying employment periods under social-security act 100/1988 (replaced by 461/2003). **Orphans**. |
| 24, 32, 76, 119/1993 | `BASIS_ACT_REPEALED` / `BASIS_GONE_WHILE_IN_FORCE` | Transition measures of the first year of the Slovak Republic: stock deductions at the switch to VAT, the 1990 state compensatory allowance, the defunct agricultural-land fund under 307/1992, wind-down of pre-1990 housing-construction support. **Spent** (still listed as in force). |
| 261/1993 | `BASIS_ACT_REPEALED` | Customs-duty exemption for contributions in kind under the 1992 customs act, as 4/1998. **Orphan**. |
| **164/2003** | `BASIS_ACT_REPEALED` | **Candidate.** See below. |
| **542/2021 → 323/2008** | `BASIS_GONE_WHILE_IN_FORCE` | **Candidate.** See below. |

**323/2008 (decree on special educational facilities), as amended by 542/2021.** The decree was
issued under school act 245/2008 § 129: organisation of the educational process in special
educational facilities, individual re-education programmes, forms and methods. The school-act
reform 323/2025 deleted § 129 with effect from **1 Jan 2026**.

* The new § 128 delegates only part of that ground: internal structure, admission and discharge,
  absconding, staffing, pocket money and holding rooms of "výchovné zariadenia".
* No transitional clause preserves decrees issued under § 129, and 323/2008 has not been repealed.
* No replacement decree appears among the act's implementing regulations (Dec 2026).
* § 161y(9) keeps therapeutic-educational sanatoria under the pre-2026 rules until 31 Aug 2027.

Open question: what basis do the decree's provisions on the educational process, re-education
programmes and methods have today?

**164/2003 (priority telecom connections in a crisis).** A decree of the then Ministry of
Transport, Posts and Telecommunications under § 31(4) of the economic-mobilisation act 414/2002.
It defines the "prednostné spojenie" system: who the privileged users are (from the President to
municipalities, the armed forces and hospitals) and what operators must provide.

* 179/2011 repealed 414/2002 from 1 Aug 2011 with no carry-over clause. It names the
  organisation of electronic communications as a mobilisation measure but delegates no decree on
  it (its only delegations go to the economy and environment ministries).
* The electronic communications act 452/2021 § 94(1) now delegates "podrobnosti o prioritnom
  spojení" to the **Ministry of Interior**. No such decree appears among the act's implementing
  regulations (Dec 2026).
* 164/2003 is still listed as in force. Its list of privileged users still names Slovenská
  televízia and Slovenský rozhlas, abolished in 2011.

Open question: on what basis do operators and authorities apply the 2003 list today, and has the
interior ministry regulated priority connection in some other form?

## Session batches A001–A004 and V001–V002 (13 Dec 2026)

The 101 lint-flagged regulations in force were analysed by four Claude Code sessions (one per
batch, no API) and the 35 with findings were checked by two further sessions acting as sceptical
verifiers (`results/`). Together with the 15 earlier in-session analyses: 52 findings, of which
**10 CONFIRMED, 32 WEAKENED, 10 REBUTTED**.

Confirmed findings:

| Regulation | Provision | Gap | Harm |
|---|---|---|---|
| **366/1998** (energy qualifications) | § 7(2) | CONTRA_LEGEM: lets competence be recognised without the exam § 4(7) of Act 70/1998 requires | medium |
| **691/2002** | § 4(7) | Obligation without statute: the employee pays for a retaken exam | low |
| 131/2023, 364/2023 | § 1(b) | CONTRA_LEGEM (Ukrainian food bans, see above) | medium |
| 352/2025 | § 3ya(6) | Exceeds delegated scope (see above) | low |
| 29/2023, 368/1998, 93/2002, 681/2004, 619/2006 | whole | Basis later repealed; still listed as in force | low |

Notable WEAKENED findings, kept for human review: 237/2010 § 1(1) last sentence (a deemed refusal
of substitute land that converts a restitution claim into money), 278/2003 § 20(5) (an animal
ordered killed without compensation), 121/2002 § 12(2) (a prior fire-service assessment for
events, not among the supervision forms the act lists), 164/2003 and 323/2008 (the two lint
candidates). The verifiers rebutted, among others, 121/2002 § 10 (duties of forest owners).

Two things to keep in mind: a session analysis is the same model as the API pipeline would use,
but done by hand and much faster than expected (minutes per batch), so its depth varies; and the
2023–2026 analyses were verified in the analyst's own session, the batch ones by separate sessions.

## Next steps

1. Run the model stages. Without an API key, use the session batches (`batches/README.md`): 51
   analysis batches, A001–A004 first (the lint-flagged regulations). With a key: run `analyze` → `verify` on the corpus. The pilot's 743 records came to ~6.3M tokens (`analyze --dry-run`); the
   full corpus is about eight times that, so start with the lint-flagged or in-force records. Use `--batch submit` for half price, or start with
   `--area` or `--in-force-only` to cut the volume.
2. Done (13 Dec): crawl extended to 1993–2022. The "lost basis" category is richer for older
   regulations, but mostly as orphans and spent measures; it added one candidate (164/2003).
3. Done (13 Dec): delegations that were moved *and* reworded are matched by shared key words
   (crude stems) against enabling units in today's act (`current_delegation_match`, threshold 75%).
   This resolved 358/2023, 341/2023, 511/2022, 223/2022 and 480/2022; 29/2023 stays flagged (35%).
4. Done (13 Dec): spent amendments, scheduled repeals, repealed cited acts, carry-over detection
   in the repealing act. Carry-over clauses in a sibling act (25/2025 for 453/2000) are now found
   by searching every cached act. Still open: hard end dates set by statute but missing from the Slov-Lex history.
5. Have a Slovak public-law specialist settle the **[verify]** points in `LEGAL_BACKGROUND.md`.
   The prompts depend on them.
