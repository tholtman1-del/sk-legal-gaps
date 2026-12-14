# Batch A134 (analysis, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A134`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2016-0019.txt` | 19/2016: ktorou sa vykonávajú niektoré ustanovenia zákona č. 488/2013 Z. z. o diaľničnej známke a o | `results/analysis/2016-0019.json` |
| 2 | `2010-0205.txt` | 205/2010: o určených technických zariadeniach a určených činnostiach a činnostiach na určených techn | `results/analysis/2010-0205.json` |
| 3 | `2010-0245.txt` | 245/2010: o odbornej spôsobilosti, zdravotnej spôsobilosti a psychickej spôsobilosti osôb pri prevád | `results/analysis/2010-0245.json` |
| 4 | `2010-0350.txt` | 350/2010: o stavebnom a technickom poriadku dráh | `results/analysis/2010-0350.json` |
