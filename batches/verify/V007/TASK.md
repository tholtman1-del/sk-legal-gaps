# Batch V007 (verify, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V007`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2022-0327.txt` | 327/2022: o niektorých opatreniach v súvislosti so štátnou podporou nájomného bývania | `results/verify/2022-0327.json` |
| 2 | `2022-0368.txt` | 368/2022: o zozname telefónnych čísel na vyjadrenie nesúhlasu s volaním na priamy marketing | `results/verify/2022-0368.json` |
| 3 | `2022-0431.txt` | 431/2022: o podrobnostiach prenositeľnosti čísla | `results/verify/2022-0431.json` |
| 4 | `2022-0474.txt` | 474/2022: ktorou sa ustanovuje minimálna rýchlosť prenosu dát v oboch smeroch | `results/verify/2022-0474.json` |
| 5 | `2023-0003.txt` | 3/2023: ktorým sa ustanovujú pravidlá poskytovania podpory na neprojektové opatrenia Strategického | `results/verify/2023-0003.json` |
| 6 | `2023-0120.txt` | 120/2023: ktorým sa ustanovujú pravidlá predkladania žiadostí a znižovania priamych podpôr Strategic | `results/verify/2023-0120.json` |
