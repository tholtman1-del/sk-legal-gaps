# Batch A034 (analysis, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A034`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2022-0503.txt` | 503/2022: ktorou sa ustanovuje teplota teplej vody na odbernom mieste a pravidlá rozpočítavania nákl | `results/analysis/2022-0503.json` |
| 2 | `2022-0425.txt` | 425/2022: ktorým sa ustanovuje suma za jednu MWh plynu a suma za jednu MWh elektriny pre určenie výš | `results/analysis/2022-0425.json` |
| 3 | `2015-0198.txt` | 198/2015: ktorou sa vykonávajú niektoré ustanovenia zákona č. 128/2015 Z. z. o prevencii závažných p | `results/analysis/2015-0198.json` |
| 4 | `2023-0248.txt` | 248/2023: o požiadavkách na stacionárne zdroje znečisťovania ovzdušia | `results/analysis/2023-0248.json` |
