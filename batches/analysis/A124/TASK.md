# Batch A124 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A124`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2002-0599.txt` | 599/2002: o náhradách za výkon funkcie prísediaceho | `results/analysis/2002-0599.json` |
| 2 | `2008-0570.txt` | 570/2008: ktorou sa ustanovujú podmienky a rozsah náhrady zvýšených výdavkov sudcu pri dočasnom prid | `results/analysis/2008-0570.json` |
| 3 | `2019-0293.txt` | 293/2019: ktorou sa ustanovujú podmienky a rozsah náhrady zvýšených výdavkov hosťujúceho sudcu | `results/analysis/2019-0293.json` |
| 4 | `2021-0041.txt` | 41/2021: o odbornej justičnej stáži | `results/analysis/2021-0041.json` |
| 5 | `2022-0307.txt` | 307/2022: ktorou sa ustanovujú podrobnosti o výberovom konaní na funkciu sudcu | `results/analysis/2022-0307.json` |
| 6 | `2011-0525.txt` | 525/2011: o štandardoch pre elektronické informačné systémy na správu registratúry | `results/analysis/2011-0525.json` |
| 7 | `2011-0337.txt` | 337/2011: o odmene mediátora za výkon mediácie v súvislosti s poskytovaním právnej pomoci osobám v m | `results/analysis/2011-0337.json` |
| 8 | `2021-0433.txt` | 433/2021: o odmene prísediaceho disciplinárneho senátu | `results/analysis/2021-0433.json` |
| 9 | `2021-0434.txt` | 434/2021: ktorou sa ustanovuje paušálna suma trov disciplinárneho konania | `results/analysis/2021-0434.json` |
| 10 | `2026-0127.txt` | 127/2026: ktorým sa zrušuje nariadenie vlády Slovenskej republiky č. 7/2023 Z. z. o výške pracovnej  | `results/analysis/2026-0127.json` |
