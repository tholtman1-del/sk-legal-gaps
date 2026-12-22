# Batch V040 (verify, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V040`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2015-0309.txt` | 309/2015: o pochutinách, jedlej soli, dehydrovaných pokrmoch, polievkových prípravkoch a o ochucovad | `results/verify/2015-0309.json` |
| 2 | `2016-0180.txt` | 180/2016: o potravinárskych kazeínoch a potravinárskych kazeinátoch | `results/verify/2016-0180.json` |
| 3 | `2024-0281.txt` | 281/2024: o regulácii cien nájmu bytov vo verejnom sektore | `results/verify/2024-0281.json` |
