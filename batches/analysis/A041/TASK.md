# Batch A041 (analysis, 30 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A041`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2011-0535.txt` | 535/2011: ktorým sa vykonávajú niektoré ustanovenia zákona č. 184/1999 Z. z. o používaní jazykov nár | `results/analysis/2011-0535.json` |
| 2 | `2023-0035.txt` | 35/2023: ktorým sa vydáva zoznam obcí, v ktorých občania Slovenskej republiky patriaci k národnostn | `results/analysis/2023-0035.json` |
| 3 | `2021-0188.txt` | 188/2021: ktorou sa ustanovujú prahové hodnoty na určenie, či dohoda medzi podnikateľmi, zosúladený  | `results/analysis/2021-0188.json` |
| 4 | `2021-0189.txt` | 189/2021: ktorou sa ustanovujú náležitosti oznámenia koncentrácie | `results/analysis/2021-0189.json` |
| 5 | `2021-0190.txt` | 190/2021: o odmeňovaní člena Rady Protimonopolného úradu Slovenskej republiky | `results/analysis/2021-0190.json` |
| 6 | `2021-0191.txt` | 191/2021: ktorou sa ustanovujú podrobnosti o programe zhovievavosti | `results/analysis/2021-0191.json` |
| 7 | `2021-0192.txt` | 192/2021: ktorou sa ustanovujú podrobnosti o podmienkach urovnania | `results/analysis/2021-0192.json` |
| 8 | `2006-0393.txt` | 393/2006: o minimálnych požiadavkách na zaistenie bezpečnosti a ochrany zdravia pri práci vo výbušno | `results/analysis/2006-0393.json` |
| 9 | `2006-0395.txt` | 395/2006: o minimálnych požiadavkách na poskytovanie a používanie osobných ochranných pracovných pro | `results/analysis/2006-0395.json` |
| 10 | `2005-0043.txt` | 43/2005: ktorým sa ustanovujú podrobnosti o strategických hlukových mapách a akčných plánoch ochran | `results/analysis/2005-0043.json` |
| 11 | `1997-0257.txt` | 257/1997: ktorým sa určuje rozsah a podmienky ručenia štátu za záväzky štátnych peňažných ústavov | `results/analysis/1997-0257.json` |
| 12 | `2011-0498.txt` | 498/2011: ktorým sa ustanovujú podrobnosti o zverejňovaní zmlúv v Centrálnom registri zmlúv a náleži | `results/analysis/2011-0498.json` |
| 13 | `2009-0300.txt` | 300/2009: ktorou sa vykonáva zákon Národnej rady Slovenskej republiky č. 215/1995 Z. z. o geodézii a | `results/analysis/2009-0300.json` |
| 14 | `2004-0216.txt` | 216/2004: ktorým sa ustanovujú oblasti utajovaných skutočností | `results/analysis/2004-0216.json` |
| 15 | `1996-0258.txt` | 258/1996: ktorým sa vydáva Zoznam obcí a vojenských obvodov tvoriacich jednotlivé okresy | `results/analysis/1996-0258.json` |
| 16 | `1997-0180.txt` | 180/1997: o rozdelení niektorých obcí a o zmene nariadenia vlády Slovenskej republiky č. 258/1996 Z. | `results/analysis/1997-0180.json` |
| 17 | `1998-0071.txt` | 71/1998: o rozdelení niektorých obcí, o zmene názvu obce Maršová a o zmene a doplnení nariadenia vl | `results/analysis/1998-0071.json` |
| 18 | `1998-0403.txt` | 403/1998: o zmene názvu obce Starý Smokovec a o zmene nariadenia vlády Slovenskej republiky č. 258/1 | `results/analysis/1998-0403.json` |
| 19 | `1999-0167.txt` | 167/1999: o rozdelení niektorých obcí a o zmene a doplnení nariadenia vlády Slovenskej republiky č.  | `results/analysis/1999-0167.json` |
| 20 | `2000-0197.txt` | 197/2000: o rozdelení niektorých obcí, o zmene názvu niektorých obcí a o zmene a doplnení nariadenia | `results/analysis/2000-0197.json` |
| 21 | `2001-0074.txt` | 74/2001: o zmene názvu obcí Šutovce a Sliače a o zmene a doplnení nariadenia vlády Slovenskej repub | `results/analysis/2001-0074.json` |
| 22 | `2001-0388.txt` | 388/2001: o zaradení obcí Nové Hony a Pinciná do okresu Lučenec a o zmene nariadenia vlády Slovenske | `results/analysis/2001-0388.json` |
| 23 | `2001-0583.txt` | 583/2001: o rozdelení niektorých obcí a o zmene a doplnení nariadenia vlády Slovenskej republiky č.  | `results/analysis/2001-0583.json` |
| 24 | `2005-0381.txt` | 381/2005: o zvýšení sumy zaopatrovacieho príspevku | `results/analysis/2005-0381.json` |
| 25 | `2004-0482.txt` | 482/2004: o zvýšení sumy príspevkov pestúnskej starostlivosti | `results/analysis/2004-0482.json` |
| 26 | `1995-0201.txt` | 201/1995: o vyhlásení pamiatkovej rezervácie Štiavnické Bane | `results/analysis/1995-0201.json` |
| 27 | `2000-0280.txt` | 280/2000: o pamiatkovej rezervácii Banská Štiavnica | `results/analysis/2000-0280.json` |
| 28 | `2001-0596.txt` | 596/2001: o pamiatkových rezerváciách Bardejov, Bratislava, Kežmarok, Levoča, Prešov, Spišská Kapitu | `results/analysis/2001-0596.json` |
| 29 | `2000-0410.txt` | 410/2000: o zmene hraníc Vojenského obvodu Záhorie | `results/analysis/2000-0410.json` |
| 30 | `2006-0157.txt` | 157/2006: o zmene hraníc Vojenského obvodu Lešť a Vojenského obvodu Valaškovce | `results/analysis/2006-0157.json` |
