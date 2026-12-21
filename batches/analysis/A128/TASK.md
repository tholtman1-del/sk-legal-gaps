# Batch A128 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A128`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `1997-0257.txt` | 257/1997: ktorým sa určuje rozsah a podmienky ručenia štátu za záväzky štátnych peňažných ústavov | `results/analysis/1997-0257.json` |
| 2 | `2011-0498.txt` | 498/2011: ktorým sa ustanovujú podrobnosti o zverejňovaní zmlúv v Centrálnom registri zmlúv a náleži | `results/analysis/2011-0498.json` |
| 3 | `2009-0300.txt` | 300/2009: ktorou sa vykonáva zákon Národnej rady Slovenskej republiky č. 215/1995 Z. z. o geodézii a | `results/analysis/2009-0300.json` |
| 4 | `2004-0216.txt` | 216/2004: ktorým sa ustanovujú oblasti utajovaných skutočností | `results/analysis/2004-0216.json` |
| 5 | `1996-0258.txt` | 258/1996: ktorým sa vydáva Zoznam obcí a vojenských obvodov tvoriacich jednotlivé okresy | `results/analysis/1996-0258.json` |
| 6 | `1997-0180.txt` | 180/1997: o rozdelení niektorých obcí a o zmene nariadenia vlády Slovenskej republiky č. 258/1996 Z. | `results/analysis/1997-0180.json` |
| 7 | `1998-0071.txt` | 71/1998: o rozdelení niektorých obcí, o zmene názvu obce Maršová a o zmene a doplnení nariadenia vl | `results/analysis/1998-0071.json` |
| 8 | `1998-0403.txt` | 403/1998: o zmene názvu obce Starý Smokovec a o zmene nariadenia vlády Slovenskej republiky č. 258/1 | `results/analysis/1998-0403.json` |
| 9 | `1999-0167.txt` | 167/1999: o rozdelení niektorých obcí a o zmene a doplnení nariadenia vlády Slovenskej republiky č.  | `results/analysis/1999-0167.json` |
| 10 | `2000-0197.txt` | 197/2000: o rozdelení niektorých obcí, o zmene názvu niektorých obcí a o zmene a doplnení nariadenia | `results/analysis/2000-0197.json` |
