# Batch R050 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R050`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2001-0413.txt` | 413/2001: ktorou sa vykonáva zákon o povinnom zmluvnom poistení zodpovednosti za škodu spôsobenú pre | `results/recheck/2001-0413.json` |
| 2 | `2006-0057.txt` | 57/2006: ktorou sa ustanovujú podrobnosti o požiadavkách pri preprave rádioaktívnych materiálov | `results/recheck/2006-0057.json` |
| 3 | `2023-0339.txt` | 339/2023: o pedagogickej dokumentácii a ďalšej dokumentácii | `results/recheck/2023-0339.json` |
| 4 | `2022-0385.txt` | 385/2022: o jednotnom formáte elektronickej správy a elektronickej doručenky | `results/recheck/2022-0385.json` |
| 5 | `2014-0024.txt` | 24/2014: o pekárskych výrobkoch, cukrárskych výrobkoch a cestovinách | `results/recheck/2014-0024.json` |
| 6 | `2012-0114.txt` | 114/2012: ktorou sa ustanovujú podrobnosti o spôsobe označenia územia vojenského obvodu a jeho častí | `results/recheck/2012-0114.json` |
| 7 | `2019-0207.txt` | 207/2019: ktorou sa ustanovuje spôsob určenia výšky nájomného k lesným pozemkom za hospodárenie v le | `results/recheck/2019-0207.json` |
| 8 | `2025-0274.txt` | 274/2025: o počte prioritných okresov, o výpočte ukazovateľa regionálneho rozvoja a zverejňovaných ú | `results/recheck/2025-0274.json` |
| 9 | `2008-0324.txt` | 324/2008: o základnej umeleckej škole | `results/recheck/2008-0324.json` |
| 10 | `2020-0244.txt` | 244/2020: ktorým sa vyhlasuje chránený areál Marcelovské piesky | `results/recheck/2020-0244.json` |
