# Batch V038 (verify, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V038`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2001-0221.txt` | 221/2001: ktorou sa ustanovujú podrobnosti o opatreniach, ktoré sa majú vykonať pri narodení dieťaťa | `results/verify/2001-0221.json` |
| 2 | `2020-0103.txt` | 103/2020: o niektorých opatreniach v oblasti dotácií v pôsobnosti Ministerstva práce, sociálnych vec | `results/verify/2020-0103.json` |
