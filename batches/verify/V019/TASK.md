# Batch V019 (verify, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V019`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2005-0110.txt` | 110/2005: ktorou sa vykonávajú niektoré ustanovenia zákona o ochrane druhov voľne žijúcich živočícho | `results/verify/2005-0110.json` |
| 2 | `2006-0051.txt` | 51/2006: ktorou sa ustanovujú podrobnosti o požiadavkách na zabezpečenie fyzickej ochrany | `results/verify/2006-0051.json` |
| 3 | `2006-0054.txt` | 54/2006: o evidencii a kontrole jadrových materiálov a o oznamovaní vybraných činností | `results/verify/2006-0054.json` |
| 4 | `2006-0058.txt` | 58/2006: ktorou sa ustanovujú podrobnosti o rozsahu, obsahu a spôsobe vyhotovovania dokumentácie ja | `results/verify/2006-0058.json` |
| 5 | `2007-0401.txt` | 401/2007: o technických podmienkach a požiadavkách na protipožiarnu bezpečnosť pri inštalácii a prev | `results/verify/2007-0401.json` |
| 6 | `2012-0364.txt` | 364/2012: ktorou sa vykonáva zákon č. 555/2005 Z. z. o energetickej hospodárnosti budov a o zmene a  | `results/verify/2012-0364.json` |
