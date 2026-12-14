# Batch A028 (analysis, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A028`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2011-0219.txt` | 219/2011: ktorou sa ustanovuje cenová regulácia v tepelnej energetike | `results/analysis/2011-0219.json` |
| 2 | `2011-0225.txt` | 225/2011: ktorou sa ustanovuje cenová regulácia v elektroenergetike | `results/analysis/2011-0225.json` |
| 3 | `2009-0314.txt` | 314/2009: ktorou sa vykonáva zákon o fluórovaných skleníkových plynoch a o zmene a doplnení niektorý | `results/analysis/2009-0314.json` |
| 4 | `2019-0021.txt` | 21/2019: ktorým sa ustanovuje výška ročného odvodu určeného na úhradu historického dlhu z dodanej e | `results/analysis/2019-0021.json` |
