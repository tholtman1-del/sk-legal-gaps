# Batch V033 (verify, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V033`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2014-0007.txt` | 7/2014: o podrobnostiach o obsahu žiadosti o vyplatenie finančnej náhrady, spôsobe výpočtu finančn | `results/verify/2014-0007.json` |
| 2 | `2015-0145.txt` | 145/2015: ktorým sa vyhlasuje Chránené vtáčie územie Záhorské Pomoravie | `results/verify/2015-0145.json` |
