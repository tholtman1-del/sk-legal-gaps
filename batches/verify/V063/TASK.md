# Batch V063 (verify, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V063`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2018-0134.txt` | 134/2018: ktorou sa ustanovujú podrobnosti o prevádzke vozidiel v cestnej premávke | `results/verify/2018-0134.json` |
