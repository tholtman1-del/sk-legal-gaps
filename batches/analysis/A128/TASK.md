# Batch A128 (analysis, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A128`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2018-0139.txt` | 139/2018: ktorou sa ustanovujú podrobnosti v oblasti kontroly originality | `results/analysis/2018-0139.json` |
| 2 | `2018-0140.txt` | 140/2018: ktorou sa ustanovujú podrobnosti v oblasti montáže plynových zariadení | `results/analysis/2018-0140.json` |
