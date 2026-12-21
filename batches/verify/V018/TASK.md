# Batch V018 (verify, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V018`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2024-0382.txt` | 382/2024: ktorým sa ustanovuje maximálna cena za regulovanú dodávku tepla pre vybraných koncových od | `results/verify/2024-0382.json` |
| 2 | `2024-0384.txt` | 384/2024: ktorým sa ustanovuje maximálna cena za časť regulovanej dodávky plynu a cena za prístup do | `results/verify/2024-0384.json` |
| 3 | `2025-0353.txt` | 353/2025: ktorým sa vykonávajú niektoré ustanovenia zákona o adresnej energopomoci | `results/verify/2025-0353.json` |
| 4 | `2026-0169.txt` | 169/2026: ktorým sa ustanovujú kritériá na účely uplatnenia individuálnej tarify za systémové služby | `results/verify/2026-0169.json` |
| 5 | `2026-0201.txt` | 201/2026: ktorou sa ustanovujú druhy záchranných činností a odborných činností | `results/verify/2026-0201.json` |
| 6 | `2026-0205.txt` | 205/2026: ktorou sa vykonávajú niektoré ustanovenia vysokoškolského zákona | `results/verify/2026-0205.json` |
