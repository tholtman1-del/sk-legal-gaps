# Batch A020 (analysis, 5 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A020`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2022-0445.txt` | 445/2022: ktorou sa ustanovuje cenová regulácia odberu povrchovej vody a energetickej vody z vodných | `results/analysis/2022-0445.json` |
| 2 | `2022-0464.txt` | 464/2022: ktorým sa ustanovuje limit nárastu schválenej alebo určenej ceny tepla | `results/analysis/2022-0464.json` |
| 3 | `2022-0465.txt` | 465/2022: ktorým sa ustanovujú maximálne ceny pre časť regulovanej dodávky elektriny a plynu pre vyb | `results/analysis/2022-0465.json` |
| 4 | `2023-0019.txt` | 19/2023: ktorým sa ustanovujú maximálne ceny za časť regulovanej dodávky plynu pre koncových odbera | `results/analysis/2023-0019.json` |
| 5 | `2023-0039.txt` | 39/2023: ktorým sa ustanovujú pevné ceny elektriny pre stanovenie podpory elektriny vyrobenej z bio | `results/analysis/2023-0039.json` |
