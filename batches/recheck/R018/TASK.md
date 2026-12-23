# Batch R018 (recheck, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R018`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2008-0259.txt` | 259/2008: o podrobnostiach o požiadavkách na vnútorné prostredie budov a o minimálnych požiadavkách  | `results/recheck/2008-0259.json` |
| 2 | `1993-0208.txt` | 208/1993: o požiadavkách na kvalifikáciu a o overovaní odbornej spôsobilosti pracovníkov pri banskej | `results/recheck/1993-0208.json` |
| 3 | `2007-0401.txt` | 401/2007: o technických podmienkach a požiadavkách na protipožiarnu bezpečnosť pri inštalácii a prev | `results/recheck/2007-0401.json` |
| 4 | `2022-0327.txt` | 327/2022: o niektorých opatreniach v súvislosti so štátnou podporou nájomného bývania | `results/recheck/2022-0327.json` |
| 5 | `2011-0385.txt` | 385/2011: ktorou sa vykonávajú niektoré ustanovenia zákona č. 179/2011 Z. z. o hospodárskej mobilizá | `results/recheck/2011-0385.json` |
| 6 | `2003-0397.txt` | 397/2003: ktorou sa ustanovujú podrobnosti o meraní množstva vody dodanej verejným vodovodom a množs | `results/recheck/2003-0397.json` |
