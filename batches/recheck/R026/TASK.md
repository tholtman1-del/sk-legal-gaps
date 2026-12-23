# Batch R026 (recheck, 7 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R026`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2007-0051.txt` | 51/2007: ktorým sa ustanovujú požiadavky na uvádzanie osiva olejnín a priadnych rastlín na trh | `results/recheck/2007-0051.json` |
| 2 | `2007-0057.txt` | 57/2007: ktorým sa ustanovujú požiadavky na uvádzanie osiva obilnín na trh | `results/recheck/2007-0057.json` |
| 3 | `2012-0063.txt` | 63/2012: o spôsobe výpočtu a náhrade čistých nákladov univerzálnej služby | `results/recheck/2012-0063.json` |
| 4 | `2003-0277.txt` | 277/2003: o opatreniach na kontrolu afrického moru ošípaných | `results/recheck/2003-0277.json` |
| 5 | `2009-0330.txt` | 330/2009: o zariadení školského stravovania | `results/recheck/2009-0330.json` |
| 6 | `2003-0290.txt` | 290/2003: o požiadavkách na zdravie zvierat pri premiestňovaní spermy hovädzieho dobytka, pri jej vý | `results/recheck/2003-0290.json` |
| 7 | `2007-0049.txt` | 49/2007: ktorým sa ustanovujú požiadavky na uvádzanie množiteľského materiálu viniča na trh | `results/recheck/2007-0049.json` |
