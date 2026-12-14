# Batch A122 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A122`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2000-0278.txt` | 278/2000: o ukončení platnosti pamätných strieborných mincí česko-slovenskej meny vydaných od 21. au | `results/analysis/2000-0278.json` |
| 2 | `2001-0456.txt` | 456/2001: ktorou sa ustanovujú podrobnosti o podmienkach, za ktorých možno zhotoviť a používať repro | `results/analysis/2001-0456.json` |
| 3 | `2001-0464.txt` | 464/2001: ktorou sa ustanovujú podrobnosti o podmienkach, za ktorých podnikatelia môžu spracúvať ban | `results/analysis/2001-0464.json` |
| 4 | `2001-0465.txt` | 465/2001: ktorou sa ustanovujú podrobnosti o postupe pri prijímaní zákonných peňazí a pri nakladaní  | `results/analysis/2001-0465.json` |
| 5 | `2008-0607.txt` | 607/2008: o niektorých podrobnostiach o hotovostnom peňažnom obehu a o zmene niektorých vyhlášok | `results/analysis/2008-0607.json` |
| 6 | `2008-0220.txt` | 220/2008: ktorou sa ustanovuje rozsah cien, platieb a iných hodnôt podliehajúcich duálnemu zobrazova | `results/analysis/2008-0220.json` |
| 7 | `2008-0221.txt` | 221/2008: ktorou sa ustanovujú niektoré pravidlá pre duálne zobrazovanie niektorých cien, platieb a  | `results/analysis/2008-0221.json` |
| 8 | `2008-0240.txt` | 240/2008: ktorou sa určuje počet desatinných miest pri zaokrúhľovaní pri premene menovitej hodnoty n | `results/analysis/2008-0240.json` |
| 9 | `2008-0387.txt` | 387/2008: ktorou sa zrušujú vykonávacie predpisy o bankovkách a minciach vydaných predo dňom zaveden | `results/analysis/2008-0387.json` |
| 10 | `2020-0104.txt` | 104/2020: o rozsahu a osobitných podmienkach uplatňovania opatrení v oblasti dane z príjmov v súvisl | `results/analysis/2020-0104.json` |
