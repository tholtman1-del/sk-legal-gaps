# Batch A101 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A101`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2020-0002.txt` | 2/2020: ktorou sa ustanovujú ochranné pásma prírodných liečivých zdrojov v Bardejove a druhy zakáz | `results/analysis/2020-0002.json` |
| 2 | `2020-0041.txt` | 41/2020: ktorou sa ustanovujú ochranné pásma prírodných liečivých zdrojov v Piešťanoch a druhy zaká | `results/analysis/2020-0041.json` |
| 3 | `2022-0079.txt` | 79/2022: ktorou sa ustanovujú ochranné pásma prírodných liečivých zdrojov a prírodných minerálnych  | `results/analysis/2022-0079.json` |
| 4 | `2023-0077.txt` | 77/2023: ktorou sa ustanovujú ochranné pásma prírodných minerálnych zdrojov v Baldovciach a druhy z | `results/analysis/2023-0077.json` |
| 5 | `2023-0141.txt` | 141/2023: ktorou sa ustanovujú ochranné pásma prírodných minerálnych zdrojov v Lipovciach a druhy za | `results/analysis/2023-0141.json` |
| 6 | `2023-0452.txt` | 452/2023: ktorou sa ustanovujú ochranné pásma prírodného liečivého zdroja v Čilistove a druhy zakáza | `results/analysis/2023-0452.json` |
| 7 | `2025-0040.txt` | 40/2025: ktorou sa zrušuje vyhláška Ministerstva zdravotníctva Slovenskej republiky č. 35/2025 Z. z | `results/analysis/2025-0040.json` |
| 8 | `2023-0531.txt` | 531/2023: o kategorizácii ústavnej zdravotnej starostlivosti | `results/analysis/2023-0531.json` |
| 9 | `2025-0139.txt` | 139/2025: ktorou sa ustanovujú podrobnosti o podmienkach pre tvorbu siete kategorizovaných nemocníc  | `results/analysis/2025-0139.json` |
| 10 | `2017-0035.txt` | 35/2017: o poskytovaní podpory v sektore mlieka a bravčového mäsa | `results/analysis/2017-0035.json` |
