# Batch R035 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R035`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2012-0277.txt` | 277/2012: ktorou sa ustanovujú štandardy kvality dodávky tepla | `results/recheck/2012-0277.json` |
| 2 | `2010-0325.txt` | 325/2010: ktorou sa ustanovujú podrobnosti rokovania komisie a postup komisie pri vyhodnocovaní návr | `results/recheck/2010-0325.json` |
| 3 | `2003-0293.txt` | 293/2003: o veterinárnej kontrole pri výmenách živých zvierat a produktov živočíšneho pôvodu s člens | `results/recheck/2003-0293.json` |
| 4 | `2000-0024.txt` | 24/2000: ktorou sa vyhlasujú ochranné pásma prírodných liečivých zdrojov vo Vyšných Ružbachoch | `results/recheck/2000-0024.json` |
| 5 | `2008-0107.txt` | 107/2008: o úhrade za vykonanie štátnych veterinárnych činností súkromnými veterinárnymi lekármi | `results/recheck/2008-0107.json` |
| 6 | `2002-0112.txt` | 112/2002: ktorou sa vyhlasuje zdroj podzemnej vody v meste Vysoké Tatry, v katastrálnom území Starý  | `results/recheck/2002-0112.json` |
| 7 | `2006-0441.txt` | 441/2006: ktorou sa ustanovujú podrobnosti o skúške odbornej spôsobilosti na vyhotovenie lesného hos | `results/recheck/2006-0441.json` |
| 8 | `2000-0124.txt` | 124/2000: ktorou sa ustanovujú zásady požiarnej bezpečnosti pri činnostiach s horľavými plynmi a hor | `results/recheck/2000-0124.json` |
| 9 | `2007-0365.txt` | 365/2007: ktorou sa ustanovujú podrobnosti o vykonávaní odrodových skúšok pestovaných rastlín | `results/recheck/2007-0365.json` |
| 10 | `2011-0485.txt` | 485/2011: ktorou sa ustanovujú podrobnosti o prípravkoch na ochranu rastlín | `results/recheck/2011-0485.json` |
