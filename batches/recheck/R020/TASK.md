# Batch R020 (recheck, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R020`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2013-0477.txt` | 477/2013: ktorou sa vykonáva zákon o pomocných prípravkoch v ochrane rastlín | `results/recheck/2013-0477.json` |
| 2 | `2008-0083.txt` | 83/2008: ktorou sa vykonáva zákon č. 254/1998 Z. z. o verejných prácach v znení zákona č. 260/2007  | `results/recheck/2008-0083.json` |
| 3 | `2023-0165.txt` | 165/2023: ktorým sa ustanovujú pravidlá poskytovania podpory na vykonávanie opatrení Strategického p | `results/recheck/2023-0165.json` |
