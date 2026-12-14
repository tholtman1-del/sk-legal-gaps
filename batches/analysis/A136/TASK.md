# Batch A136 (analysis, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A136`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2009-0009.txt` | 9/2009: ktorou sa vykonáva zákon o cestnej premávke a o zmene a doplnení niektorých zákonov | `results/analysis/2009-0009.json` |
| 2 | `2012-0059.txt` | 59/2012: ktorým sa ustanovuje zoznam nesamosprávnych území, ktoré v medzinárodných vzťahoch vystupu | `results/analysis/2012-0059.json` |
| 3 | `2016-0045.txt` | 45/2016: ktorou sa vykonáva zákon č. 93/2005 Z. z. o autoškolách a o zmene a doplnení niektorých zá | `results/analysis/2016-0045.json` |
