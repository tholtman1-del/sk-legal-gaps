# Batch V020 (verify, 5 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V020`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2015-0198.txt` | 198/2015: ktorou sa vykonávajú niektoré ustanovenia zákona č. 128/2015 Z. z. o prevencii závažných p | `results/verify/2015-0198.json` |
| 2 | `2016-0308.txt` | 308/2016: ktorou sa ustanovuje postup pri výpočte faktora primárnej energie systému centralizovaného | `results/verify/2016-0308.json` |
| 3 | `2018-0383.txt` | 383/2018: o technických podmienkach návrhu rybovodov a monitoringu migračnej priechodnosti rybovodov | `results/verify/2018-0383.json` |
| 4 | `2019-0274.txt` | 274/2019: ktorou sa vykonáva zákon č. 151/2002 Z. z. o používaní genetických technológií a geneticky | `results/verify/2019-0274.json` |
| 5 | `2019-0449.txt` | 449/2019: ktorým sa vydáva zoznam inváznych nepôvodných druhov vzbudzujúcich obavy Slovenskej republ | `results/verify/2019-0449.json` |
