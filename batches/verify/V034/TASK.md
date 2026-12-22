# Batch V034 (verify, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V034`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2020-0159.txt` | 159/2020: ktorým sa vyhlasuje chránený areál Nesvadské piesky | `results/verify/2020-0159.json` |
