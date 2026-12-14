# Batch A100 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A100`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2004-0491.txt` | 491/2004: o odmenách, náhradách výdavkov a náhradách za stratu času pre znalcov, tlmočníkov a prekla | `results/analysis/2004-0491.json` |
| 2 | `2004-0492.txt` | 492/2004: o stanovení všeobecnej hodnoty majetku | `results/analysis/2004-0492.json` |
| 3 | `2002-0599.txt` | 599/2002: o náhradách za výkon funkcie prísediaceho | `results/analysis/2002-0599.json` |
| 4 | `2008-0570.txt` | 570/2008: ktorou sa ustanovujú podmienky a rozsah náhrady zvýšených výdavkov sudcu pri dočasnom prid | `results/analysis/2008-0570.json` |
| 5 | `2019-0293.txt` | 293/2019: ktorou sa ustanovujú podmienky a rozsah náhrady zvýšených výdavkov hosťujúceho sudcu | `results/analysis/2019-0293.json` |
| 6 | `2021-0041.txt` | 41/2021: o odbornej justičnej stáži | `results/analysis/2021-0041.json` |
| 7 | `2022-0307.txt` | 307/2022: ktorou sa ustanovujú podrobnosti o výberovom konaní na funkciu sudcu | `results/analysis/2022-0307.json` |
| 8 | `2011-0525.txt` | 525/2011: o štandardoch pre elektronické informačné systémy na správu registratúry | `results/analysis/2011-0525.json` |
| 9 | `2011-0337.txt` | 337/2011: o odmene mediátora za výkon mediácie v súvislosti s poskytovaním právnej pomoci osobám v m | `results/analysis/2011-0337.json` |
| 10 | `2021-0433.txt` | 433/2021: o odmene prísediaceho disciplinárneho senátu | `results/analysis/2021-0433.json` |
