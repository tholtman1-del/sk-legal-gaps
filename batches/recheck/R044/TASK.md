# Batch R044 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R044`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2006-0451.txt` | 451/2006: o odbornom lesnom hospodárovi | `results/recheck/2006-0451.json` |
| 2 | `2005-0328.txt` | 328/2005: ktorou sa určuje spôsob overovania hospodárnosti prevádzky sústavy tepelných zariadení, uk | `results/recheck/2005-0328.json` |
| 3 | `2017-0285.txt` | 285/2017: o identifikácii a registrácii včelstiev | `results/recheck/2017-0285.json` |
| 4 | `2009-0046.txt` | 46/2009: ktorým sa ustanovujú požiadavky na aerosólové rozprašovače | `results/recheck/2009-0046.json` |
| 5 | `2009-0215.txt` | 215/2009: ktorým sa ustanovujú výnimky na registráciu druhov a odrôd pestovaných rastlín, ktorým hro | `results/recheck/2009-0215.json` |
| 6 | `2025-0167.txt` | 167/2025: ktorou sa ustanovujú vzory žiadostí na podnikanie v tepelnej energetike | `results/recheck/2025-0167.json` |
| 7 | `2016-0151.txt` | 151/2016: ktorou sa ustanovujú podrobnosti o agrochemickom skúšaní pôd a o skladovaní a používaní hn | `results/recheck/2016-0151.json` |
| 8 | `2013-0229.txt` | 229/2013: ktorým sa zrušuje nariadenie vlády Slovenskej republiky č. 62/2009 Z. z., ktorým sa ustano | `results/recheck/2013-0229.json` |
| 9 | `2014-0378.txt` | 378/2014: ktorým sa zrušuje nariadenie vlády Slovenskej republiky č. 229/2003 Z. z., ktorým sa ustan | `results/recheck/2014-0378.json` |
| 10 | `1997-0224.txt` | 224/1997: ktorou sa ustanovujú podrobnosti o obsahu revitalizačného projektu | `results/recheck/1997-0224.json` |
