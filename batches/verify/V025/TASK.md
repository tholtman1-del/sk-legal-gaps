# Batch V025 (verify, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V025`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2010-0269.txt` | 269/2010: ktorým sa ustanovujú požiadavky na dosiahnutie dobrého stavu vôd | `results/verify/2010-0269.json` |
| 2 | `2010-0418.txt` | 418/2010: o vykonaní niektorých ustanovení vodného zákona | `results/verify/2010-0418.json` |
| 3 | `2012-0030.txt` | 30/2012: ktorou sa ustanovujú podrobnosti o požiadavkách pri nakladaní s jadrovými materiálmi, rádi | `results/verify/2012-0030.json` |
| 4 | `2014-0085.txt` | 85/2014: ktorou sa ustanovuje celkové množstvo kvót znečisťujúcich látok | `results/verify/2014-0085.json` |
