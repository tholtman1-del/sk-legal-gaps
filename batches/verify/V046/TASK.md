# Batch V046 (verify, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V046`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2013-0448.txt` | 448/2013: ktorou sa ustanovuje index rizika nákladov na zdravotnú starostlivosť na rok 2014 | `results/verify/2013-0448.json` |
| 2 | `2018-0159.txt` | 159/2018: o podrobnostiach o vykazovaní preddavkov na poistné na verejné zdravotné poistenie a o roč | `results/verify/2018-0159.json` |
| 3 | `2022-0461.txt` | 461/2022: ktorou sa ustanovujú podrobnosti o kritériách na zaradenie farmaceuticko-nákladovej skupin | `results/verify/2022-0461.json` |
