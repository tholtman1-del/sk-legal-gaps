# Batch R051 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R051`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2012-0099.txt` | 99/2012: o hlbokozmrazených potravinách | `results/recheck/2012-0099.json` |
| 2 | `2014-0030.txt` | 30/2014: o požiadavkách na nápoje | `results/recheck/2014-0030.json` |
| 3 | `2026-0163.txt` | 163/2026: ktorou sa ustanovujú súvisiace údaje nahlasované prvonákupcom surového mlieka a štruktúra, | `results/recheck/2026-0163.json` |
| 4 | `2025-0330.txt` | 330/2025: ktorým sa ustanovuje národná tabuľka frekvenčného spektra | `results/recheck/2025-0330.json` |
| 5 | `2021-0294.txt` | 294/2021: ktorým sa vyhlasuje chránený areál Horný tok Chotčianky | `results/recheck/2021-0294.json` |
| 6 | `2000-0018.txt` | 18/2000: ktorou sa vyhlasujú ochranné pásma prírodných liečivých zdrojov v Číži | `results/recheck/2000-0018.json` |
| 7 | `2023-0328.txt` | 328/2023: o jednotnom systéme označovania a spôsobe jeho uplatňovania | `results/recheck/2023-0328.json` |
| 8 | `2021-0293.txt` | 293/2021: ktorým sa vyhlasuje chránený areál Horný tok Výravy | `results/recheck/2021-0293.json` |
| 9 | `2013-0044.txt` | 44/2013: ktorou sa ustanovujú podrobnosti o rozsahu skúšky, priebehu skúšky, činnosti a zložení skú | `results/recheck/2013-0044.json` |
| 10 | `2002-0653.txt` | 653/2002: o prevádzkovaní liehovarníckeho závodu na pestovateľské pálenie ovocia a o spôsobe použiti | `results/recheck/2002-0653.json` |
