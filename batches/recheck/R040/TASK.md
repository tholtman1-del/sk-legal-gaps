# Batch R040 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R040`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2006-0684.txt` | 684/2006: ktorou sa ustanovujú podrobnosti o technických požiadavkách na návrh, projektovú dokumentá | `results/recheck/2006-0684.json` |
| 2 | `2009-0599.txt` | 599/2009: ktorou sa vykonávajú niektoré ustanovenia zákona o podpore obnoviteľných zdrojov energie a | `results/recheck/2009-0599.json` |
| 3 | `2015-0236.txt` | 236/2015: ktorým sa ustanovujú podrobnosti o technických požiadavkách na účinnosť teplovodných kotlo | `results/recheck/2015-0236.json` |
| 4 | `2008-0609.txt` | 609/2008: ktorým sa ustanovujú podrobnosti o zákaze používania niektorých látok s hormonálnym alebo  | `results/recheck/2008-0609.json` |
| 5 | `2001-0292.txt` | 292/2001: ktorou sa vyhlasujú národné prírodné pamiatky | `results/recheck/2001-0292.json` |
| 6 | `2025-0065.txt` | 65/2025: ktorou sa ustanovujú podrobnosti o kvalitatívnych ukazovateľoch služieb | `results/recheck/2025-0065.json` |
| 7 | `2004-0074.txt` | 74/2004: ktorým sa ustanovuje postup pre oznámenie o pozastavení zásielky alebo škodlivého organizm | `results/recheck/2004-0074.json` |
| 8 | `2016-0161.txt` | 161/2016: ktorou sa vykonávajú niektoré ustanovenia zákona č. 199/2004 Z. z. Colný zákon a o zmene a | `results/recheck/2016-0161.json` |
| 9 | `2004-0041.txt` | 41/2004: ktorým sa ustanovujú požiadavky na prípravu, uvádzanie na trh a používanie medikovaných kr | `results/recheck/2004-0041.json` |
| 10 | `2007-0534.txt` | 534/2007: o podrobnostiach o požiadavkách na zdroje elektromagnetického žiarenia a na limity expozíc | `results/recheck/2007-0534.json` |
