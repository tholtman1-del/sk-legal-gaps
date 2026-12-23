# Batch R005 (recheck, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R005`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `1993-0261.txt` | 261/1993: o oslobodení nepeňažného vkladu od dovozného cla | `results/recheck/1993-0261.json` |
