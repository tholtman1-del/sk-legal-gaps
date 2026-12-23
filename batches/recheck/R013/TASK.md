# Batch R013 (recheck, 5 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R013`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2026-0205.txt` | 205/2026: ktorou sa vykonávajú niektoré ustanovenia vysokoškolského zákona | `results/recheck/2026-0205.json` |
| 2 | `2020-0283.txt` | 283/2020: o podrobnostiach o ochrane spoločenských zvierat, požiadavkách na odchyt túlavých zvierat  | `results/recheck/2020-0283.json` |
| 3 | `2024-0147.txt` | 147/2024: ktorou sa ustanovuje cenová regulácia regulovaných činností v plynárenstve a niektoré podm | `results/recheck/2024-0147.json` |
| 4 | `2023-0120.txt` | 120/2023: ktorým sa ustanovujú pravidlá predkladania žiadostí a znižovania priamych podpôr Strategic | `results/recheck/2023-0120.json` |
| 5 | `2008-0323.txt` | 323/2008: o špeciálnych výchovných zariadeniach | `results/recheck/2008-0323.json` |
