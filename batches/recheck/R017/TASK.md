# Batch R017 (recheck, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R017`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2011-0225.txt` | 225/2011: ktorou sa ustanovuje cenová regulácia v elektroenergetike | `results/recheck/2011-0225.json` |
| 2 | `2008-0478.txt` | 478/2008: o vlastnostiach, konkrétnych podmienkach prevádzkovania a zabezpečenia pravidelnej kontrol | `results/recheck/2008-0478.json` |
