# Batch A130 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A130`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2010-0455.txt` | 455/2010: o zrušení Vojenského obvodu Javorina | `results/analysis/2010-0455.json` |
| 2 | `2016-0247.txt` | 247/2016: ktorým sa ustanovuje systém uplatňovania niektorých právomocí Úradu podpredsedu vlády Slov | `results/analysis/2016-0247.json` |
| 3 | `2018-0085.txt` | 85/2018: ktorou sa ustanovujú podrobnosti o spôsobe vyhotovenia a náležitostiach listinného rovnopi | `results/analysis/2018-0085.json` |
| 4 | `2023-0527.txt` | 527/2023: ktorým sa ustanovujú hranice chránených oblastí prirodzenej akumulácie vôd | `results/analysis/2023-0527.json` |
| 5 | `2023-0015.txt` | 15/2023: o ustanovení stupnice platových taríf príslušníkov Hasičského a záchranného zboru a príslu | `results/analysis/2023-0015.json` |
| 6 | `2004-0611.txt` | 611/2004: ktorou sa ustanovujú podrobnosti o priebehu odbornej skúšky, podrobnosti o priebehu skúšky | `results/analysis/2004-0611.json` |
| 7 | `1994-0130.txt` | 130/1994:  | `results/analysis/1994-0130.json` |
| 8 | `2016-0261.txt` | 261/2016: o metodike na výpočet podielu uznaného športu na rok 2017 | `results/analysis/2016-0261.json` |
| 9 | `2017-0245.txt` | 245/2017: o metodike na výpočet podielu uznaného športu na rok 2018 | `results/analysis/2017-0245.json` |
| 10 | `2018-0245.txt` | 245/2018: o metodike na výpočet podielu uznaného športu na rok 2019 | `results/analysis/2018-0245.json` |
