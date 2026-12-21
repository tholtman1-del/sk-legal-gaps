# Batch A040 (analysis, 5 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A040`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2006-0169.txt` | 169/2006: o konkrétnych vlastnostiach stabilného hasiaceho zariadenia a polostabilného hasiaceho zar | `results/analysis/2006-0169.json` |
| 2 | `2008-0478.txt` | 478/2008: o vlastnostiach, konkrétnych podmienkach prevádzkovania a zabezpečenia pravidelnej kontrol | `results/analysis/2008-0478.json` |
| 3 | `2002-0055.txt` | 55/2002: ktorou sa určujú sídla a územné obvody krajských riaditeľstiev Hasičského a záchranného zb | `results/analysis/2002-0055.json` |
| 4 | `2019-0168.txt` | 168/2019: ktorou sa vykonávajú niektoré ustanovenia zákona č. 35/2019 Z. z. o finančnej správe a o z | `results/analysis/2019-0168.json` |
| 5 | `2004-0755.txt` | 755/2004: ktorým sa ustanovuje výška neregulovaných platieb, výška poplatkov a podrobnosti súvisiace | `results/analysis/2004-0755.json` |
