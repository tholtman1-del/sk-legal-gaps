# Batch R049 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R049`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2012-0039.txt` | 39/2012: o kávových extraktoch a čakankových extraktoch | `results/recheck/2012-0039.json` |
| 2 | `2014-0132.txt` | 132/2014: o spracovanom ovocí a zelenine, jedlých hubách, olejninách, suchých škrupinových plodoch,  | `results/recheck/2014-0132.json` |
| 3 | `2016-0179.txt` | 179/2016: o požiadavkách na zahustené mlieko a sušené mlieko | `results/recheck/2016-0179.json` |
| 4 | `2012-0051.txt` | 51/2012: o zavedení letného času v rokoch 2012 až 2016 | `results/recheck/2012-0051.json` |
| 5 | `2007-0090.txt` | 90/2007: o zavedení letného času v rokoch 2007 až 2011 | `results/recheck/2007-0090.json` |
| 6 | `2013-0225.txt` | 225/2013: ktorou sa vykonávajú niektoré ustanovenia zákona č. 78/2012 Z. z. o bezpečnosti hračiek a  | `results/recheck/2013-0225.json` |
| 7 | `2012-0044.txt` | 44/2012: o ovocných džemoch, rôsoloch, marmeládach a sladenom gaštanovom pyré | `results/recheck/2012-0044.json` |
| 8 | `2024-0049.txt` | 49/2024: ktorou sa ustanovuje obsah a forma žiadosti o zápis do registra odborne spôsobilých osôb a | `results/recheck/2024-0049.json` |
| 9 | `2021-0439.txt` | 439/2021: ktorou sa ustanovuje vzor žiadosti o poskytnutie dotácie na projekt, jej prílohy a náležit | `results/recheck/2021-0439.json` |
| 10 | `2021-0034.txt` | 34/2021: ktorým sa vyhlasuje chránený areál Ostrovné lúčky | `results/recheck/2021-0034.json` |
