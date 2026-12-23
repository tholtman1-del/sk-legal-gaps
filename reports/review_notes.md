# Notes for human review

Checks made by the coordinating session against cached statute text. They are not
verifier verdicts, and each was a targeted search, not a full reading of the act.

## 418/2010 § 16 (verdict CONFIRMED, wrong issuer)

Act 364/2004, version 2010-12-31. § 4c ods. 5 and 10 refer the criteria and
classification of groundwater status to the regulation under § 81 ods. 1 písm.
h) and i), which the government issues.

- The decree's § 16 ods. 5 (good quantitative status) largely repeats § 4c ods. 7
  of the act, so that part of the finding is weak.
- For § 16 ods. 4, 8 and 9 (the two classes, conditions for good chemical status)
  no matching wording was found in the act.
- § 2 of the act was not checked.

## District office clause in bird-area decrees ("ak tak určí obvodný úrad")

**The finding does not hold under the law in force today.** Act 543/2002 § 68
gives the district office the power "určuje územné a časové obmedzenie výkonu
činností uvedených vo všeobecne záväznom právnom predpise vydanom podľa § 26
ods. 6". It was added by act 145/2010, in force from 2010-05-01. It is absent
from the version in force 2009-01-01 to 2010-04-30 and from earlier ones.

The decrees listed below were analysed without § 68, so treat the finding as
rebutted whatever the recorded verdict says. What remains is historical: the
affected decrees were issued before the power existed. An earlier version of this
note said no such provision had been found; that search read only the 2006 and
2007 versions and was too narrow.

One finding each (24 decrees): 234/2006, 593/2006, 17, 18, 19, 21, 22, 23, 24, 25,
26, 27, 30, 31, 437 and 440/2008, 434, 436, 438 and 439/2009, 189, 192, 193 and
194/2010. The other finding on 24/2008 (species not named in § 1) is not affected.

## Not recorded as findings

- 122/2004 § 3: appears to repeal protection of sites unrelated to the decree's
  subject. Repeal clauses are excluded by the analyst instructions, so it was
  not verified.

## 170/2021 (decree implementing Act 543/2002): confirmed findings checked against current text (2026-12-22)

The verifier judged these on the 2021 text of the Act. Re-checked against the Act version of 2026-11-10 and the decree version of 2025-01-01:

- Act §§ 41(7), 42(4), 47(3) and 56(7) are worded the same as in the 2021 version.
- Decree §§ 12(1), 14(1), 22(9) and 32(2) still contain the challenged sentences.
- No paragraph of the Act mentions expropriation ("vyvlastn"), so no exception for § 22(9) was found in the Act itself.
- Not checked: other acts (building, expropriation, hunting) that might supply a basis.

## National park zoning and the "three quarters" goal (apply one standard)

Act 543/2002 § 19(2) and § 30(4) set a goal of natural processes on three quarters of a national park, § 30(4) "spravidla" (as a rule). Analysts treated shortfalls differently:

| Declaration | Share in zones A+B (as reported by the analyst) | Recorded as a finding |
|---|---|---|
| 191/2026 Poloniny | about 24 % | yes (confidence low) |
| 386/2023 Slovak Karst | about 27.5 % | no |
| 190/2026 Malá Fatra | about 38 % | no |
| 427/2023 Veľká Fatra | about 53 % | no |
| 189/2026 Nízke Tatry | about 64 % | no |

At the final re-check, judge these together. The act's transitional provisions were not supplied to the analyst of 191/2026.

## Long statute sections were cut off (fixed 2026-12-22)

Cited sections longer than 12,000 characters were shortened, which could hide powers listed late in them.
43 unfinished prompts were rebuilt with the full text. These 11 analyses were made with shortened
statute text and need re-checking at the end:

2003-0059, 2008-0075, 2013-0337, 2014-0127, 2014-0254, 2015-0365, 2015-0366, 2015-0371, 2021-0170, 2021-0538, 2023-0250

## The analysis read original texts, not current ones (found 2026-12-22)

Every regulation was analysed as originally published. `reports/current_text_check.md` compares each
finding with the latest consolidated version (`python3 -m sklegal.currency`). Of 49 confirmed findings:

- No longer apply (4): 665/2005 (§§ 36, 47, 48 wording removed), 231/2009 § 3 ods. 10 (removed),
  207/2016 § 3 ods. 5 (removed, version of 2023-11-01), 224/2022 § 32 ods. 1 (the words about school
  holidays were deleted, version of 2024-10-01).
- Partly reworded or annex changed, need reading (4): 206/2007 § 7 ods. 1, 418/2010 § 16 ods. 9,
  371/2015 (annexes), 154/2024 (annexes).
- Unchanged wording (41).

Coverage gap: provisions added by later amendments have not been analysed.

## Open points left for lack of statute text (re-check at the end)

Analysts noted these in `limitations` and did not raise findings because the relevant sections were not supplied.

- 75/2023 § 7(3): ban on selling listed goods in school buffets and vending machines, and on bringing in food. Check against § 24 of Act 355/2007.
- 208/2014 § 4(1)(e): individual employees' health results passed to public health authorities. Check against §§ 30a to 30d of Act 355/2007.

This is a common pattern, not limited to these two: the end re-check should go through the `limitations` of analyses without findings and supply the missing sections.
- 422/2011 § 1 ods. 3, 6 and 7 (comparator rules); 280/2022 § 4 ods. 2 and § 6 ods. 6-7; 298/2022 § 2c ods. 2 (new reference GDP applied to earlier applications); 183/2025 § 3 ods. 4 and § 4 ods. 6 (psychological fitness for § 52 applicants). Added after batch A098.

## Text dropped by the parser (fixed 2026-12-22)

Until this fix the renderer dropped unlabelled list items (the dash lines), the closing words after a
list and free text blocks, in regulations and in the statutes they are checked against. Records and all
unfinished prompts have been rebuilt. Finished analyses whose prompt lacked more than 40 characters are
listed in `parser_fix_affected.tsv`: re-check them at the end, starting with those that have findings
(a finding may rest on an incomplete Act), then those missing the most text (a gap may have been missed).
The amounts include harmless material such as signatures and map captions.

## Possibly repealed, with findings (check at the end)

776/2004 (Slov-Lex lists 576/2004 as repealing it) and 237/2010 (304/2026) are counted as in force,
so their findings may be moot.

## Verdicts resting on material that was not supplied

67/2025 and 106/2025 were weakened partly with a Schengen Borders Code defence from the verifier's own
knowledge: check it against the Code.

## Annexes with prohibitions that could not be reviewed

213/2011 (text ends after the headings of annexes 1-2) and 114/2019 (annex 4 is only a placeholder). Their
prohibited activities were not checked: they are likely only in the PDF of the Collection.

## Basis possibly gone (screen at the end)

22/2010: the supplied data show that § 16(4) of Act 162/1995, its basis, no longer exists.

## Misleading BASIS_REBASED flags (check at the end)

456/2001, 464/2001, 465/2001: flagged as rebased to § 17b(5) of Act 566/1992, but 607/2008 rewrote their
formulas to cite § 17h(2) of Act 566/1992 and §§ 5(3) / 4(11) of Act 659/2007, which those prompts did not carry.

## Last analysis batches: checks needing statute text (A164, A165)
- 45/2016: only § 21 of Act 93/2005 was supplied. Check § 13 (instructor authorisation groups) first, then the § 8(1) 12-month course cap, § 7(3), § 9(4) and § 17(2).
- 9/2009: §§ 79-81 of Act 8/2009 were not supplied. Check § 17(2), § 22(4)-(9) and § 25c(2). The § 35(6), (7), (10) reference to § 123(18) looks stale (now § 123(16)).

## Confirmed verdicts with a stated gap in the material (V062-V070)
- 351/2010 § 103(6): check the definitions in Act 513/2009 (not supplied) before relying on the verdict.
- 423/2021 § 14(2): the current § 31 of Act 338/2000 was partly cut off.
- 152/2024 § 2: check the amending Act for a transitional saving clause.

## Re-check rebuttals that rest on changed wording (not on a legal defence)
- 278/2003 § 20(5), 143/2012 § 4(5), 55/2007 § 3(3)-(4) and annex 3: rebutted because the rule is no longer in that unit of the current text. The original wording may still matter for past decisions. For 143/2012 and 55/2007, check whether the rule moved elsewhere.

## Re-analyses that did not read the whole text
- R024: the annexes of 221/2016 and 367/2007 were read only in part. Read them in full.

## Open points from the re-analysis (R027, R047)

- 288/2022: the 155 annexes (frequency use plan) are download-only, so only §§ 1-3 were reviewed.
- 2005-0380 (drug precursors): a re-check session reports that amendment 390/2025 was issued by the Ministry of Economy, while the Act as of 1 January 2026 gives the power to the Ministry of Health. If the competence moved before 390/2025 was issued, this would be a wrong-issuer defect. The prompt did not give the date of the move; not checked yet.

## Coverage of the re-analysis (R019-R054)

130 of the 313 re-analyses name parts in their `limitations` with "NOT READ:". Mostly these are annexes or table rows that were not in the supplied text at all (download-only forms, maps, standards, shortened tables). Sessions before R029 did not have to use that marker, so the count is a lower bound. A finding, or the absence of one, says nothing about those parts.
