# Batch R047 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R047`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2025-0223.txt` | 223/2025: o metodike na výpočet podielu uznaného športu na rok 2026 | `results/recheck/2025-0223.json` |
| 2 | `2026-0206.txt` | 206/2026: o metodike na výpočet podielu uznaného športu na rok 2027 | `results/recheck/2026-0206.json` |
| 3 | `2017-0046.txt` | 46/2017: o zavedení letného času v rokoch 2017 až 2021 | `results/recheck/2017-0046.json` |
| 4 | `2006-0397.txt` | 397/2006: o lesnej stráži | `results/recheck/2006-0397.json` |
| 5 | `2013-0292.txt` | 292/2013: o ovocných šťavách a niektorých podobných výrobkoch určených na ľudskú spotrebu | `results/recheck/2013-0292.json` |
| 6 | `2009-0346.txt` | 346/2009: ktorým sa ustanovujú chemické, farmaceutické a analytické postupy, skúšky bezpečnosti a re | `results/recheck/2009-0346.json` |
| 7 | `2009-0408.txt` | 408/2009: ktorým sa zrušuje nariadenie vlády Slovenskej republiky č. 319/2006 Z. z. o technických po | `results/recheck/2009-0408.json` |
| 8 | `2005-0380.txt` | 380/2005: ktorou sa ustanovuje rozsah, forma a termín podávania hlásení prevádzkovateľov o medzináro | `results/recheck/2005-0380.json` |
| 9 | `2014-0002.txt` | 2/2014: o jedlom obilí a mlynských výrobkoch z obilia | `results/recheck/2014-0002.json` |
| 10 | `2023-0346.txt` | 346/2023: o poskytovaní podpory na kompenzáciu hospodárskej straty poľnohospodárom v dôsledku zvýšen | `results/recheck/2023-0346.json` |
