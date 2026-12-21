# Batch A148 (analysis, 5 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A148`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2020-0104.txt` | 104/2020: o rozsahu a osobitných podmienkach uplatňovania opatrení v oblasti dane z príjmov v súvisl | `results/analysis/2020-0104.json` |
| 2 | `2000-0364.txt` | 364/2000: o postupe pri prevode majetku štátu na iné osoby, ktorý je v správe Ministerstva pre správ | `results/analysis/2000-0364.json` |
| 3 | `2013-0138.txt` | 138/2013: o úhradách za niektoré úkony Puncového úradu Slovenskej republiky | `results/analysis/2013-0138.json` |
| 4 | `2020-0441.txt` | 441/2020: ktorou sa ustanovujú normy strát minerálneho oleja a spôsob ich výpočtu | `results/analysis/2020-0441.json` |
| 5 | `2018-0131.txt` | 131/2018: ktorou sa ustanovujú podrobnosti v oblasti schvaľovania vozidiel | `results/analysis/2018-0131.json` |
