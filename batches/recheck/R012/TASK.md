# Batch R012 (recheck, 7 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R012`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2012-0432.txt` | 432/2012: ktorým sa ustanovujú požiadavky na ochranu zvierat počas usmrcovania | `results/recheck/2012-0432.json` |
| 2 | `2003-0124.txt` | 124/2003: ktorou sa ustanovujú podrobnosti o odbornej spôsobilosti na prevádzkovanie verejných vodov | `results/recheck/2003-0124.json` |
| 3 | `2004-0534.txt` | 534/2004: ktorým sa ustanovujú princípy organizácie veterinárnych kontrol produktov vstupujúcich na  | `results/recheck/2004-0534.json` |
| 4 | `2023-0208.txt` | 208/2023: ktorou sa ustanovujú pravidlá pre fungovanie vnútorného trhu s plynom, obsahové náležitost | `results/recheck/2023-0208.json` |
| 5 | `2004-0755.txt` | 755/2004: ktorým sa ustanovuje výška neregulovaných platieb, výška poplatkov a podrobnosti súvisiace | `results/recheck/2004-0755.json` |
| 6 | `2002-0652.txt` | 652/2002: o vykonávaní odbornej prípravy potrebnej na vydanie povolenia na prevádzkovanie liehovarní | `results/recheck/2002-0652.json` |
| 7 | `2012-0178.txt` | 178/2012: o identifikácii, registrácii a podmienkach farmového chovu zveri | `results/recheck/2012-0178.json` |
