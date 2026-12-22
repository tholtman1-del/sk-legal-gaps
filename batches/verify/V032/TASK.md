# Batch V032 (verify, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V032`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2010-0193.txt` | 193/2010: ktorou sa vyhlasuje Chránené vtáčie územie Slanské vrchy | `results/verify/2010-0193.json` |
| 2 | `2010-0194.txt` | 194/2010: ktorou sa vyhlasuje Chránené vtáčie územie Veľká Fatra | `results/verify/2010-0194.json` |
