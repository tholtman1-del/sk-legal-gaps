# Batch V049 (verify, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V049`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2018-0099.txt` | 99/2018: o zabezpečení radiačnej ochrany | `results/verify/2018-0099.json` |
| 2 | `2018-0101.txt` | 101/2018: ktorou sa ustanovujú podrobnosti o zabezpečení radiačnej ochrany pri vykonávaní lekárskeho | `results/verify/2018-0101.json` |
| 3 | `2018-0115.txt` | 115/2018: ktorým sa ustanovuje výška úhrad zdravotnej poisťovne za poskytovanie zubno-lekárskej poho | `results/verify/2018-0115.json` |
| 4 | `2022-0009.txt` | 9/2022: ktorou sa ustanovuje percento určené pre jednotlivé typy zdravotnej starostlivosti z celko | `results/verify/2022-0009.json` |
