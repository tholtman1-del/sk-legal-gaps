# Batch R016 (recheck, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R016`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2008-0585.txt` | 585/2008: ktorou sa ustanovujú podrobnosti o prevencii a kontrole prenosných ochorení | `results/recheck/2008-0585.json` |
| 2 | `2010-0419.txt` | 419/2010: ktorou sa ustanovujú podrobnosti o vyhotovovaní máp povodňového ohrozenia a máp povodňovéh | `results/recheck/2010-0419.json` |
| 3 | `2005-0110.txt` | 110/2005: ktorou sa vykonávajú niektoré ustanovenia zákona o ochrane druhov voľne žijúcich živočícho | `results/recheck/2005-0110.json` |
| 4 | `2002-0121.txt` | 121/2002: o požiarnej prevencii | `results/recheck/2002-0121.json` |
| 5 | `2007-0553.txt` | 553/2007: ktorou sa ustanovujú podrobnosti o požiadavkách na prevádzku zdravotníckych zariadení z hľ | `results/recheck/2007-0553.json` |
| 6 | `2004-0342.txt` | 342/2004: o požiadavkách na obchod s koňovitými zvieratami určenými na súťaženie a o ustanovení podm | `results/recheck/2004-0342.json` |
