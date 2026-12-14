# Batch A132 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A132`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2012-0135.txt` | 135/2012: ktorou sa ustanovujú podrobnosti o odbornej príprave, o odbornej skúške a o výkone činnost | `results/analysis/2012-0135.json` |
| 2 | `2011-0326.txt` | 326/2011: ktorou sa ustanovuje vzor predbežnej žiadosti o poskytnutie bytovej náhrady, vzor žiadosti | `results/analysis/2011-0326.json` |
| 3 | `2016-0044.txt` | 44/2016: ktorou sa vykonáva zákon č. 280/2006 Z. z. o povinnej základnej kvalifikácii a pravidelnom | `results/analysis/2016-0044.json` |
| 4 | `2024-0269.txt` | 269/2024: ktorou sa vykonávajú niektoré ustanovenia zákona o verejnej osobnej doprave | `results/analysis/2024-0269.json` |
| 5 | `2025-0003.txt` | 3/2025: o regulácii cestovného v železničnej doprave a o podrobnostiach o postupe pri regulácii ce | `results/analysis/2025-0003.json` |
| 6 | `2001-0022.txt` | 22/2001: ktorou sa ustanovujú podrobnosti o zaradení vodných ciest a ich jednotlivých úsekov do prí | `results/analysis/2001-0022.json` |
| 7 | `2001-0059.txt` | 59/2001: ktorou sa ustanovujú podrobnosti o ciachovaní plavidla | `results/analysis/2001-0059.json` |
| 8 | `2001-0123.txt` | 123/2001: ktorou sa ustanovujú podrobnosti o obsahu, rozsahu a priebehu skúšky a o forme osvedčenia  | `results/analysis/2001-0123.json` |
| 9 | `2014-0080.txt` | 80/2014: ktorou sa ustanovujú podrobnosti o školení a skúške bezpečnostného poradcu a odborníka na  | `results/analysis/2014-0080.json` |
| 10 | `2021-0381.txt` | 381/2021: ktorou sa ustanovujú podrobnosti o kvalifikačných predpokladoch člena posádky plavidla vyk | `results/analysis/2021-0381.json` |
