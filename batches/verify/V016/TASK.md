# Batch V016 (verify, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V016`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2024-0147.txt` | 147/2024: ktorou sa ustanovuje cenová regulácia regulovaných činností v plynárenstve a niektoré podm | `results/verify/2024-0147.json` |
