# Batch R003 (recheck, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R003`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2006-0487.txt` | 487/2006: o požiadavkách na sledovanie krvi, zložiek z krvi a transfúznych liekov, na formu a spôsob | `results/recheck/2006-0487.json` |
| 2 | `1994-0002.txt` | 2/1994: ktorou sa ustanovujú hygienické požiadavky na cudzorodé látky v požívatinách | `results/recheck/1994-0002.json` |
| 3 | `2002-0423.txt` | 423/2002: o odmene Notárskej komore Slovenskej republiky a o zmene a doplnení vyhlášky Ministerstva  | `results/recheck/2002-0423.json` |
| 4 | `1993-0031.txt` | 31/1993: o odmenách a náhradách notárov | `results/recheck/1993-0031.json` |
| 5 | `1997-0013.txt` | 13/1997: o spôsobe vykonávania kontroly dovážaných rastlín, rastlinných produktov alebo predmetov a | `results/recheck/1997-0013.json` |
| 6 | `1998-0367.txt` | 367/1998: ktorou sa ustanovujú podrobnosti o náležitostiach žiadostí o udelenie licencie na podnikan | `results/recheck/1998-0367.json` |
| 7 | `1999-0265.txt` | 265/1999: ktorou sa ustanovujú podrobnosti o podmienkach pripojenia, dodávok a merania plynu | `results/recheck/1999-0265.json` |
| 8 | `1998-0053.txt` | 53/1998: ktorou sa ustanovujú podrobnosti o odbornej príprave inšpektorov ochrany zvierat | `results/recheck/1998-0053.json` |
