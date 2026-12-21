# Batch A155 (analysis, 5 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A155`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2018-0140.txt` | 140/2018: ktorou sa ustanovujú podrobnosti v oblasti montáže plynových zariadení | `results/analysis/2018-0140.json` |
| 2 | `2018-0141.txt` | 141/2018: ktorou sa ustanovujú podrobnosti o štátnom odbornom dozore a odbornom dozore technických s | `results/analysis/2018-0141.json` |
| 3 | `2026-0290.txt` | 290/2026: ktorou sa ustanovujú podrobnosti o prevádzke plne automatizovaných vozidiel | `results/analysis/2026-0290.json` |
| 4 | `2024-0152.txt` | 152/2024: ktorým sa vykonáva zákon č. 142/2024 Z. z. o mimoriadnych opatreniach pre strategické inve | `results/analysis/2024-0152.json` |
| 5 | `2002-0274.txt` | 274/2002: ktorou sa ustanovujú podrobnosti o licenciách tuzemských leteckých dopravcov a o povolenia | `results/analysis/2002-0274.json` |
