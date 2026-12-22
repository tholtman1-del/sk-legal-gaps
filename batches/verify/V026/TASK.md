# Batch V026 (verify, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V026`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2015-0033.txt` | 33/2015: ktorou sa vykonávajú niektoré ustanovenia zákona č. 44/1988 Zb. o ochrane a využití nerast | `results/verify/2015-0033.json` |
| 2 | `2016-0011.txt` | 11/2016: ktorou sa vykonáva zákon č. 39/2013 Z. z. o integrovanej prevencii a kontrole znečisťovani | `results/verify/2016-0011.json` |
| 3 | `2019-0168.txt` | 168/2019: ktorou sa vykonávajú niektoré ustanovenia zákona č. 35/2019 Z. z. o finančnej správe a o z | `results/verify/2019-0168.json` |
| 4 | `2023-0425.txt` | 425/2023: ktorou sa vydáva Program štátnych štatistických zisťovaní na roky 2024 až 2026 | `results/verify/2023-0425.json` |
