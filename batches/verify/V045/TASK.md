# Batch V045 (verify, 7 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V045`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2016-0084.txt` | 84/2016: ktorou sa ustanovujú určujúce znaky jednotlivých druhov zdravotníckych zariadení | `results/verify/2016-0084.json` |
| 2 | `2017-0225.txt` | 225/2017: o minimálnych požiadavkách na personálne zabezpečenie a materiálno-technické vybavenie zdr | `results/verify/2017-0225.json` |
| 3 | `2019-0444.txt` | 444/2019: o minimálnych požiadavkách na interný systém hodnotenia bezpečnosti pacienta | `results/verify/2019-0444.json` |
| 4 | `2020-0042.txt` | 42/2020: ktorou sa ustanovujú podrobnosti o koordinátoroch odberového programu a transplantačného p | `results/verify/2020-0042.json` |
| 5 | `2023-0358.txt` | 358/2023: ktorou sa ustanovujú podrobnosti o používaní obmedzovacích prostriedkov a vedení registra  | `results/verify/2023-0358.json` |
| 6 | `2023-0531.txt` | 531/2023: o kategorizácii ústavnej zdravotnej starostlivosti | `results/verify/2023-0531.json` |
| 7 | `2024-0208.txt` | 208/2024: ktorou sa určuje rozsah ošetrovateľskej praxe poskytovanej sestrou samostatne, samostatne  | `results/verify/2024-0208.json` |
