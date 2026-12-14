# Batch A019 (analysis, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A019`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2012-0347.txt` | 347/2012: ktorou sa ustanovujú podrobnosti o návrhu na vydanie rozhodnutia o certifikácii a zoznam d | `results/analysis/2012-0347.json` |
| 2 | `2016-0236.txt` | 236/2016: ktorou sa ustanovujú štandardy kvality prenosu elektriny, distribúcie elektriny a dodávky  | `results/analysis/2016-0236.json` |
| 3 | `2022-0323.txt` | 323/2022: ktorou sa ustanovuje cenová regulácia výroby, distribúcie a dodávky pitnej vody verejným v | `results/analysis/2022-0323.json` |
