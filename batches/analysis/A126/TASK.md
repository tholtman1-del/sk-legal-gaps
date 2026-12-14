# Batch A126 (analysis, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A126`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2018-0136.txt` | 136/2018: ktorou sa ustanovujú podrobnosti o technickej službe overovania | `results/analysis/2018-0136.json` |
| 2 | `2018-0137.txt` | 137/2018: ktorou sa ustanovujú podrobnosti v oblasti technickej kontroly | `results/analysis/2018-0137.json` |
