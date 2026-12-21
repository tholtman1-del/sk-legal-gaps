# Batch V003 (verify, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V003`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `1993-0076.txt` | 76/1993: ktorým sa upravujú podmienky a spôsob poskytovania prostriedkov Štátneho fondu ochrany a z | `results/verify/1993-0076.json` |
| 2 | `1993-0119.txt` | 119/1993: o niektorých opatreniach na dofinancovanie družstevnej a individuálnej bytovej výstavby | `results/verify/1993-0119.json` |
| 3 | `1996-0157.txt` | 157/1996: ktorou sa vykonáva zákon Národnej rady Slovenskej republiky o niektorých opatreniach na us | `results/verify/1996-0157.json` |
| 4 | `1999-0044.txt` | 44/1999: ktorou sa vykonáva zákon o zákaze chemických zbraní a o zmene a doplnení niektorých zákono | `results/verify/1999-0044.json` |
| 5 | `2000-0453.txt` | 453/2000: ktorou sa vykonávajú niektoré ustanovenia stavebného zákona | `results/verify/2000-0453.json` |
| 6 | `2001-0316.txt` | 316/2001: o rozvojových programoch poľnohospodárstva a vidieka | `results/verify/2001-0316.json` |
| 7 | `2002-0652.txt` | 652/2002: o vykonávaní odbornej prípravy potrebnej na vydanie povolenia na prevádzkovanie liehovarní | `results/verify/2002-0652.json` |
| 8 | `2003-0124.txt` | 124/2003: ktorou sa ustanovujú podrobnosti o odbornej spôsobilosti na prevádzkovanie verejných vodov | `results/verify/2003-0124.json` |
