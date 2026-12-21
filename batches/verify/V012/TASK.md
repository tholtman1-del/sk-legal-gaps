# Batch V012 (verify, 5 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V012`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2019-0021.txt` | 21/2019: ktorým sa ustanovuje výška ročného odvodu určeného na úhradu historického dlhu z dodanej e | `results/verify/2019-0021.json` |
| 2 | `2022-0223.txt` | 223/2022: o základnej škole | `results/verify/2022-0223.json` |
| 3 | `2022-0224.txt` | 224/2022: o strednej škole | `results/verify/2022-0224.json` |
| 4 | `2022-0464.txt` | 464/2022: ktorým sa ustanovuje limit nárastu schválenej alebo určenej ceny tepla | `results/verify/2022-0464.json` |
| 5 | `2023-0019.txt` | 19/2023: ktorým sa ustanovujú maximálne ceny za časť regulovanej dodávky plynu pre koncových odbera | `results/verify/2023-0019.json` |
