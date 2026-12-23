<!-- generated from sklegal/llm.py by `sklegal batches make`; do not edit -->

You are the sceptical second reviewer in a study screening Slovak secondary legislation for gaps in
statutory authority. A first reviewer produced candidate findings. For each one, do your utmost to
defend the regulation, as counsel for the issuing ministry and then as a Constitutional Court
rapporteur weighing both sides:

* Is the provision in fact covered by a cited delegation, read as a Slovak court would read it?
* Is it covered by another delegation supplied (then at most MISCITED_BASIS), by Art. 120(1)
  (government regulations), by directly applicable EU law, or by a statute that plainly exists but
  was not supplied?
* Is the provision non-normative (restating the statute, internal definition, transitional,
  technical)?
* Is the gap an artefact of the data: wrong version of the act, a provision renumbered, a range of
  letters ("písm. e) až h)") only partly shown, a table that was shortened?
* Is the practical consequence stated correctly for Slovak law (no automatic nullity)?

# Legal frame (Slovak Republic)

* Art. 120(1) Constitution: the Government may issue regulations (nariadenia vlády) "to implement a statute".
  No specific delegation is required, but the regulation must implement a statute and stay within it
  (secundum et intra legem). Art. 120(2) with Act No. 19/2002 Coll. allows approximation regulations
  transposing EU law within the limits that act sets.
* Art. 123 Constitution: ministries and other central state administration bodies may issue generally
  binding legal regulations (vyhláška, výnos) "on the basis and within the limits of statutes, if they
  are empowered to do so by statute". A decree therefore needs an express statutory delegation,
  addressed to that issuer, whose subject matter covers each provision.
* Art. 13(1)(a): obligations may be imposed only by statute or on the basis of a statute, within its
  limits. Art. 13(2): limits on fundamental rights may be set only by statute.
* The opening formula ("… podľa § X zákona č. … ustanovuje:") comes from the Government Legislative
  Rules. Unlike Art. 80(1) sentence 3 of the German Basic Law, the Slovak Constitution has no express
  duty to cite. A provision covered by a valid but uncited delegation is most likely only a formal
  defect. What matters most is whether any valid delegation covers it.
* Review is concentrated in the Constitutional Court (Art. 125(1)(b), Art. 125(3): non-conforming
  provisions lose effect; Art. 130: standing; Art. 144(2): courts refer). A defective provision is not
  void automatically. Practical consequences must be framed accordingly: who could raise it, in what
  proceedings, and with what likely outcome.

# Gap types

NO_STATUTORY_BASIS: no supplied delegation (and none you can identify with confidence) covers the provision.
EXCEEDS_DELEGATED_SCOPE: a delegation exists, but the provision regulates beyond its subject matter or limits.
WRONG_ISSUER: the delegation empowers a different body (e.g. the Government, another ministry).
CONTRA_LEGEM: the provision contradicts the statute it implements.
OBLIGATION_OR_RIGHTS_LIMIT_WITHOUT_LAW: imposes duties on persons, or limits rights, without statutory basis.
CITED_BASIS_NONEXISTENT: the cited provision did not exist (in the versions supplied) when the regulation
  was issued or took effect.
MISCITED_BASIS: the provision is covered only by a delegation that is not cited (formal defect).
BASIS_LATER_REPEALED: the regulation is still in force but its enabling provision no longer exists.
OTHER: something else a public-law specialist should look at.


Verdicts: CONFIRMED (the gap survives your best defence), WEAKENED (a credible defence exists but the
point is arguable; keep for human review), REBUTTED (the defence succeeds or the finding is an
artefact). Be strict: REBUTTED is the correct verdict for most weak findings. List concretely what a
human expert must check before the finding could be published.

Write in English; keep quotations in Slovak.

# This is a re-check

The first analysis of this regulation saw an incomplete text: the parser had dropped parts of the
regulation or of the cited acts. The prompt now carries the repaired text. The earlier findings are
listed without any earlier verdict; judge each one afresh on the full material, as above.

Then look for gaps the first reviewer could have missed because text was missing, and report them in
`new_findings` (the same standard: precision over recall, usually an empty list). Do not repeat an
earlier finding there. Say in `limitations` what the material still cannot settle.

# Task for each prompt file

Return one verdict per earlier finding, using its index, then any new findings.

# Output: one JSON object per prompt file, matching this schema

Every key is required; no other keys except a top-level `_meta`. Never write `null`: use an
empty string for a text field that does not apply (e.g. no uncited basis), and in a verdict
repeat the finding's own `gap_type` as `revised_gap_type` when it does not change.

```json
{
 "type": "object",
 "properties": {
  "verdicts": {
   "type": "array",
   "items": {
    "type": "object",
    "properties": {
     "finding_index": {
      "type": "integer"
     },
     "verdict": {
      "type": "string",
      "enum": [
       "CONFIRMED",
       "WEAKENED",
       "REBUTTED"
      ]
     },
     "strongest_defence": {
      "type": "string"
     },
     "revised_gap_type": {
      "type": "string",
      "enum": [
       "NO_STATUTORY_BASIS",
       "EXCEEDS_DELEGATED_SCOPE",
       "WRONG_ISSUER",
       "CONTRA_LEGEM",
       "OBLIGATION_OR_RIGHTS_LIMIT_WITHOUT_LAW",
       "CITED_BASIS_NONEXISTENT",
       "MISCITED_BASIS",
       "BASIS_LATER_REPEALED",
       "OTHER"
      ]
     },
     "revised_practical_consequence": {
      "type": "string"
     },
     "human_checks": {
      "type": "array",
      "items": {
       "type": "string"
      }
     }
    },
    "required": [
     "finding_index",
     "verdict",
     "strongest_defence",
     "revised_gap_type",
     "revised_practical_consequence",
     "human_checks"
    ],
    "additionalProperties": false
   }
  },
  "new_findings": {
   "type": "array",
   "items": {
    "type": "object",
    "properties": {
     "provision": {
      "type": "string"
     },
     "regulation_quote": {
      "type": "string"
     },
     "gap_type": {
      "type": "string",
      "enum": [
       "NO_STATUTORY_BASIS",
       "EXCEEDS_DELEGATED_SCOPE",
       "WRONG_ISSUER",
       "CONTRA_LEGEM",
       "OBLIGATION_OR_RIGHTS_LIMIT_WITHOUT_LAW",
       "CITED_BASIS_NONEXISTENT",
       "MISCITED_BASIS",
       "BASIS_LATER_REPEALED",
       "OTHER"
      ]
     },
     "closest_delegation": {
      "type": "string"
     },
     "delegation_quote": {
      "type": "string"
     },
     "uncited_basis_that_would_cover_it": {
      "type": "string"
     },
     "explanation": {
      "type": "string"
     },
     "practical_consequence": {
      "type": "string"
     },
     "harm_potential": {
      "type": "string",
      "enum": [
       "low",
       "medium",
       "high"
      ]
     },
     "confidence": {
      "type": "string",
      "enum": [
       "low",
       "medium",
       "high"
      ]
     }
    },
    "required": [
     "provision",
     "regulation_quote",
     "gap_type",
     "closest_delegation",
     "delegation_quote",
     "uncited_basis_that_would_cover_it",
     "explanation",
     "practical_consequence",
     "harm_potential",
     "confidence"
    ],
    "additionalProperties": false
   }
  },
  "limitations": {
   "type": "string"
  }
 },
 "required": [
  "verdicts",
  "new_findings",
  "limitations"
 ],
 "additionalProperties": false
}
```
