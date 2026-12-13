# Batch A046 (analysis, 30 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A046`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2025-0412.txt` | 412/2025: ktorým sa ustanovujú podrobnosti rozpisu finančných prostriedkov zo štátneho rozpočtu pre  | `results/analysis/2025-0412.json` |
| 2 | `2018-0330.txt` | 330/2018: ktorým sa ustanovuje výška sadzieb poplatkov za uloženie odpadov a podrobnosti súvisiace s | `results/analysis/2018-0330.json` |
| 3 | `2026-0175.txt` | 175/2026: ktorou sa ustanovuje obsah ročnej správy o vykonaných vnútorných auditoch | `results/analysis/2026-0175.json` |
| 4 | `2015-0446.txt` | 446/2015: ktorou sa ustanovujú podrobnosti preverovania finančných účtov oznamujúcimi finančnými inš | `results/analysis/2015-0446.json` |
| 5 | `2021-0233.txt` | 233/2021: ktorou sa ustanovuje vzor informačného formulára o jednotlivých zložkách poistného | `results/analysis/2021-0233.json` |
| 6 | `1998-0295.txt` | 295/1998: ktorou sa zrušuje vyhláška Ministerstva financií Slovenskej republiky č. 197/1997 Z. z. o  | `results/analysis/1998-0295.json` |
| 7 | `2000-0451.txt` | 451/2000: ktorou sa zrušuje vyhláška Ministerstva financií Slovenskej republiky č. 118/1999 Z. z. o  | `results/analysis/2000-0451.json` |
| 8 | `2006-0599.txt` | 599/2006: ktorou sa ustanovujú podrobnosti o výdavkoch na civilnú ochranu obyvateľstva z prostriedko | `results/analysis/2006-0599.json` |
| 9 | `2002-0495.txt` | 495/2002: ktorou sa ustanovujú náležitosti žiadosti o udelenie predchádzajúceho súhlasu podľa § 6 od | `results/analysis/2002-0495.json` |
| 10 | `2013-0286.txt` | 286/2013: o predkladaní údajov o poplatkoch uvedených v cenníkoch pre fyzické osoby-nepodnikateľov b | `results/analysis/2013-0286.json` |
| 11 | `2016-0041.txt` | 41/2016: o základnom bankovom produkte | `results/analysis/2016-0041.json` |
| 12 | `2016-0042.txt` | 42/2016: o platobnom účte so základnými funkciami | `results/analysis/2016-0042.json` |
| 13 | `2013-0490.txt` | 490/2013: ktorou sa vykonávajú niektoré ustanovenia zákona č. 486/2013 Z. z. o presadzovaní práv duš | `results/analysis/2013-0490.json` |
| 14 | `1998-0192.txt` | 192/1998: o podmienkach oslobodenia novovzniknutých daňových subjektov od dane z príjmov právnických | `results/analysis/1998-0192.json` |
| 15 | `2005-0450.txt` | 450/2005: o zániku daňového nedoplatku zodpovedajúceho nezaplatenej sankcii prislúchajúcej k zaplate | `results/analysis/2005-0450.json` |
| 16 | `2006-0418.txt` | 418/2006: o zániku daňového nedoplatku zodpovedajúceho nezaplatenej sankcii prislúchajúcej k zaplate | `results/analysis/2006-0418.json` |
| 17 | `2014-0419.txt` | 419/2014: o limitoch výdavkov na obstaranie osobných automobilov štátnymi rozpočtovými organizáciami | `results/analysis/2014-0419.json` |
| 18 | `2015-0155.txt` | 155/2015: o poskytovaní dotácií zo štátneho rozpočtu na úhradu nákladov preneseného výkonu štátnej s | `results/analysis/2015-0155.json` |
| 19 | `2019-0174.txt` | 174/2019: o podmienkach vypracovania štúdie uskutočniteľnosti investície a štúdie uskutočniteľnosti  | `results/analysis/2019-0174.json` |
| 20 | `2011-0537.txt` | 537/2011: ktorou sa ustanovujú podrobnosti o požiadavkách na usporiadanie výrobného zariadenia na vý | `results/analysis/2011-0537.json` |
| 21 | `2011-0538.txt` | 538/2011: o povolených denaturačných prostriedkoch, ich ustanovených množstvách na denaturáciu liehu | `results/analysis/2011-0538.json` |
| 22 | `2014-0256.txt` | 256/2014: o označovaní balení kontrolných známok určených na označovanie spotrebiteľského balenia li | `results/analysis/2014-0256.json` |
| 23 | `2019-0108.txt` | 108/2019: ktorou sa ustanovuje vzor oznámenia o výrobe destilátu | `results/analysis/2019-0108.json` |
| 24 | `2011-0378.txt` | 378/2011: o spôsobe označovania platby dane | `results/analysis/2011-0378.json` |
| 25 | `2014-0229.txt` | 229/2014: ktorou sa ustanovuje rozsah daňových predpisov, ku ktorých uplatneniu možno vydať záväzné  | `results/analysis/2014-0229.json` |
| 26 | `2015-0090.txt` | 90/2015: o zániku daňového nedoplatku zodpovedajúceho nezaplatenej sankcii prislúchajúcej k zaplate | `results/analysis/2015-0090.json` |
| 27 | `2020-0048.txt` | 48/2020: o zániku daňového nedoplatku zodpovedajúceho nezaplatenej sankcii prislúchajúcej k zaplate | `results/analysis/2020-0048.json` |
| 28 | `2021-0056.txt` | 56/2021: o upustení od uloženia pokuty za nepodanie priznania k miestnym daniam a čiastkového prizn | `results/analysis/2021-0056.json` |
| 29 | `2021-0088.txt` | 88/2021: o upustení od vyrubenia úroku z omeškania a uloženia sankcie | `results/analysis/2021-0088.json` |
| 30 | `2021-0330.txt` | 330/2021: o zániku daňového nedoplatku zodpovedajúceho nezaplatenej sankcii na dani z príjmov zo záv | `results/analysis/2021-0330.json` |
