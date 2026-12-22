# Batch V054 (verify, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V054`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2015-0324.txt` | 324/2015: o Kancelárskom poriadku pre notárov | `results/verify/2015-0324.json` |
| 2 | `2016-0322.txt` | 322/2016: o zložení, rozhodovaní, organizácii práce a postupe komisie pri vyhodnocovaní žiadostí o p | `results/verify/2016-0322.json` |
| 3 | `2025-0147.txt` | 147/2025: ktorou sa ustanovujú vzory žiadostí o poskytnutie právnej pomoci | `results/verify/2025-0147.json` |
