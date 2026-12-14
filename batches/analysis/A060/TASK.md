# Batch A060 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A060`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2017-0232.txt` | 232/2017: o požiadavkách na extrakčné rozpúšťadlá | `results/analysis/2017-0232.json` |
| 2 | `2018-0082.txt` | 82/2018: o mrazených potravinách a mrazených výrobkoch | `results/analysis/2018-0082.json` |
| 3 | `2026-0213.txt` | 213/2026: o niektorých výrobkoch z mlieka | `results/analysis/2026-0213.json` |
| 4 | `2018-0173.txt` | 173/2018: o zákonných meracích jednotkách | `results/analysis/2018-0173.json` |
| 5 | `2018-0188.txt` | 188/2018: o spotrebiteľskom balení, o fľaši ako odmernej nádobe, o požiadavkách na kontrolu množstva | `results/analysis/2018-0188.json` |
| 6 | `2019-0161.txt` | 161/2019: o meradlách a metrologickej kontrole | `results/analysis/2019-0161.json` |
| 7 | `2011-0385.txt` | 385/2011: ktorou sa vykonávajú niektoré ustanovenia zákona č. 179/2011 Z. z. o hospodárskej mobilizá | `results/analysis/2011-0385.json` |
| 8 | `2011-0473.txt` | 473/2011: ktorou sa ustanovujú podrobnosti o predaji životne dôležitých výrobkov alebo životne dôlež | `results/analysis/2011-0473.json` |
| 9 | `2024-0281.txt` | 281/2024: o regulácii cien nájmu bytov vo verejnom sektore | `results/analysis/2024-0281.json` |
| 10 | `2025-0015.txt` | 15/2025: o oznamovaní cenových informácií o vybraných tovaroch | `results/analysis/2025-0015.json` |
