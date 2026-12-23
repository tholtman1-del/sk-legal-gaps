# Batch R038 (recheck, 7 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R038`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2009-0015.txt` | 15/2009: ktorou sa ustanovujú podrobnosti o spôsobe vedenia a rozsahu údajov vedených v registri ov | `results/recheck/2009-0015.json` |
| 2 | `2008-0322.txt` | 322/2008: o špeciálnych školách | `results/recheck/2008-0322.json` |
| 3 | `2012-0285.txt` | 285/2012: ktorou sa ustanovuje cenová regulácia za dodávku plynu malému podniku | `results/recheck/2012-0285.json` |
| 4 | `2015-0200.txt` | 200/2015: o trhacích prácach | `results/recheck/2015-0200.json` |
| 5 | `2017-0273.txt` | 273/2017: o podmienkach vykonávania niektorých opatrení spoločnej organizácie poľnohospodárskych trh | `results/recheck/2017-0273.json` |
| 6 | `2007-0409.txt` | 409/2007: ktorým sa ustanovujú pravidlá pre fungovanie trhu s plynom | `results/recheck/2007-0409.json` |
| 7 | `2022-0492.txt` | 492/2022: ktorou sa ustanovujú znalostné štandardy v oblasti kybernetickej bezpečnosti | `results/recheck/2022-0492.json` |
