# Batch V051 (verify, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V051`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2005-0619.txt` | 619/2005: o podmienkach a postupe prokurátora pri konaní o dohode o uznaní viny a prijatí trestu | `results/verify/2005-0619.json` |
| 2 | `2005-0634.txt` | 634/2005: ktorou sa vykonávajú niektoré ustanovenia zákona č. 473/2005 Z. z. o poskytovaní služieb v | `results/verify/2005-0634.json` |
| 3 | `2006-0437.txt` | 437/2006: ktorou sa vydáva Poriadok výkonu väzby | `results/verify/2006-0437.json` |
| 4 | `2007-0570.txt` | 570/2007: ktorou sa ustanovuje minimálny rozsah a požiadavky horských aktivít, obsah tém a rozsah vs | `results/verify/2007-0570.json` |
| 5 | `2012-0007.txt` | 7/2012: ktorou sa ustanovujú podrobnosti o odbornej spôsobilosti na úseku civilnej ochrany obyvate | `results/verify/2012-0007.json` |
| 6 | `2016-0097.txt` | 97/2016: ktorou sa ustanovujú minimálny rozsah horských aktivít, obsaha rozsah vstupného testu, oso | `results/verify/2016-0097.json` |
| 7 | `2017-0301.txt` | 301/2017: o zložení, organizácii práce a postupe hodnotiacej komisie | `results/verify/2017-0301.json` |
| 8 | `2022-0275.txt` | 275/2022: o rozsahu vykonávania rozhodnutí, opatrení a úkonov trestného konania vo vyšetrovaní alebo | `results/verify/2022-0275.json` |
