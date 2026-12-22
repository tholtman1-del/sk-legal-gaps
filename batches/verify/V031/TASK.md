# Batch V031 (verify, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V031`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2009-0439.txt` | 439/2009: ktorou sa vyhlasuje Chránené vtáčie územie Muránska planina – Stolica | `results/verify/2009-0439.json` |
| 2 | `2010-0189.txt` | 189/2010: ktorou sa vyhlasuje Chránené vtáčie územie Nízke Tatry | `results/verify/2010-0189.json` |
| 3 | `2010-0192.txt` | 192/2010: ktorou sa vyhlasuje Chránené vtáčie územie Slovenský kras | `results/verify/2010-0192.json` |
