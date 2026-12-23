# Batch R006 (recheck, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R006`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2023-0207.txt` | 207/2023: ktorou sa ustanovujú pravidlá pre fungovanie vnútorného trhu s elektrinou, obsahové náleži | `results/recheck/2023-0207.json` |
