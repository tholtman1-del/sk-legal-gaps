# Batch A135 (analysis, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A135`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2013-0147.txt` | 147/2013: ktorou sa ustanovujú podrobnosti na zaistenie bezpečnosti a ochrany zdravia pri stavebných | `results/analysis/2013-0147.json` |
| 2 | `2002-0117.txt` | 117/2002: o minimálnych požiadavkách na bezpečnosť a ochranu zdravia zamestnancov pri banskej činnos | `results/analysis/2002-0117.json` |
| 3 | `2005-0416.txt` | 416/2005: o minimálnych zdravotných a bezpečnostných požiadavkách na ochranu zamestnancov pred rizik | `results/analysis/2005-0416.json` |
| 4 | `2006-0115.txt` | 115/2006: o minimálnych zdravotných a bezpečnostných požiadavkách na ochranu zamestnancov pred rizik | `results/analysis/2006-0115.json` |
