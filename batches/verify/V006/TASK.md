# Batch V006 (verify, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V006`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2012-0143.txt` | 143/2012: o chove nebezpečných živočíchov | `results/verify/2012-0143.json` |
| 2 | `2012-0148.txt` | 148/2012: ktorou sa ustanovujú podrobnosti o výnimkách pri zbere, preprave a odstraňovaní vedľajších | `results/verify/2012-0148.json` |
| 3 | `2012-0178.txt` | 178/2012: o identifikácii, registrácii a podmienkach farmového chovu zveri | `results/verify/2012-0178.json` |
| 4 | `2012-0432.txt` | 432/2012: ktorým sa ustanovujú požiadavky na ochranu zvierat počas usmrcovania | `results/verify/2012-0432.json` |
| 5 | `2016-0215.txt` | 215/2016: ktorou sa ustanovujú podrobnosti o obhospodarovaní poľnohospodárskej pôdy v zraniteľných o | `results/verify/2016-0215.json` |
| 6 | `2018-0381.txt` | 381/2018: ktorou sa vykonáva zákon č. 216/2018 Z. z. o rybárstve a o doplnení zákona č. 455/1991 Zb. | `results/verify/2018-0381.json` |
| 7 | `2020-0283.txt` | 283/2020: o podrobnostiach o ochrane spoločenských zvierat, požiadavkách na odchyt túlavých zvierat  | `results/verify/2020-0283.json` |
| 8 | `2022-0291.txt` | 291/2022: ktorou sa ustanovujú prevádzkové podmienky pre amatérske stanice | `results/verify/2022-0291.json` |
