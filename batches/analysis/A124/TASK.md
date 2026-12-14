# Batch A124 (analysis, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A124`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2018-0132.txt` | 132/2018: ktorou sa ustanovujú podrobnosti o technických požiadavkách na niektoré vozidlá, systémy,  | `results/analysis/2018-0132.json` |
| 2 | `2018-0133.txt` | 133/2018: ktorou sa ustanovujú podrobnosti o dokladoch vozidla | `results/analysis/2018-0133.json` |
