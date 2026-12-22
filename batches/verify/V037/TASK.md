# Batch V037 (verify, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V037`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2022-0019.txt` | 19/2022: ktorým sa vyhlasuje prírodná rezervácia Vydrica a jej ochranné pásmo | `results/verify/2022-0019.json` |
| 2 | `2026-0191.txt` | 191/2026: ktorým sa vyhlasuje Národný park Poloniny, jeho zóny a ochranné pásmo | `results/verify/2026-0191.json` |
