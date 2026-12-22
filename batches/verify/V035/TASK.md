# Batch V035 (verify, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V035`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2021-0170.txt` | 170/2021: ktorou sa vykonáva zákon č. 543/2002 Z. z. o ochrane prírody a krajiny v znení neskorších  | `results/verify/2021-0170.json` |
