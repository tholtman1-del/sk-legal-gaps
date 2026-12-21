# Batch A123 (analysis, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A123`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2004-0492.txt` | 492/2004: o stanovení všeobecnej hodnoty majetku | `results/analysis/2004-0492.json` |
