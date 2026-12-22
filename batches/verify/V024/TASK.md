# Batch V024 (verify, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V024`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2008-0022.txt` | 22/2008: ktorou sa vyhlasuje Chránené vtáčie územie Košická kotlina | `results/verify/2008-0022.json` |
| 2 | `2008-0023.txt` | 23/2008: ktorou sa vyhlasuje Chránené vtáčie územie Parížske močiare | `results/verify/2008-0023.json` |
| 3 | `2008-0478.txt` | 478/2008: o vlastnostiach, konkrétnych podmienkach prevádzkovania a zabezpečenia pravidelnej kontrol | `results/verify/2008-0478.json` |
