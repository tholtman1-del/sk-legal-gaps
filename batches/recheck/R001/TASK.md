# Batch R001 (recheck, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R001`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `1998-0368.txt` | 368/1998: ktorou sa ustanovujú podrobnosti o rozsahu údajov, postupe pri ich poskytovaní a o spôsobe | `results/recheck/1998-0368.json` |
| 2 | `1998-0366.txt` | 366/1998: ktorou sa ustanovujú podrobnosti o kvalifikačných predpokladoch, výučbe a rozsahu skúšky z | `results/recheck/1998-0366.json` |
| 3 | `2021-0170.txt` | 170/2021: ktorou sa vykonáva zákon č. 543/2002 Z. z. o ochrane prírody a krajiny v znení neskorších  | `results/recheck/2021-0170.json` |
