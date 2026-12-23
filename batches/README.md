# Session batches

The model stages of the pipeline (`analyze`, then `verify`) are split into batches that a Claude Code
session can do by hand, with no API key and no `data/` folder. Each batch folder holds one prompt
file per regulation (`<year>-<number>.txt`, the exact text the API pipeline would send) and a
`TASK.md` checklist. `manifest.json` lists every batch with its size.

## Protocol for a session working on batch `<ID>`

1. Read `batches/ANALYST.md` (for `A…` batches) or `batches/VERIFIER.md` (for `V…` batches) once.
   For `R…` (re-check) batches it is `batches/RECHECKER.md`. It is the system prompt of that stage
   and ends with the JSON schema of the answer.
   `C…` batches verify the findings a re-check added: follow `batches/VERIFIER.md`.
2. Open `batches/<stage>/<ID>/TASK.md`. For each prompt file, in order:
   * skip it if `results/<stage>/<same name>.json` already exists;
   * read the whole prompt file and do the work it describes, using only the material supplied
     (no web search: a missing statute goes into `limitations`, as in the API pipeline);
   * write the answer as one JSON object to `results/<stage>/<same name>.json`, with an extra
     top-level key `"_meta": {"mode": "session", "batch": "<ID>"}`;
   * write each file before starting the next, so the work survives context compaction.
3. Run `python3 -m sklegal.batches check <ID>` (standard library only). Fix every reported error.
4. Commit only the result files of this batch (`git add results/<stage>/`) with the message
   `<stage> batch <ID>`, and push to the branch the session was given. Do not edit prompts, code or
   other batches' results.

Precision matters far more than recall: most regulations have no gap, and an empty `findings` list
is the expected answer for them. A verifier session should not be the session that wrote the
analysis it checks.

## For the maintainer

* `sklegal batches make analysis` creates analysis batches for regulations in force that have no
  result yet (`--include-repealed`, `--include-amendments` to widen; `--max-chars`, `--max-items` to
  resize). Lint-flagged regulations come first, in their own batches; the rest are grouped by area
  and cited act, so a batch keeps returning to the same statutes.
* After results are merged: `sklegal batches import` copies valid results into `data/`, then
  `sklegal batches make verify` creates verifier batches for analyses with findings, and
  `sklegal report` writes `reports/candidates.md`.
* `sklegal batches status` shows which batches are done.
