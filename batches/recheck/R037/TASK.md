# Batch R037 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R037`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2015-0366.txt` | 366/2015: o evidenčnej povinnosti a ohlasovacej povinnosti | `results/recheck/2015-0366.json` |
| 2 | `2012-0278.txt` | 278/2012: ktorou sa ustanovujú štandardy kvality uskladňovania plynu, prepravy plynu, distribúcie pl | `results/recheck/2012-0278.json` |
| 3 | `2005-0501.txt` | 501/2005: o liekovej knižke pacienta | `results/recheck/2005-0501.json` |
| 4 | `2025-0421.txt` | 421/2025: ktorou sa ustanovuje finančný limit pre nadlimitnú zákazku, finančný limit pre nadlimitnú  | `results/recheck/2025-0421.json` |
| 5 | `2022-0333.txt` | 333/2022: o sadzobníku úhrad za činnosť osvedčujúcej osoby | `results/recheck/2022-0333.json` |
| 6 | `2004-0448.txt` | 448/2004: ktorým sa ustanovujú podrobnosti označovania krištáľového skla a metódy skúšania jeho zlož | `results/recheck/2004-0448.json` |
| 7 | `2006-0391.txt` | 391/2006: o minimálnych bezpečnostných a zdravotných požiadavkách na pracovisko | `results/recheck/2006-0391.json` |
| 8 | `2011-0359.txt` | 359/2011: ktorým sa ustanovujú požiadavky na niektoré potravinárske prevádzkarne a na malé množstvá | `results/recheck/2011-0359.json` |
| 9 | `2018-0195.txt` | 195/2018: ktorým sa ustanovujú podmienky na poskytnutie investičnej pomoci, maximálna intenzita inve | `results/recheck/2018-0195.json` |
| 10 | `2024-0054.txt` | 54/2024: ktorou sa ustanovujú vzory formulárov používané informačným systémom územného plánovania a | `results/recheck/2024-0054.json` |
