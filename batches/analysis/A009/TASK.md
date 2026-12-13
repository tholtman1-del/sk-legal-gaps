# Batch A009 (analysis, 30 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A009`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2020-0037.txt` | 37/2020: ktorou sa ustanovuje zoznam vybraných potravín | `results/analysis/2020-0037.json` |
| 2 | `1993-0175.txt` | 175/1993: o finančnom hospodárení štátnych podnikov | `results/analysis/1993-0175.json` |
| 3 | `1999-0044.txt` | 44/1999: ktorou sa vykonáva zákon o zákaze chemických zbraní a o zmene a doplnení niektorých zákono | `results/analysis/1999-0044.json` |
| 4 | `2005-0501.txt` | 501/2005: o liekovej knižke pacienta | `results/analysis/2005-0501.json` |
| 5 | `2005-0507.txt` | 507/2005: ktorou sa upravujú podrobnosti o povoľovaní terapeutického použitia hromadne vyrábaných li | `results/analysis/2005-0507.json` |
| 6 | `2011-0543.txt` | 543/2011: ktorou sa vykonávajú podrobnosti o náležitostiach písomného príkazu na určenie subjektu ho | `results/analysis/2011-0543.json` |
| 7 | `2018-0381.txt` | 381/2018: ktorou sa vykonáva zákon č. 216/2018 Z. z. o rybárstve a o doplnení zákona č. 455/1991 Zb. | `results/analysis/2018-0381.json` |
| 8 | `2019-0031.txt` | 31/2019: ktorou sa ustanovujú podrobnosti o štruktúre a rozsahu oprávnených nákladov, pravidlá tvor | `results/analysis/2019-0031.json` |
| 9 | `2013-0044.txt` | 44/2013: ktorou sa ustanovujú podrobnosti o rozsahu skúšky, priebehu skúšky, činnosti a zložení skú | `results/analysis/2013-0044.json` |
| 10 | `2013-0226.txt` | 226/2013: ktorou sa ustanovujú podrobnosti o rozsahu aktualizačnej odbornej prípravy | `results/analysis/2013-0226.json` |
| 11 | `2005-0380.txt` | 380/2005: ktorou sa ustanovuje rozsah, forma a termín podávania hlásení prevádzkovateľov o medzináro | `results/analysis/2005-0380.json` |
| 12 | `2016-0132.txt` | 132/2016: ktorou sa ustanovujú podrobnosti o postupe certifikácie systémov na uskutočnenie elektroni | `results/analysis/2016-0132.json` |
| 13 | `2016-0155.txt` | 155/2016: ktorou sa ustanovujú podrobnosti o jednotnom európskom dokumente a jeho obsahu | `results/analysis/2016-0155.json` |
| 14 | `2016-0157.txt` | 157/2016: ktorou sa ustanovujú podrobnosti o druhoch súťaží návrhov v oblasti architektúry, územného | `results/analysis/2016-0157.json` |
| 15 | `2019-0041.txt` | 41/2019: ktorou sa ustanovujú podrobnosti o technických a funkčných požiadavkách pre nástroje a zar | `results/analysis/2019-0041.json` |
| 16 | `2022-0073.txt` | 73/2022: ktorou sa ustanovujú obsahové náležitosti dotazníka na zápis do zoznamu elektronických pro | `results/analysis/2022-0073.json` |
| 17 | `1997-0312.txt` | 312/1997: o úprave náhrady za stratu na zárobku po skončení pracovnej neschopnosti alebo pri invalid | `results/analysis/1997-0312.json` |
| 18 | `1999-0220.txt` | 220/1999: o úprave náhrady za stratu na zárobku po skončení pracovnej neschopnosti alebo pri invalid | `results/analysis/1999-0220.json` |
| 19 | `2000-0277.txt` | 277/2000: o úprave náhrady za stratu na zárobku po skončení pracovnej neschopnosti alebo pri invalid | `results/analysis/2000-0277.json` |
| 20 | `2001-0310.txt` | 310/2001: o úprave náhrady za stratu na zárobku po skončení pracovnej neschopnosti alebo pri invalid | `results/analysis/2001-0310.json` |
| 21 | `2003-0268.txt` | 268/2003: o úprave náhrady za stratu na zárobku po skončení pracovnej neschopnosti alebo pri invalid | `results/analysis/2003-0268.json` |
| 22 | `1997-0196.txt` | 196/1997: ktorou sa zrušuje vyhláška Ministerstva hospodárstva Slovenskej republiky č. 122/1997 Z. z | `results/analysis/1997-0196.json` |
| 23 | `2000-0352.txt` | 352/2000: ktorou sa zrušuje vyhláška Ministerstva hospodárstva Slovenskej republiky č. 162/1999 Z. z | `results/analysis/2000-0352.json` |
| 24 | `1993-0219.txt` | 219/1993: ktorou sa zrušuje vyhláška Slovenského banského úradu č. 388/1990 Zb. o banskomeračskej do | `results/analysis/1993-0219.json` |
| 25 | `2010-0325.txt` | 325/2010: ktorou sa ustanovujú podrobnosti rokovania komisie a postup komisie pri vyhodnocovaní návr | `results/analysis/2010-0325.json` |
| 26 | `2023-0064.txt` | 64/2023: ktorou sa ustanovuje formulár žiadosti o preverenie zahraničnej investície, formulár na pr | `results/analysis/2023-0064.json` |
| 27 | `2011-0524.txt` | 524/2011: ktorou sa ustanovujú podrobnosti o postupe pri povoľovaní sprístupňovania banských diel a  | `results/analysis/2011-0524.json` |
| 28 | `2013-0021.txt` | 21/2013: ktorým sa vykonávajú niektoré ustanovenia Obchodného zákonníka | `results/analysis/2013-0021.json` |
| 29 | `2020-0193.txt` | 193/2020: ktorou sa vykonávajú niektoré ustanovenia Obchodného zákonníka o likvidácii | `results/analysis/2020-0193.json` |
| 30 | `2013-0011.txt` | 11/2013: ktorou sa ustanovuje vzor formulára na poskytnutie investičnej pomoci na rozvoj regiónov p | `results/analysis/2013-0011.json` |
