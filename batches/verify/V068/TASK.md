# Batch V068 (verify, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V068`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2010-0350.txt` | 350/2010: o stavebnom a technickom poriadku dráh | `results/verify/2010-0350.json` |
