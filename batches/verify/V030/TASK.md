# Batch V030 (verify, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V030`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2009-0434.txt` | 434/2009: ktorou sa vyhlasuje Chránené vtáčie územie Strážovské vrchy | `results/verify/2009-0434.json` |
| 2 | `2009-0436.txt` | 436/2009: ktorou sa vyhlasuje Chránené vtáčie územie Senianske rybníky | `results/verify/2009-0436.json` |
| 3 | `2009-0438.txt` | 438/2009: ktorou sa vyhlasuje Chránené vtáčie územie Laborecká vrchovina | `results/verify/2009-0438.json` |
