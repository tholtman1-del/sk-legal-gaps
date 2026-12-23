# Batch R034 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R034`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2003-0288.txt` | 288/2003: o hlásení chorôb zvierat | `results/recheck/2003-0288.json` |
| 2 | `2011-0489.txt` | 489/2011: o podmienkach a postupoch pri evidencii a kontrolách aplikačných zariadení | `results/recheck/2011-0489.json` |
| 3 | `2011-0524.txt` | 524/2011: ktorou sa ustanovujú podrobnosti o postupe pri povoľovaní sprístupňovania banských diel a  | `results/recheck/2011-0524.json` |
| 4 | `2023-0173.txt` | 173/2023: o kvalifikačných predpokladoch pedagogických zamestnancov a odborných zamestnancov | `results/recheck/2023-0173.json` |
| 5 | `2006-0435.txt` | 435/2006: o podmienkach poskytovania platieb na agroenvironmentálne opatrenia | `results/recheck/2006-0435.json` |
| 6 | `2009-0380.txt` | 380/2009: ktorým sa ustanovujú pravidlá na vykonávanie úradných kontrol krmív | `results/recheck/2009-0380.json` |
| 7 | `2015-0365.txt` | 365/2015: ktorou sa ustanovuje Katalóg odpadov | `results/recheck/2015-0365.json` |
| 8 | `2012-0283.txt` | 283/2012: ktorou sa ustanovuje cenová regulácia za dodávku elektriny malému podniku | `results/recheck/2012-0283.json` |
| 9 | `2012-0016.txt` | 16/2012: o identifikácii a registrácii koňovitých zvierat | `results/recheck/2012-0016.json` |
| 10 | `2022-0323.txt` | 323/2022: ktorou sa ustanovuje cenová regulácia výroby, distribúcie a dodávky pitnej vody verejným v | `results/recheck/2022-0323.json` |
