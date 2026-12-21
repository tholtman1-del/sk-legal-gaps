# Batch A125 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A125`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2008-0001.txt` | 1/2008: ktorou sa vykonáva zákon č. 517/2007 Z. z. o úžitkových vzoroch a o zmene a doplnení niekt | `results/analysis/2008-0001.json` |
| 2 | `2011-0430.txt` | 430/2011: o požiadavkách na jadrovú bezpečnosť | `results/analysis/2011-0430.json` |
| 3 | `2004-0655.txt` | 655/2004: o odmenách a náhradách advokátov za poskytovanie právnych služieb | `results/analysis/2004-0655.json` |
| 4 | `2021-0024.txt` | 24/2021: o vykonávaní pojednávaní, hlavných pojednávaní a verejných zasadnutí v čase mimoriadnej si | `results/analysis/2021-0024.json` |
| 5 | `2005-0118.txt` | 118/2005: o náležitostiach rozvrhu práce | `results/analysis/2005-0118.json` |
| 6 | `2005-0119.txt` | 119/2005: o vnútornej revízii súdu | `results/analysis/2005-0119.json` |
| 7 | `2005-0120.txt` | 120/2005: ktorou sa ustanovujú podrobnosti o používaní úradného odevu sudcami, prokurátormi a advoká | `results/analysis/2005-0120.json` |
| 8 | `2011-0149.txt` | 149/2011: o pravidlách určovania počtu miest sudcov, zamestnancov súdov, voľných miest sudcov a rozd | `results/analysis/2011-0149.json` |
| 9 | `2011-0475.txt` | 475/2011: ktorou sa ustanovujú podrobnosti o výberovom konaní na funkciu predsedu súdu | `results/analysis/2011-0475.json` |
| 10 | `2011-0482.txt` | 482/2011: o zverejňovaní súdnych rozhodnutí | `results/analysis/2011-0482.json` |
