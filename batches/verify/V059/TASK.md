# Batch V059 (verify, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V059`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2012-0452.txt` | 452/2012: ktorým sa ustanovujú podrobnosti o zložení komisie, rozhodovaní komisie, organizácii práce | `results/verify/2012-0452.json` |
| 2 | `2016-0135.txt` | 135/2016: o skúške bezpečnostného zamestnanca | `results/verify/2016-0135.json` |
| 3 | `2017-0298.txt` | 298/2017: ktorou sa ustanovujú požiadavky na petičný systém, spôsob ich posudzovania, spôsob identif | `results/verify/2017-0298.json` |
| 4 | `2025-0051.txt` | 51/2025: ktorou sa vykonávajú niektoré ustanovenia zákona č. 376/2024 Z. z. o integrovanej posudkov | `results/verify/2025-0051.json` |
