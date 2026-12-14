# Batch A115 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A115`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2006-0052.txt` | 52/2006: o odbornej spôsobilosti | `results/analysis/2006-0052.json` |
| 2 | `2017-0114.txt` | 114/2017: ktorým sa ustanovujú štátnozamestnanecké miesta, na ktorých môže štátnu službu vykonávať l | `results/analysis/2017-0114.json` |
| 3 | `2017-0126.txt` | 126/2017: ktorou sa ustanovujú podrobnosti o vzdelávaní štátnych zamestnancov | `results/analysis/2017-0126.json` |
| 4 | `2017-0127.txt` | 127/2017: ktorou sa ustanovujú podrobnosti o výberových konaniach | `results/analysis/2017-0127.json` |
| 5 | `2017-0132.txt` | 132/2017: ktorou sa ustanovujú podrobnosti o obsadzovaní voľných štátnozamestnaneckých miest na súdo | `results/analysis/2017-0132.json` |
| 6 | `2019-0400.txt` | 400/2019: ktorou sa vydáva Etický kódex štátneho zamestnanca | `results/analysis/2019-0400.json` |
| 7 | `2022-0295.txt` | 295/2022: ktorým sa ustanovujú zvýšené platové tarify štátnych zamestnancov | `results/analysis/2022-0295.json` |
| 8 | `2024-0110.txt` | 110/2024: o systemizácii štátnozamestnaneckých miest | `results/analysis/2024-0110.json` |
| 9 | `2022-0296.txt` | 296/2022: ktorým sa ustanovujú zvýšené stupnice platových taríf zamestnancov pri výkone práce vo ver | `results/analysis/2022-0296.json` |
| 10 | `2007-0489.txt` | 489/2007: o sumách vianočného príspevku v roku 2007 | `results/analysis/2007-0489.json` |
