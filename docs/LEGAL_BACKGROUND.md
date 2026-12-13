# Legal background: from the German "legal exploits" to Slovak law

> **Status:** a working note for building the screening tool. It is not legal advice. Points
> marked **[verify]** are my best understanding and must be checked by a Slovak public-law
> specialist before any finding is published or relied on.

## 1. What Ringe & Folkerts found in Germany

Felix Ringe and Linus Folkerts ("Legal Exploits", 28 Oct 2026, felixringe.com/legal-exploits)
used LLMs to find German regulations (*Rechtsverordnungen*) whose provisions are **not covered
by the statutory authority the regulation cites**. The three published cases are all
**amending regulations**:

| Case | Regulation | Defect | Claimed consequence |
|---|---|---|---|
| 1 | BKV § 9(5), confidentiality of advisory-council materials (2026 amendment) | cites SGB VII § 9(1), but the matching authority is § 9(1a) sentence 4 | sentences 2–3 void → material obtainable under the Freedom of Information Act (IFG) |
| 2 | AufenthV Annex C, Mali added to the airport-transit-visa list (2015) | cites § 69 and parts of § 99 AufenthG, not § 99(3a) | Mali entry void → transit without visa |
| 3 | SAZV annex, JSEC added (2025) | omits SG § 30c(6) with § 93(2) no. 7 | entry void |

The legal lever is **Art. 80(1) sentence 3 of the Basic Law (Grundgesetz)**: a regulation must
cite its legal basis (the *Zitiergebot*, the duty to cite), and the Federal Constitutional
Court treats provisions not covered by a cited basis as **void**. The write-up gives no
pipeline, prompts, model names or hit rates. This repository supplies its own.

## 2. The Slovak framework

### Who may issue secondary legislation

| Instrument | Constitutional basis | Requirement |
|---|---|---|
| **Nariadenie vlády** (government regulation) | Art. 120(1) Ústavy SR: "Vláda na vykonanie zákona môže vydávať nariadenia." | Must *implement a statute*, stay within its limits. **No specific delegation is required** for Art. 120(1) regulations. |
| **Aproximačné nariadenie vlády** (approximation regulation transposing EU law) | Art. 120(2) + zákon č. 19/2002 Z. z. **[verify current wording]** | May regulate EU-law matters within the limits that act sets. |
| **Vyhláška / výnos** of a ministry or other central body | Art. 123: "…na základe a v medziach zákonov môžu vydávať všeobecne záväzné právne predpisy, **ak sú na to zákonom splnomocnené**." | Needs an **express statutory delegation** to *that* body, and must stay within it. |
| Any instrument imposing **obligations** | Art. 13(1)(a): obligations only "zákonom alebo na základe zákona, v jeho medziach" | A decree cannot create obligations beyond those the act allows. |
| Any instrument **limiting fundamental rights** | Art. 13(2): limits "len zákonom" | Secondary legislation cannot limit fundamental rights. |

So the Slovak analogue of the German test applies most sharply to **ministerial decrees
(vyhlášky)**. For government regulations the test is looser: does the provision *implement*
a statute and stay within it?

### The citation (úvodná veta)

Slovak decrees open with a formula: *"Ministerstvo … podľa § X ods. Y zákona č. …/… Z. z. …
ustanovuje:"*. This comes from the **Government Legislative Rules** (Legislatívne pravidlá
vlády SR) and drafting practice, **not from the Constitution** **[verify]**. Slovakia has no
express constitutional duty to cite equivalent to Art. 80(1) sentence 3 of the Basic Law.

**Consequence for this project.** A Slovak *miscitation* (provision covered by an uncited
delegation in force) is probably only a formal defect, not a ground of invalidity **[verify]**.
The decisive question is **material**: does *any* valid delegation to *this* issuer cover
the provision? The tool therefore ranks gaps as:

1. **Material gaps.** No delegation covers the provision, the issuer is wrong, the provision
   exceeds the delegated scope, it conflicts with the act, or it imposes obligations or limits
   rights without a statutory basis. These are the candidates that matter.
2. **Formal gaps.** The cited basis is wrong or missing, but an uncited delegation covers the
   provision. Reported, ranked lower.
3. **Lost basis.** The regulation is still in force but its enabling provision was later
   repealed or rewritten. Whether such a regulation lapses, or remains valid until repealed
   or annulled, is unsettled in my understanding **[verify]**.

### No automatic nullity

German doctrine treats an uncovered provision as void from the start. In Slovakia, review is
**concentrated in the Constitutional Court (Ústavný súd)**:

* **Art. 125(1)(b).** The Court decides whether government regulations and ministerial decrees
  conform to the Constitution, constitutional acts, international treaties and **statutes**.
* **Art. 125(3).** If it finds non-conformity, the provisions **lose effect**. The issuer must
  fix them within 6 months, or they lose validity.
* **Art. 130(1).** Who may file: at least 1/5 of MPs, the President, the Government, a court,
  the Prosecutor General, the Public Defender of Rights (in her field), and others **[verify
  the full list]**.
* **Art. 144(2).** A judge who considers a decree applicable to the case contrary to a statute
  must stay the case and refer it to the Constitutional Court **[verify wording]**.

So the "exploit" path in Slovakia is: raise the defect in proceedings, so that the court
refers it, or bring it to someone with standing. It is **not** "the provision is void and I
may ignore it today". Each candidate's `practical_consequence` field must reflect this.

## 3. Gap taxonomy used by the tool

| Code | Meaning | Rank |
|---|---|---|
| `NO_STATUTORY_BASIS` | No delegation in any cited act (or obviously elsewhere) covers the provision | material |
| `EXCEEDS_DELEGATED_SCOPE` | A delegation exists, but the provision goes beyond its subject matter or limits | material |
| `WRONG_ISSUER` | The delegation is addressed to a different body (another ministry, the government) | material |
| `CONTRA_LEGEM` | The provision contradicts the act it implements | material |
| `OBLIGATION_OR_RIGHTS_LIMIT_WITHOUT_LAW` | Imposes duties or limits rights not provided for by statute (Art. 13) | material |
| `CITED_BASIS_NONEXISTENT` | The cited provision did not exist when the regulation was issued or took effect | formal → material if nothing else covers it |
| `MISCITED_BASIS` | Covered only by an uncited delegation | formal |
| `BASIS_LATER_REPEALED` | Regulation still in force; its enabling provision is gone | uncertain |
| `OTHER` | Anything else worth a human look | — |

## 4. Responsible handling

Like Ringe & Folkerts, publish only candidates whose exploitation would not cause serious
harm. Report the rest privately to the issuing ministry, and, where appropriate, to the
Government Legislative Council (Legislatívna rada vlády SR) or a body with standing under
Art. 130. See [`DISCLOSURE.md`](../DISCLOSURE.md).
