# Batch A125 (analysis, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A125`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2018-0134.txt` | 134/2018: ktorou sa ustanovujú podrobnosti o prevádzke vozidiel v cestnej premávke | `results/analysis/2018-0134.json` |
| 2 | `2018-0135.txt` | 135/2018: ktorou sa ustanovujú podrobnosti o cestnej technickej kontrole | `results/analysis/2018-0135.json` |
