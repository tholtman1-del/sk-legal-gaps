# Batch V053 (verify, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V053`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2004-0492.txt` | 492/2004: o stanovení všeobecnej hodnoty majetku | `results/verify/2004-0492.json` |
