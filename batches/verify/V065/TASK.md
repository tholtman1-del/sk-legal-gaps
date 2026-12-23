# Batch V065 (verify, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V065`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2018-0138.txt` | 138/2018: ktorou sa ustanovujú podrobnosti v oblasti emisnej kontroly | `results/verify/2018-0138.json` |
