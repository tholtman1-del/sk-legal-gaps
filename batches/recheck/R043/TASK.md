# Batch R043 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R043`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2007-0526.txt` | 526/2007: ktorou sa ustanovujú podrobnosti o požiadavkách na zotavovacie podujatia | `results/recheck/2007-0526.json` |
| 2 | `2004-0508.txt` | 508/2004: ktorou sa vykonáva § 27 zákona č. 220/2004 Z. z. o ochrane a využívaní poľnohospodárskej p | `results/recheck/2004-0508.json` |
| 3 | `2008-0075.txt` | 75/2008: ktorou sa ustanovujú pravidlá vykazovania, prepočtu a zaokrúhľovania peňažných súm v súvis | `results/recheck/2008-0075.json` |
| 4 | `2009-0012.txt` | 12/2009: o ochrane lesných pozemkov pri územnoplánovacej činnosti a pri ich vyňatí a obmedzení z pl | `results/recheck/2009-0012.json` |
| 5 | `2004-0315.txt` | 315/2004: ktorou sa ustanovuje rozsah a početnosť odberu vzoriek a požiadavky na rozsah a vykonávani | `results/recheck/2004-0315.json` |
| 6 | `2003-0305.txt` | 305/2003: o identifikácii a registrácii zvierat | `results/recheck/2003-0305.json` |
| 7 | `2003-0271.txt` | 271/2003: o počítačovej sieti spájajúcej veterinárne orgány (ANIMO) | `results/recheck/2003-0271.json` |
| 8 | `2009-0459.txt` | 459/2009: ktorou sa ustanovujú vyobrazenia štátnych vyznamenaní | `results/recheck/2009-0459.json` |
| 9 | `2013-0058.txt` | 58/2013: o odvodoch za odňatie a neoprávnený záber poľnohospodárskej pôdy | `results/recheck/2013-0058.json` |
| 10 | `2006-0162.txt` | 162/2006: o vlastnostiach, konkrétnych podmienkach prevádzkovania a o zabezpečení pravidelnej kontro | `results/recheck/2006-0162.json` |
