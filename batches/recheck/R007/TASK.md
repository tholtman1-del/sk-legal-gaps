# Batch R007 (recheck, 7 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R007`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2022-0224.txt` | 224/2022: o strednej škole | `results/recheck/2022-0224.json` |
| 2 | `2007-0206.txt` | 206/2007: o klasifikácii jatočne opracovaných tiel hovädzieho dobytka, jatočne opracovaných tiel ovi | `results/recheck/2007-0206.json` |
| 3 | `2007-0549.txt` | 549/2007: ktorou sa ustanovujú podrobnosti o prípustných hodnotách hluku, infrazvuku a vibrácií a o  | `results/recheck/2007-0549.json` |
| 4 | `2005-0236.txt` | 236/2005: o výkone zdrojov tepla na vykurovanie priestorov a prípravu teplej úžitkovej vody v neprie | `results/recheck/2005-0236.json` |
| 5 | `2007-0205.txt` | 205/2007: o klasifikácii jatočne opracovaných tiel ošípaných, o odbornej príprave a o osvedčení o od | `results/recheck/2007-0205.json` |
| 6 | `2022-0291.txt` | 291/2022: ktorou sa ustanovujú prevádzkové podmienky pre amatérske stanice | `results/recheck/2022-0291.json` |
| 7 | `2025-0060.txt` | 60/2025: o štruktúre a prevádzke informačného systému územného plánovania a výstavby, o obsahu poda | `results/recheck/2025-0060.json` |
