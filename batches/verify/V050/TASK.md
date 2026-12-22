# Batch V050 (verify, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V050`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2025-0064.txt` | 64/2025: o rozdelení výdavkov verejného zdravotného poistenia podľa jednotlivých typov zdravotnej s | `results/verify/2025-0064.json` |
| 2 | `2026-0038.txt` | 38/2026: o protipožiarnej bezpečnosti pri používaní horľavých kvapalín | `results/verify/2026-0038.json` |
