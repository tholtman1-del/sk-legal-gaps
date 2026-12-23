# Batch R045 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R045`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2023-0401.txt` | 401/2023: o riadení projektov a zmenových požiadaviek v prevádzke informačných technológií verejnej  | `results/recheck/2023-0401.json` |
| 2 | `2004-0488.txt` | 488/2004: ktorým sa ustanovujú požiadavky na zabezpečenie zdravotnej starostlivosti poskytovanej na  | `results/recheck/2004-0488.json` |
| 3 | `2008-0345.txt` | 345/2008: ktorým sa zrušuje nariadenie vlády Slovenskej republiky č. 86/2005 Z. z. o klasifikácii su | `results/recheck/2008-0345.json` |
| 4 | `2006-0387.txt` | 387/2006: o požiadavkách na zaistenie bezpečnostného a zdravotného označenia pri práci | `results/recheck/2006-0387.json` |
| 5 | `2011-0477.txt` | 477/2011: ktorou sa ustanovujú podrobnosti o identifikácii rizík produktu a rizík výrobcu produktu a | `results/recheck/2011-0477.json` |
| 6 | `2000-0002.txt` | 2/2000: ktorou sa vyhlasuje prírodný zdroj minerálnej vody v obci Budiš a v obci Trenčianske Mitic | `results/recheck/2000-0002.json` |
| 7 | `2012-0019.txt` | 19/2012: o identifikácii a registrácii spoločenských zvierat | `results/recheck/2012-0019.json` |
| 8 | `2026-0111.txt` | 111/2026: ktorou sa ustanovujú sektorové bezpečnostné opatrenia v pôsobnosti Ministerstva dopravy Sl | `results/recheck/2026-0111.json` |
| 9 | `2012-0436.txt` | 436/2012: ktorou sa ustanovujú podrobnosti o požiadavkách na ochranu zvierat používaných na vedecké  | `results/recheck/2012-0436.json` |
| 10 | `2021-0158.txt` | 158/2021: ktorou sa ustanovuje vzor formulára na vykonanie testu proporcionality v oblasti regulácie | `results/recheck/2021-0158.json` |
