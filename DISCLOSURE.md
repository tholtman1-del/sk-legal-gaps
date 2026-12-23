# Handling findings responsibly

## What this repository publishes

By the owner's decision (December 2026), the public page, the XML file and this repository
include **every** candidate, including those rated high harm. They are published as a
demonstration of the process, for experts to check and build on. None has been verified by a
person, and none is presented as a confirmed legal defect. The steps below are what we
recommend before anyone presents a candidate as one.

This tool produces **candidates**, not conclusions. A candidate is a provision of Slovak
secondary legislation that may lack a valid statutory basis. Treat each one as you would a
software vulnerability report.

1. **Verify before you tell anyone.** A Slovak public-law specialist must confirm a candidate
   against the official texts (Slov-Lex, the Collection of Laws as published) and the relevant
   Constitutional Court case law. Work through the "human checks" list in the report. Most
   model findings will not survive this step.
2. **Triage by harm.** Ask what could happen if someone relied on the defect before it was
   fixed. Candidates touching health, safety, public finances, tax, criminal enforcement or the
   rights of vulnerable people are **high harm**. The report withholds the details of those
   automatically.
3. **Report privately first.**
   * The **issuing ministry or central body** (its legislative department). It can fix the
     defect by amendment.
   * The **Government Legislative Council** (Legislatívna rada vlády SR, Úrad vlády SR) for
     systemic issues, such as a pattern of miscitations.
   * Where a provision may affect fundamental rights, a body with standing before the
     Constitutional Court (Art. 130 of the Constitution), such as the **Public Defender of Rights
     (Verejný ochranca práv)**.
4. **Give time to fix** before any publication (90 days is a reasonable default). For
   high-harm candidates, publish only once they are fixed, or not at all.
5. **Publish only low-harm, verified examples.** This follows Ringe & Folkerts, who shared
   only "those vulnerabilities whose exploitation we believe would not cause serious harm".
   Describe the defect and the fix, not a step-by-step guide to exploiting it.

Do not use candidates to advise anyone to disregard a legal obligation. In Slovakia, a
defective provision remains binding until the Constitutional Court rules otherwise
(see `docs/LEGAL_BACKGROUND.md`).
