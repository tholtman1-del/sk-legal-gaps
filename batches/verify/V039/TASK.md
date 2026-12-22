# Batch V039 (verify, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V039`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2004-0384.txt` | 384/2004: o dostupnosti spotrebiteľských informácií o spotrebe paliva a o emisiách CO2 pri predaji a | `results/verify/2004-0384.json` |
| 2 | `2011-0360.txt` | 360/2011: ktorým sa ustanovujú hygienické požiadavky na priamy predaj a dodávanie malého množstva pr | `results/verify/2011-0360.json` |
| 3 | `2011-0385.txt` | 385/2011: ktorou sa vykonávajú niektoré ustanovenia zákona č. 179/2011 Z. z. o hospodárskej mobilizá | `results/verify/2011-0385.json` |
| 4 | `2011-0473.txt` | 473/2011: ktorou sa ustanovujú podrobnosti o predaji životne dôležitých výrobkov alebo životne dôlež | `results/verify/2011-0473.json` |
| 5 | `2012-0298.txt` | 298/2012: o systéme identifikácie a sledovateľnosti výbušnín na civilné použitie | `results/verify/2012-0298.json` |
| 6 | `2012-0425.txt` | 425/2012: o produktoch rybolovu a výrobkoch z nich | `results/verify/2012-0425.json` |
| 7 | `2014-0164.txt` | 164/2014: o podmienkach používania dobrovoľného označovania potravín obsahujúcich glykozidy steviolu | `results/verify/2014-0164.json` |
| 8 | `2015-0243.txt` | 243/2015: o požiadavkách na označovanie potravín | `results/verify/2015-0243.json` |
