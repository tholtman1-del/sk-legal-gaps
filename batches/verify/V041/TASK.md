# Batch V041 (verify, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V041`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2003-0258.txt` | 258/2003: ktorou sa vykonáva zákon o environmentálnom označovaní produktov | `results/verify/2003-0258.json` |
| 2 | `2003-0516.txt` | 516/2003: o technickom postupe pri znehodnocovaní, ničení a výrobe rezov strelnej zbrane a streliva  | `results/verify/2003-0516.json` |
| 3 | `2004-0094.txt` | 94/2004: ktorou sa ustanovujú technické požiadavky na protipožiarnu bezpečnosť pri výstavbe a pri u | `results/verify/2004-0094.json` |
| 4 | `2008-0406.txt` | 406/2008: o zložení, rozhodovaní, organizácii práce a postupe komisie na posudzovanie podmienok v sp | `results/verify/2008-0406.json` |
| 5 | `2011-0229.txt` | 229/2011: o postupe pri posudzovaní zdravotnej spôsobilosti a psychickej spôsobilosti na držanie ale | `results/verify/2011-0229.json` |
| 6 | `2024-0146.txt` | 146/2024: ktorou sa ustanovuje rozsah ekonomicky oprávnených nákladov vyvolaných odpojením sa odbera | `results/verify/2024-0146.json` |
