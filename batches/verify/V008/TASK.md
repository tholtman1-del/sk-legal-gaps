# Batch V008 (verify, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V008`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2023-0154.txt` | 154/2023: ktorou sa ustanovujú podrobnosti o podmienkach zabíjania zveri z farmového chovu a hovädzi | `results/verify/2023-0154.json` |
| 2 | `2024-0069.txt` | 69/2024: o územnotechnických požiadavkách na výstavbu | `results/verify/2024-0069.json` |
| 3 | `2025-0060.txt` | 60/2025: o štruktúre a prevádzke informačného systému územného plánovania a výstavby, o obsahu poda | `results/verify/2025-0060.json` |
