# Batch V028 (verify, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V028`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2008-0026.txt` | 26/2008: ktorou sa vyhlasuje Chránené vtáčie územie Medzibodrožie | `results/verify/2008-0026.json` |
| 2 | `2008-0027.txt` | 27/2008: ktorou sa vyhlasuje Chránené vtáčie územie Dolné Pohronie | `results/verify/2008-0027.json` |
| 3 | `2008-0030.txt` | 30/2008: ktorou sa vyhlasuje Chránené vtáčie územie Cerová vrchovina-Porimavie | `results/verify/2008-0030.json` |
