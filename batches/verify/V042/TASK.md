# Batch V042 (verify, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V042`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2004-0591.txt` | 591/2004: ktorou sa vyhlasuje prírodný zdroj podzemnej vody s označením vrt ST-1 s názvom Grácia v o | `results/verify/2004-0591.json` |
| 2 | `2005-0162.txt` | 162/2005: ktorou sa uznáva prírodný zdroj podzemnej vody s označením vrt ŠB-12 v meste Tornaľa za zd | `results/verify/2005-0162.json` |
| 3 | `2005-0239.txt` | 239/2005: ktorou sa uznáva prírodný zdroj podzemnej vody s označením vrt CC-1 s názvom Matúšov prame | `results/verify/2005-0239.json` |
| 4 | `2007-0525.txt` | 525/2007: o podrobnostiach o požiadavkách na telovýchovno-športové zariadenia | `results/verify/2007-0525.json` |
| 5 | `2007-0533.txt` | 533/2007: o podrobnostiach o požiadavkách na zariadenia spoločného stravovania | `results/verify/2007-0533.json` |
| 6 | `2007-0539.txt` | 539/2007: o podrobnostiach o limitných hodnotách optického žiarenia a požiadavkách na objektivizáciu | `results/verify/2007-0539.json` |
| 7 | `2007-0542.txt` | 542/2007: o podrobnostiach o ochrane zdravia pred fyzickou záťažou pri práci, psychickou pracovnou z | `results/verify/2007-0542.json` |
| 8 | `2007-0549.txt` | 549/2007: ktorou sa ustanovujú podrobnosti o prípustných hodnotách hluku, infrazvuku a vibrácií a o  | `results/verify/2007-0549.json` |
