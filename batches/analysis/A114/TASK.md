# Batch A114 (analysis, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A114`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2018-0096.txt` | 96/2018: ktorou sa ustanovujú podrobnosti o činnosti radiačnej monitorovacej siete | `results/analysis/2018-0096.json` |
| 2 | `2018-0099.txt` | 99/2018: o zabezpečení radiačnej ochrany | `results/analysis/2018-0099.json` |
| 3 | `2018-0101.txt` | 101/2018: ktorou sa ustanovujú podrobnosti o zabezpečení radiačnej ochrany pri vykonávaní lekárskeho | `results/analysis/2018-0101.json` |
| 4 | `2024-0045.txt` | 45/2024: o obmedzovaní ožiarenia obyvateľov z pitnej vody, z prírodnej minerálnej vody a z vody vho | `results/analysis/2024-0045.json` |
