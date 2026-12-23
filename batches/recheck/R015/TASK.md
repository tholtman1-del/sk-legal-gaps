# Batch R015 (recheck, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R015`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2010-0269.txt` | 269/2010: ktorým sa ustanovujú požiadavky na dosiahnutie dobrého stavu vôd | `results/recheck/2010-0269.json` |
| 2 | `2007-0056.txt` | 56/2007: ktorým sa ustanovujú požiadavky na uvádzanie množiteľského materiálu okrasných rastlín na  | `results/recheck/2007-0056.json` |
| 3 | `2007-0054.txt` | 54/2007: ktorým sa ustanovujú požiadavky na uvádzanie sadiva a sadeníc zelenín na trh | `results/recheck/2007-0054.json` |
| 4 | `1999-0044.txt` | 44/1999: ktorou sa vykonáva zákon o zákaze chemických zbraní a o zmene a doplnení niektorých zákono | `results/recheck/1999-0044.json` |
| 5 | `2018-0228.txt` | 228/2018: ktorou sa vykonáva zákon č. 382/2004 Z. z. o znalcoch, tlmočníkoch a prekladateľoch a o zm | `results/recheck/2018-0228.json` |
| 6 | `2012-0148.txt` | 148/2012: ktorou sa ustanovujú podrobnosti o výnimkách pri zbere, preprave a odstraňovaní vedľajších | `results/recheck/2012-0148.json` |
| 7 | `2004-0153.txt` | 153/2004: ktorým sa ustanovujú záväzné limity a termíny pre rozsah opätovného použitia častí starých | `results/recheck/2004-0153.json` |
| 8 | `2011-0360.txt` | 360/2011: ktorým sa ustanovujú hygienické požiadavky na priamy predaj a dodávanie malého množstva pr | `results/recheck/2011-0360.json` |
