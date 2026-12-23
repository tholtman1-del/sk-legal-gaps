# Batch R054 (recheck, 7 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R054`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2003-0396.txt` | 396/2003: o Chránenej krajinnej oblasti Biele Karpaty | `results/recheck/2003-0396.json` |
| 2 | `2013-0137.txt` | 137/2013: ktorou sa ustanovuje zriadenie a činnosť komisie, rozsah skúšky, priebeh skúšky a vzor osv | `results/recheck/2013-0137.json` |
| 3 | `2007-0554.txt` | 554/2007: o podrobnostiach o požiadavkách na zariadenia starostlivosti o ľudské telo | `results/recheck/2007-0554.json` |
| 4 | `2012-0309.txt` | 309/2012: o požiadavkách na vodu určenú na kúpanie | `results/recheck/2012-0309.json` |
| 5 | `2005-0101.txt` | 101/2005: ktorou sa ustanovujú podrobnosti o výkone vodnej stráže | `results/recheck/2005-0101.json` |
| 6 | `2010-0320.txt` | 320/2010: ktorým sa upravujú činnosti testovacích pracovísk a činnosti inšpektorov vykonávajúcich in | `results/recheck/2010-0320.json` |
| 7 | `2015-0327.txt` | 327/2015: o výpočte a plnení cieľov energetickej efektívnosti | `results/recheck/2015-0327.json` |
