# Batch R032 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R032`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2025-0227.txt` | 227/2025: o bezpečnostných opatreniach | `results/recheck/2025-0227.json` |
| 2 | `2003-0309.txt` | 309/2003: ktorým sa ustanovujú podrobnosti o opatreniach na tlmenie afrického moru koní | `results/recheck/2003-0309.json` |
| 3 | `2004-0064.txt` | 64/2004: o chránených zónach | `results/recheck/2004-0064.json` |
| 4 | `2025-0226.txt` | 226/2025: ktorou sa ustanovujú podrobnosti o hláseniach | `results/recheck/2025-0226.json` |
| 5 | `1999-0111.txt` | 111/1999: ktorou sa územie Vihorlat ustanovuje za chránenú krajinnú oblasť | `results/recheck/1999-0111.json` |
| 6 | `2006-0055.txt` | 55/2006: o podrobnostiach v havarijnom plánovaní pre prípad nehody alebo havárie | `results/recheck/2006-0055.json` |
| 7 | `2011-0486.txt` | 486/2011: ktorou sa ustanovujú podrobnosti o podmienkach, postupoch a lehotách na uplatnenie ustanov | `results/recheck/2011-0486.json` |
| 8 | `2006-0532.txt` | 532/2006: o podrobnostiach na zabezpečenie stavebnotechnických požiadaviek a technických podmienok z | `results/recheck/2006-0532.json` |
| 9 | `2013-0152.txt` | 152/2013: o podmienkach poskytovania podpory v poľnohospodárstve formou prechodných vnútroštátnych p | `results/recheck/2013-0152.json` |
| 10 | `2008-0420.txt` | 420/2008: o určení limitov súm finančných prostriedkov na zabezpečenie štúdia v študijných programoc | `results/recheck/2008-0420.json` |
