# Batch A111 (analysis, 5 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A111`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2024-0425.txt` | 425/2024: ktorou sa ustanovuje zoznam farmaceuticko-nákladových skupín, diagnostických skupín, diagn | `results/analysis/2024-0425.json` |
| 2 | `2024-0426.txt` | 426/2024: ktorou sa ustanovuje index rizika nákladov na zdravotnú starostlivosť na rok 2025 | `results/analysis/2024-0426.json` |
| 3 | `2025-0417.txt` | 417/2025: ktorou sa ustanovuje index rizika nákladov na zdravotnú starostlivosť na rok 2026 | `results/analysis/2025-0417.json` |
| 4 | `2025-0418.txt` | 418/2025: ktorou sa ustanovuje zoznam farmaceuticko-nákladových skupín, diagnostických skupín, diagn | `results/analysis/2025-0418.json` |
| 5 | `2004-0752.txt` | 752/2004: ktorým sa vydávajú indikátory kvality na hodnotenie poskytovania zdravotnej starostlivosti | `results/analysis/2004-0752.json` |
