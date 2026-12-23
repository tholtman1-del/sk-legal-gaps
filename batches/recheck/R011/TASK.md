# Batch R011 (recheck, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R011`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2016-0110.txt` | 110/2016: o odbornej príprave na nadobudnutie odbornej spôsobilosti v športe | `results/recheck/2016-0110.json` |
| 2 | `2003-0278.txt` | 278/2003: o systéme identifikácie a registrácie hovädzieho dobytka a označovaní hovädzieho mäsa a pr | `results/recheck/2003-0278.json` |
| 3 | `2012-0143.txt` | 143/2012: o chove nebezpečných živočíchov | `results/recheck/2012-0143.json` |
| 4 | `2026-0201.txt` | 201/2026: ktorou sa ustanovujú druhy záchranných činností a odborných činností | `results/recheck/2026-0201.json` |
| 5 | `2023-0003.txt` | 3/2023: ktorým sa ustanovujú pravidlá poskytovania podpory na neprojektové opatrenia Strategického | `results/recheck/2023-0003.json` |
| 6 | `2004-0319.txt` | 319/2004: ktorou sa ustanovujú zóny Pieninského národného parku | `results/recheck/2004-0319.json` |
| 7 | `2007-0055.txt` | 55/2007: ktorým sa ustanovujú požiadavky na uvádzanie sadiva zemiakov na trh | `results/recheck/2007-0055.json` |
| 8 | `2004-0384.txt` | 384/2004: o dostupnosti spotrebiteľských informácií o spotrebe paliva a o emisiách CO2 pri predaji a | `results/recheck/2004-0384.json` |
