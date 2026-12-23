# Batch R008 (recheck, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R008`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2024-0154.txt` | 154/2024: ktorou sa ustanovuje cenová regulácia v elektroenergetike a niektoré podmienky vykonávania | `results/recheck/2024-0154.json` |
