# Batch V057 (verify, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V057`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `1998-0403.txt` | 403/1998: o zmene názvu obce Starý Smokovec a o zmene nariadenia vlády Slovenskej republiky č. 258/1 | `results/verify/1998-0403.json` |
| 2 | `2004-0611.txt` | 611/2004: ktorou sa ustanovujú podrobnosti o priebehu odbornej skúšky, podrobnosti o priebehu skúšky | `results/verify/2004-0611.json` |
| 3 | `2009-0300.txt` | 300/2009: ktorou sa vykonáva zákon Národnej rady Slovenskej republiky č. 215/1995 Z. z. o geodézii a | `results/verify/2009-0300.json` |
| 4 | `2011-0021.txt` | 21/2011: ktorou sa ustanovujú podrobnosti o zložení, rozhodovaní, organizácii práce a postupe komis | `results/verify/2011-0021.json` |
| 5 | `2016-0261.txt` | 261/2016: o metodike na výpočet podielu uznaného športu na rok 2017 | `results/verify/2016-0261.json` |
| 6 | `2024-0232.txt` | 232/2024: ktorým sa ustanovuje výška úhrady diaľničnej známky za užívanie vymedzených úsekov diaľnic | `results/verify/2024-0232.json` |
