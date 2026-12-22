# Batch V036 (verify, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V036`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2015-0371.txt` | 371/2015: ktorou sa vykonávajú niektoré ustanovenia zákona o odpadoch | `results/verify/2015-0371.json` |
| 2 | `2015-0373.txt` | 373/2015: o rozšírenej zodpovednosti výrobcov vyhradených výrobkov a o nakladaní s vyhradenými prúdm | `results/verify/2015-0373.json` |
| 3 | `2016-0207.txt` | 207/2016: ktorou sa ustanovujú podrobnosti výkonu rozhodnutia vo veciach maloletých | `results/verify/2016-0207.json` |
| 4 | `2019-0115.txt` | 115/2019: ktorou sa vykonávajú niektoré ustanovenia zákona č. 112/2018 Z. z. o sociálnej ekonomike a | `results/verify/2019-0115.json` |
