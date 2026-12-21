# Batch A100 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A100`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2008-0255.txt` | 255/2008: ktorou sa vyhlasujú ochranné pásma prírodných liečivých zdrojov v Bojniciach | `results/analysis/2008-0255.json` |
| 2 | `2009-0367.txt` | 367/2009: ktorou sa ustanovujú ochranné pásma prírodných minerálnych zdrojov v Kláštore pod Znievom  | `results/analysis/2009-0367.json` |
| 3 | `2010-0024.txt` | 24/2010: ktorou sa ustanovujú ochranné pásma prírodných minerálnych zdrojov v Tornali a druhy zakáz | `results/analysis/2010-0024.json` |
| 4 | `2010-0341.txt` | 341/2010: ktorou sa ustanovujú ochranné pásma prírodných liečivých zdrojov a prírodných minerálnych  | `results/analysis/2010-0341.json` |
| 5 | `2011-0213.txt` | 213/2011: ktorou sa ustanovujú ochranné pásma prírodných liečivých zdrojov v Nimnici a druhy zakázan | `results/analysis/2011-0213.json` |
| 6 | `2016-0181.txt` | 181/2016: ktorou sa ustanovujú ochranné pásma prírodného liečivého zdroja v Oravskej Polhore a druhy | `results/analysis/2016-0181.json` |
| 7 | `2016-0327.txt` | 327/2016: ktorým sa uznáva kúpeľné miesto Červený Kláštor a vydáva Štatút kúpeľného miesta Červený K | `results/analysis/2016-0327.json` |
| 8 | `2017-0251.txt` | 251/2017: ktorou sa ustanovujú ochranné pásma prírodného liečivého zdroja v Červenom Kláštore a druh | `results/analysis/2017-0251.json` |
| 9 | `2017-0325.txt` | 325/2017: ktorou sa ustanovujú ochranné pásma prírodného minerálneho zdroja v Kamienke a druhy zakáz | `results/analysis/2017-0325.json` |
| 10 | `2019-0114.txt` | 114/2019: ktorou sa ustanovujú ochranné pásma prírodných minerálnych zdrojov s označením vrt LH-2A,  | `results/analysis/2019-0114.json` |
