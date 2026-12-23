# Batch R002 (recheck, 5 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R002`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2015-0371.txt` | 371/2015: ktorou sa vykonávajú niektoré ustanovenia zákona o odpadoch | `results/recheck/2015-0371.json` |
| 2 | `1993-0076.txt` | 76/1993: ktorým sa upravujú podmienky a spôsob poskytovania prostriedkov Štátneho fondu ochrany a z | `results/recheck/1993-0076.json` |
| 3 | `2003-0258.txt` | 258/2003: ktorou sa vykonáva zákon o environmentálnom označovaní produktov | `results/recheck/2003-0258.json` |
| 4 | `2005-0507.txt` | 507/2005: ktorou sa upravujú podrobnosti o povoľovaní terapeutického použitia hromadne vyrábaných li | `results/recheck/2005-0507.json` |
| 5 | `2002-0041.txt` | 41/2002: ktorou sa ustanovujú podrobnosti o výkone rastlinolekárskej starostlivosti | `results/recheck/2002-0041.json` |
