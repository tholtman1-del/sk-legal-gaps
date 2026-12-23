# Batch V070 (verify, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V070`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2012-0124.txt` | 124/2012: ktorou sa vykonáva zákon č. 56/2012 Z. z. o cestnej doprave | `results/verify/2012-0124.json` |
| 2 | `2014-0286.txt` | 286/2014: ktorou sa ustanovujú podrobnosti o technickej spôsobilosti námornej jachty a o odbornej sp | `results/verify/2014-0286.json` |
| 3 | `2021-0423.txt` | 423/2021: ktorou sa ustanovujú podrobnosti o kvalifikačných predpokladoch člena posádky plavidla vyk | `results/verify/2021-0423.json` |
| 4 | `2022-0060.txt` | 60/2022: ktorým sa ustanovujú lety oslobodené od odplaty za použitie verejného letiska a za poskyto | `results/verify/2022-0060.json` |
