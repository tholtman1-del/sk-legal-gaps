# Batch V027 (verify, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V027`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2008-0024.txt` | 24/2008: ktorou sa vyhlasuje Chránené vtáčie územie Poľana | `results/verify/2008-0024.json` |
| 2 | `2008-0025.txt` | 25/2008: ktorou sa vyhlasuje Chránené vtáčie územie Bukovské vrchy | `results/verify/2008-0025.json` |
