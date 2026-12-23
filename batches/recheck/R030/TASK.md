# Batch R030 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R030`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2005-0041.txt` | 41/2005: ktorým sa ustanovujú požiadavky na zdravie zvierat týkajúce sa produkcie, spracovania, dis | `results/recheck/2005-0041.json` |
| 2 | `2009-0461.txt` | 461/2009: ktorou sa vykonáva zákon Národnej rady Slovenskej republiky č. 162/1995 Z. z. o katastri n | `results/recheck/2009-0461.json` |
| 3 | `2014-0127.txt` | 127/2014: ktorou sa ustanovuje zoznam chorôb, pri ktorých sa poskytuje poistencovi verejného zdravot | `results/recheck/2014-0127.json` |
| 4 | `2003-0301.txt` | 301/2003: o princípoch ovplyvňujúcich organizáciu veterinárnych kontrol zvierat vstupujúcich na územ | `results/recheck/2003-0301.json` |
| 5 | `2010-0275.txt` | 275/2010: ktorým sa ustanovujú minimálne pravidlá ochrany kurčiat chovaných na produkciu mäsa | `results/recheck/2010-0275.json` |
| 6 | `2005-0245.txt` | 245/2005: ktorou sa ustanovujú podrobnosti o certifikácii hnojív a uznávaní výsledkov laboratórnych  | `results/recheck/2005-0245.json` |
| 7 | `2024-0224.txt` | 224/2024: ktorou sa ustanovujú podrobnosti o poskytovaní identifikácie volajúceho a o poskytovaní lo | `results/recheck/2024-0224.json` |
| 8 | `2003-0322.txt` | 322/2003: o ochrane zvierat chovaných na farmárske účely | `results/recheck/2003-0322.json` |
| 9 | `2004-0626.txt` | 626/2004: o monitorovaní zoonóz a pôvodcov zoonóz | `results/recheck/2004-0626.json` |
| 10 | `2022-0236.txt` | 236/2022: o poskytovaní podpory v rámci spoločnej organizácie poľnohospodárskych trhov na financovan | `results/recheck/2022-0236.json` |
