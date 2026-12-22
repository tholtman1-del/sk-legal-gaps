# Batch V023 (verify, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V023`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2008-0017.txt` | 17/2008: ktorou sa vyhlasuje Chránené vtáčie územie Tribeč | `results/verify/2008-0017.json` |
| 2 | `2008-0018.txt` | 18/2008: ktorou sa vyhlasuje Chránené vtáčie územie Ostrovné lúky | `results/verify/2008-0018.json` |
| 3 | `2008-0019.txt` | 19/2008: ktorou sa vyhlasuje Chránené vtáčie územie Ondavská rovina | `results/verify/2008-0019.json` |
| 4 | `2008-0021.txt` | 21/2008: ktorou sa vyhlasuje Chránené vtáčie územie Kráľová | `results/verify/2008-0021.json` |
