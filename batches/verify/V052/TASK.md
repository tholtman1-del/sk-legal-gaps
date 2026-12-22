# Batch V052 (verify, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V052`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2025-0067.txt` | 67/2025: ktorým sa dočasne obnovuje kontrola hraníc na vnútorných hraniciach Slovenskej republiky s | `results/verify/2025-0067.json` |
| 2 | `2025-0106.txt` | 106/2025: ktorým sa predlžuje dočasné obnovenie kontroly hraníc na vnútorných hraniciach Slovenskej  | `results/verify/2025-0106.json` |
| 3 | `2026-0171.txt` | 171/2026: o zrážkach z čistej pracovnej odmeny obvinených a odsúdených a určení zrážok na úhradu tro | `results/verify/2026-0171.json` |
