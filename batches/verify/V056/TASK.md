# Batch V056 (verify, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V056`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2011-0430.txt` | 430/2011: o požiadavkách na jadrovú bezpečnosť | `results/verify/2011-0430.json` |
| 2 | `2011-0475.txt` | 475/2011: ktorou sa ustanovujú podrobnosti o výberovom konaní na funkciu predsedu súdu | `results/verify/2011-0475.json` |
| 3 | `2021-0024.txt` | 24/2021: o vykonávaní pojednávaní, hlavných pojednávaní a verejných zasadnutí v čase mimoriadnej si | `results/verify/2021-0024.json` |
| 4 | `2021-0434.txt` | 434/2021: ktorou sa ustanovuje paušálna suma trov disciplinárneho konania | `results/verify/2021-0434.json` |
