# Batch R023 (recheck, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R023`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2021-0538.txt` | 538/2021: ktorou sa ustanovuje zoznam zdravotných výkonov pre klasifikačný systém diagnosticko-terap | `results/recheck/2021-0538.json` |
| 2 | `2014-0344.txt` | 344/2014: ktorou sa upravujú podrobnosti o odbornej spôsobilosti pri prácach s výbušninami, výbušným | `results/recheck/2014-0344.json` |
| 3 | `2006-0453.txt` | 453/2006: o hospodárskej úprave lesov a o ochrane lesa | `results/recheck/2006-0453.json` |
| 4 | `2006-0438.txt` | 438/2006: o nežiaducich látkach v krmivách a o iných ukazovateľoch bezpečnosti a použiteľnosti krmív | `results/recheck/2006-0438.json` |
| 5 | `2010-0501.txt` | 501/2010: ktorou sa ustanovujú podrobnosti o produkcii lesného reprodukčného materiálu a jeho uvádza | `results/recheck/2010-0501.json` |
| 6 | `2003-0314.txt` | 314/2003: o zavedení opatrení na tlmenie pseudomoru hydiny | `results/recheck/2003-0314.json` |
