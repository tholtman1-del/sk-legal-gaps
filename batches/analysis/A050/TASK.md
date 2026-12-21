# Batch A050 (analysis, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A050`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2008-0031.txt` | 31/2008: ktorou sa vyhlasuje Chránené vtáčie územie Žitavský luh | `results/analysis/2008-0031.json` |
| 2 | `2008-0032.txt` | 32/2008: ktorou sa vyhlasuje Chránené vtáčie územie Sĺňava | `results/analysis/2008-0032.json` |
| 3 | `2008-0437.txt` | 437/2008: ktorou sa vyhlasuje Chránené vtáčie územie Úľanská mokraď | `results/analysis/2008-0437.json` |
| 4 | `2008-0440.txt` | 440/2008: ktorou sa vyhlasuje Chránené vtáčie územie Dunajské luhy | `results/analysis/2008-0440.json` |
