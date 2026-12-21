# Batch A045 (analysis, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A045`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2005-0173.txt` | 173/2005: ktorou sa vyhlasuje Chránené vtáčie územie Horná Orava | `results/analysis/2005-0173.json` |
| 2 | `2005-0216.txt` | 216/2005: ktorou sa vyhlasuje Chránené vtáčie územie Malé Karpaty | `results/analysis/2005-0216.json` |
| 3 | `2005-0377.txt` | 377/2005: ktorou sa vyhlasuje Chránené vtáčie územie Lehnice | `results/analysis/2005-0377.json` |
