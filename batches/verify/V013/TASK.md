# Batch V013 (verify, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V013`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2023-0038.txt` | 38/2023: ktorým sa ustanovuje spôsob určenia výšky nadmerného príjmu z predaja vyrobenej elektriny, | `results/verify/2023-0038.json` |
