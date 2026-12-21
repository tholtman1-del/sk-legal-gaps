# Batch A028 (analysis, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A028`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2011-0216.txt` | 216/2011: ktorou sa ustanovuje cenová regulácia v plynárenstve | `results/analysis/2011-0216.json` |
| 2 | `2011-0219.txt` | 219/2011: ktorou sa ustanovuje cenová regulácia v tepelnej energetike | `results/analysis/2011-0219.json` |
