# Batch R027 (recheck, 7 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R027`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2022-0436.txt` | 436/2022: ktorým sa ustanovujú pravidlá poskytovania podpory v poľnohospodárstve formou priamych pla | `results/recheck/2022-0436.json` |
| 2 | `2003-0296.txt` | 296/2003: o požiadavkách na zdravie zvierat pri premiestňovaní spermy domácich ošípaných, pri jej vý | `results/recheck/2003-0296.json` |
| 3 | `2003-0276.txt` | 276/2003: o opatreniach na tlmenie klasického moru ošípaných | `results/recheck/2003-0276.json` |
| 4 | `2005-0038.txt` | 38/2005: o určení hodnoty pozemkov a porastov na nich na účely pozemkových úprav | `results/recheck/2005-0038.json` |
| 5 | `2005-0047.txt` | 47/2005: o požiadavkách na zdravie zvierat pri premiestňovaní oviec a kôz a pri obchode s členskými | `results/recheck/2005-0047.json` |
| 6 | `2003-0292.txt` | 292/2003: o podrobnostiach veterinárnych kontrol pri výmenách produktov živočíšneho pôvodu s členský | `results/recheck/2003-0292.json` |
| 7 | `2003-0313.txt` | 313/2003: o požiadavkách na zdravie zvierat pri premiestňovaní, obchode s členskými štátmi a dovoze  | `results/recheck/2003-0313.json` |
