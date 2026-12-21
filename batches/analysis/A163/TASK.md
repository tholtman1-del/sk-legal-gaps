# Batch A163 (analysis, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A163`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2012-0124.txt` | 124/2012: ktorou sa vykonáva zákon č. 56/2012 Z. z. o cestnej doprave | `results/analysis/2012-0124.json` |
| 2 | `2008-0055.txt` | 55/2008: o projektovej dokumentácii stavieb diaľnic a ciest pre motorové vozidlá | `results/analysis/2008-0055.json` |
