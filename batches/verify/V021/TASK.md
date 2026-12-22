# Batch V021 (verify, 3 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V021`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2023-0252.txt` | 252/2023: o odbornej spôsobilosti v ochrane ovzdušia, podrobnostiach odborných posudkov a výkone kon | `results/verify/2023-0252.json` |
| 2 | `2023-0254.txt` | 254/2023: ktorou sa vykonávajú niektoré ustanovenia zákona o ochrane ovzdušia | `results/verify/2023-0254.json` |
| 3 | `2025-0354.txt` | 354/2025: o kritériách pre rozvoj veternej energetiky | `results/verify/2025-0354.json` |
