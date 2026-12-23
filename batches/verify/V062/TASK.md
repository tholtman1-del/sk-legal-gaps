# Batch V062 (verify, 5 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V062`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `1998-0192.txt` | 192/1998: o podmienkach oslobodenia novovzniknutých daňových subjektov od dane z príjmov právnických | `results/verify/1998-0192.json` |
| 2 | `2002-0274.txt` | 274/2002: ktorou sa ustanovujú podrobnosti o licenciách tuzemských leteckých dopravcov a o povolenia | `results/verify/2002-0274.json` |
| 3 | `2005-0641.txt` | 641/2005: o prístupe na trh služieb na vybavenie cestujúcich a nákladu a pozemnej obsluhy lietadiel | `results/verify/2005-0641.json` |
| 4 | `2008-0607.txt` | 607/2008: o niektorých podrobnostiach o hotovostnom peňažnom obehu a o zmene niektorých vyhlášok | `results/verify/2008-0607.json` |
| 5 | `2018-0133.txt` | 133/2018: ktorou sa ustanovujú podrobnosti o dokladoch vozidla | `results/verify/2018-0133.json` |
