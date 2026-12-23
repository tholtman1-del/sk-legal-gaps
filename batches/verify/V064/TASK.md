# Batch V064 (verify, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V064`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2018-0137.txt` | 137/2018: ktorou sa ustanovujú podrobnosti v oblasti technickej kontroly | `results/verify/2018-0137.json` |
