# Batch V055 (verify, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V055`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2002-0599.txt` | 599/2002: o náhradách za výkon funkcie prísediaceho | `results/verify/2002-0599.json` |
| 2 | `2004-0655.txt` | 655/2004: o odmenách a náhradách advokátov za poskytovanie právnych služieb | `results/verify/2004-0655.json` |
| 3 | `2005-0118.txt` | 118/2005: o náležitostiach rozvrhu práce | `results/verify/2005-0118.json` |
| 4 | `2005-0120.txt` | 120/2005: ktorou sa ustanovujú podrobnosti o používaní úradného odevu sudcami, prokurátormi a advoká | `results/verify/2005-0120.json` |
| 5 | `2005-0666.txt` | 666/2005: o Kancelárskom poriadku pre správcov | `results/verify/2005-0666.json` |
| 6 | `2008-0001.txt` | 1/2008: ktorou sa vykonáva zákon č. 517/2007 Z. z. o úžitkových vzoroch a o zmene a doplnení niekt | `results/verify/2008-0001.json` |
| 7 | `2010-0022.txt` | 22/2010: ktorou sa vydáva Spravovací poriadok pre katastrálne úrady a správy katastra | `results/verify/2010-0022.json` |
| 8 | `2011-0149.txt` | 149/2011: o pravidlách určovania počtu miest sudcov, zamestnancov súdov, voľných miest sudcov a rozd | `results/verify/2011-0149.json` |
