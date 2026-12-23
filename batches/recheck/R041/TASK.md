# Batch R041 (recheck, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R041`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2016-0236.txt` | 236/2016: ktorou sa ustanovujú štandardy kvality prenosu elektriny, distribúcie elektriny a dodávky  | `results/recheck/2016-0236.json` |
| 2 | `2013-0342.txt` | 342/2013: ktorou sa ustanovujú podrobnosti o registrácii hydiny a bežcov | `results/recheck/2013-0342.json` |
| 3 | `2011-0004.txt` | 4/2011: ktorou sa vyhlasuje Chránené vtáčie územie Tatry | `results/recheck/2011-0004.json` |
| 4 | `2004-0055.txt` | 55/2004: ktorou sa ustanovujú náležitosti prevádzkových poriadkov verejných vodovodov a verejných k | `results/recheck/2004-0055.json` |
| 5 | `2019-0350.txt` | 350/2019: ktorou sa ustanovujú podrobnosti o použití zvieraťa na účely verejného vystúpenia alebo vý | `results/recheck/2019-0350.json` |
| 6 | `2003-0295.txt` | 295/2003: o zootechnických a genealogických požiadavkách na obchodovanie s koňovitými zvieratami, ic | `results/recheck/2003-0295.json` |
| 7 | `2007-0364.txt` | 364/2007: o vykonávaní uznávania a skúšania množiteľského materiálu pestovaných rastlín | `results/recheck/2007-0364.json` |
| 8 | `2015-0070.txt` | 70/2015: o sprístupňovaní pyrotechnických výrobkov na trhu | `results/recheck/2015-0070.json` |
