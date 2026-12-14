# Batch A120 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A120`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2019-0174.txt` | 174/2019: o podmienkach vypracovania štúdie uskutočniteľnosti investície a štúdie uskutočniteľnosti  | `results/analysis/2019-0174.json` |
| 2 | `2011-0537.txt` | 537/2011: ktorou sa ustanovujú podrobnosti o požiadavkách na usporiadanie výrobného zariadenia na vý | `results/analysis/2011-0537.json` |
| 3 | `2011-0538.txt` | 538/2011: o povolených denaturačných prostriedkoch, ich ustanovených množstvách na denaturáciu liehu | `results/analysis/2011-0538.json` |
| 4 | `2014-0256.txt` | 256/2014: o označovaní balení kontrolných známok určených na označovanie spotrebiteľského balenia li | `results/analysis/2014-0256.json` |
| 5 | `2019-0108.txt` | 108/2019: ktorou sa ustanovuje vzor oznámenia o výrobe destilátu | `results/analysis/2019-0108.json` |
| 6 | `2011-0378.txt` | 378/2011: o spôsobe označovania platby dane | `results/analysis/2011-0378.json` |
| 7 | `2014-0229.txt` | 229/2014: ktorou sa ustanovuje rozsah daňových predpisov, ku ktorých uplatneniu možno vydať záväzné  | `results/analysis/2014-0229.json` |
| 8 | `2015-0090.txt` | 90/2015: o zániku daňového nedoplatku zodpovedajúceho nezaplatenej sankcii prislúchajúcej k zaplate | `results/analysis/2015-0090.json` |
| 9 | `2020-0048.txt` | 48/2020: o zániku daňového nedoplatku zodpovedajúceho nezaplatenej sankcii prislúchajúcej k zaplate | `results/analysis/2020-0048.json` |
| 10 | `2021-0056.txt` | 56/2021: o upustení od uloženia pokuty za nepodanie priznania k miestnym daniam a čiastkového prizn | `results/analysis/2021-0056.json` |
