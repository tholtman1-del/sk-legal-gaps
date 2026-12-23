# Batch R019 (recheck, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R019`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2023-0131.txt` | 131/2023: ktorou sa zakazuje vstup vybraných poľnohospodárskych produktov a potravín z Ukrajiny aleb | `results/recheck/2023-0131.json` |
| 2 | `2026-0112.txt` | 112/2026: o označovaní materiálov použitých v hlavných častiach obuvi | `results/recheck/2026-0112.json` |
| 3 | `2023-0364.txt` | 364/2023: ktorou sa zakazuje vstup vybraných poľnohospodárskych produktov a potravín z Ukrajiny aleb | `results/recheck/2023-0364.json` |
| 4 | `2005-0199.txt` | 199/2005: o ochranných opatreniach proti zavlečeniu a rozširovaniu organizmov škodlivých pre rastlin | `results/recheck/2005-0199.json` |
| 5 | `2009-0344.txt` | 344/2009: ktorou sa vykonáva zákon o poľovníctve | `results/recheck/2009-0344.json` |
| 6 | `2025-0251.txt` | 251/2025: o výkone štátneho požiarneho dozoru vo výstavbe | `results/recheck/2025-0251.json` |
