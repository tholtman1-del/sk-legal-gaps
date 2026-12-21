# Batch V015 (verify, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V015`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2023-0208.txt` | 208/2023: ktorou sa ustanovujú pravidlá pre fungovanie vnútorného trhu s plynom, obsahové náležitost | `results/verify/2023-0208.json` |
