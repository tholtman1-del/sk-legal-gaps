# Batch V011 (verify, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V011`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2011-0373.txt` | 373/2011: ktorou sa vykonávajú niektoré ustanovenia zákona č. 309/2009 Z. z. o podpore obnoviteľných | `results/verify/2011-0373.json` |
| 2 | `2012-0284.txt` | 284/2012: o pravidlách pre predaj elektriny formou aukcií | `results/verify/2012-0284.json` |
| 3 | `2013-0358.txt` | 358/2013: ktorou sa ustanovuje postup a podmienky v oblasti zavádzania a prevádzky inteligentných me | `results/verify/2013-0358.json` |
| 4 | `2015-0424.txt` | 424/2015: o ďalšom vzdelávaní a preskúšaní mediátorov | `results/verify/2015-0424.json` |
| 5 | `2016-0015.txt` | 15/2016: ktorou sa ustanovuje spôsob výpočtu ročnej výroby tepla pri výrobe elektriny | `results/verify/2016-0015.json` |
| 6 | `2016-0110.txt` | 110/2016: o odbornej príprave na nadobudnutie odbornej spôsobilosti v športe | `results/verify/2016-0110.json` |
| 7 | `2018-0030.txt` | 30/2018: o doplňujúcej skúške | `results/verify/2018-0030.json` |
| 8 | `2018-0228.txt` | 228/2018: ktorou sa vykonáva zákon č. 382/2004 Z. z. o znalcoch, tlmočníkoch a prekladateľoch a o zm | `results/verify/2018-0228.json` |
