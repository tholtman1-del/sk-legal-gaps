# Batch V010 (verify, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V010`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2011-0225.txt` | 225/2011: ktorou sa ustanovuje cenová regulácia v elektroenergetike | `results/verify/2011-0225.json` |
