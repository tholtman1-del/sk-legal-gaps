# Batch A113 (analysis, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A113`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2024-0055.txt` | 55/2024: ktorou sa ustanovuje minimálna celková suma z celkovej sumy výdavkov určenej na zdravotnú  | `results/analysis/2024-0055.json` |
| 2 | `2025-0062.txt` | 62/2025: ktorou sa definujú podmienky úhrady a úhrada podľa klasifikačného systému pre definovanú č | `results/analysis/2025-0062.json` |
| 3 | `2025-0064.txt` | 64/2025: o rozdelení výdavkov verejného zdravotného poistenia podľa jednotlivých typov zdravotnej s | `results/analysis/2025-0064.json` |
| 4 | `2026-0017.txt` | 17/2026: o rozdelení výdavkov verejného zdravotného poistenia podľa jednotlivých typov zdravotnej s | `results/analysis/2026-0017.json` |
| 5 | `2008-0247.txt` | 247/2008: ktorou sa upravujú postupy, spôsoby a ďalšie podrobné pravidlá pre duálne zobrazovanie a p | `results/analysis/2008-0247.json` |
| 6 | `2023-0366.txt` | 366/2023: ktorým sa predlžuje uplatňovanie niektorých opatrení po odvolaní mimoriadnej situácie vyhl | `results/analysis/2023-0366.json` |
