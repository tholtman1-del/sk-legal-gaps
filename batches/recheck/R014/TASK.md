# Batch R014 (recheck, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R014`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2004-0094.txt` | 94/2004: ktorou sa ustanovujú technické požiadavky na protipožiarnu bezpečnosť pri výstavbe a pri u | `results/recheck/2004-0094.json` |
| 2 | `2018-0381.txt` | 381/2018: ktorou sa vykonáva zákon č. 216/2018 Z. z. o rybárstve a o doplnení zákona č. 455/1991 Zb. | `results/recheck/2018-0381.json` |
| 3 | `2009-0347.txt` | 347/2009: o poskytovaní dočasnej štátnej pomoci pre pestovateľov cukrovej repy | `results/recheck/2009-0347.json` |
| 4 | `2007-0542.txt` | 542/2007: o podrobnostiach o ochrane zdravia pred fyzickou záťažou pri práci, psychickou pracovnou z | `results/recheck/2007-0542.json` |
| 5 | `2008-0191.txt` | 191/2008: ktorou sa ustanovujú podrobnosti o osobitnom kvalifikačnom predpoklade na výkon štátnej sp | `results/recheck/2008-0191.json` |
| 6 | `2011-0216.txt` | 216/2011: ktorou sa ustanovuje cenová regulácia v plynárenstve | `results/recheck/2011-0216.json` |
