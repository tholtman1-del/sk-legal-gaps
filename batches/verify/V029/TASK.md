# Batch V029 (verify, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V029`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2008-0031.txt` | 31/2008: ktorou sa vyhlasuje Chránené vtáčie územie Žitavský luh | `results/verify/2008-0031.json` |
| 2 | `2008-0437.txt` | 437/2008: ktorou sa vyhlasuje Chránené vtáčie územie Úľanská mokraď | `results/verify/2008-0437.json` |
| 3 | `2008-0440.txt` | 440/2008: ktorou sa vyhlasuje Chránené vtáčie územie Dunajské luhy | `results/verify/2008-0440.json` |
