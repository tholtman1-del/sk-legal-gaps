# Batch V066 (verify, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V066`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2018-0140.txt` | 140/2018: ktorou sa ustanovujú podrobnosti v oblasti montáže plynových zariadení | `results/verify/2018-0140.json` |
| 2 | `2020-0030.txt` | 30/2020: o dopravnom značení | `results/verify/2020-0030.json` |
| 3 | `2024-0152.txt` | 152/2024: ktorým sa vykonáva zákon č. 142/2024 Z. z. o mimoriadnych opatreniach pre strategické inve | `results/verify/2024-0152.json` |
