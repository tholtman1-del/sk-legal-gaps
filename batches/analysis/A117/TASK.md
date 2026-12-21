# Batch A117 (analysis, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A117`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2026-0038.txt` | 38/2026: o protipožiarnej bezpečnosti pri používaní horľavých kvapalín | `results/analysis/2026-0038.json` |
| 2 | `2002-0123.txt` | 123/2002: ktorou sa ustanovuje katalóg činností v Hasičskom a záchrannom zbore | `results/analysis/2002-0123.json` |
| 3 | `2010-0299.txt` | 299/2010: ktorou sa ustanovuje katalóg činností v Horskej záchrannej službe | `results/analysis/2010-0299.json` |
| 4 | `2026-0064.txt` | 64/2026: o hodnote rovnošaty a jej súčastí pre príslušníkov Hasičského a záchranného zboru v roku 2 | `results/analysis/2026-0064.json` |
| 5 | `2013-0091.txt` | 91/2013: ktorou sa ustanovujú podrobnosti o poskytovaní identifikácie volajúceho a o poskytovaní lo | `results/analysis/2013-0091.json` |
| 6 | `2003-0031.txt` | 31/2003: ktorou sa ustanovujú podrobnosti o označovaní ulíc a iných verejných priestranstiev a o čí | `results/analysis/2003-0031.json` |
| 7 | `2006-0411.txt` | 411/2006: ktorou sa ustanovuje paušálna suma trov konania o priestupku | `results/analysis/2006-0411.json` |
| 8 | `2002-0628.txt` | 628/2002: ktorou sa vykonávajú niektoré ustanovenia zákona o archívoch a registratúrach a o doplnení | `results/analysis/2002-0628.json` |
