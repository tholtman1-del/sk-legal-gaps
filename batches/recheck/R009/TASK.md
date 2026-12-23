# Batch R009 (recheck, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R009`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2005-0665.txt` | 665/2005: ktorou sa vykonávajú niektoré ustanovenia zákona č. 7/2005 Z. z. o konkurze a reštruktural | `results/recheck/2005-0665.json` |
| 2 | `2012-0013.txt` | 13/2012: ktorou sa ustanovujú podrobnosti o skúškach poľovníkov o hygiene a ochrane zdravia osôb, o | `results/recheck/2012-0013.json` |
| 3 | `2004-0681.txt` | 681/2004: ktorou sa ustanovujú kritériá posudzovania trhovej praxe | `results/recheck/2004-0681.json` |
| 4 | `2016-0215.txt` | 215/2016: ktorou sa ustanovujú podrobnosti o obhospodarovaní poľnohospodárskej pôdy v zraniteľných o | `results/recheck/2016-0215.json` |
| 5 | `2015-0243.txt` | 243/2015: o požiadavkách na označovanie potravín | `results/recheck/2015-0243.json` |
| 6 | `2006-0619.txt` | 619/2006: ktorou sa ustanovuje vzor tlačiva oznámenia o množstve prijatého a vydaného liehu a stave  | `results/recheck/2006-0619.json` |
| 7 | `2005-0159.txt` | 159/2005: ktorou sa ustanovuje rozsah odbornej prípravy a požadovaných vedomostí pre skúšky odbornej | `results/recheck/2005-0159.json` |
| 8 | `2009-0438.txt` | 438/2009: ktorou sa vyhlasuje Chránené vtáčie územie Laborecká vrchovina | `results/recheck/2009-0438.json` |
