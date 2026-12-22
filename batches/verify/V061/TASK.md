# Batch V061 (verify, 2 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V061`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2023-0383.txt` | 383/2023: o záujme Slovenskej republiky udeliť národné vízum vybraným skupinám štátnych príslušníkov | `results/verify/2023-0383.json` |
| 2 | `2025-0160.txt` | 160/2025: o záujme Slovenskej republiky udeliť národné vízum vybraným skupinám štátnych príslušníkov | `results/verify/2025-0160.json` |
