# Batch A135 (analysis, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A135`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2010-0351.txt` | 351/2010: o dopravnom poriadku dráh | `results/analysis/2010-0351.json` |
| 2 | `2012-0124.txt` | 124/2012: ktorou sa vykonáva zákon č. 56/2012 Z. z. o cestnej doprave | `results/analysis/2012-0124.json` |
| 3 | `2008-0055.txt` | 55/2008: o projektovej dokumentácii stavieb diaľnic a ciest pre motorové vozidlá | `results/analysis/2008-0055.json` |
