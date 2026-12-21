# Batch V009 (verify, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V009`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2005-0236.txt` | 236/2005: o výkone zdrojov tepla na vykurovanie priestorov a prípravu teplej úžitkovej vody v neprie | `results/verify/2005-0236.json` |
| 2 | `2008-0321.txt` | 321/2008: o jazykovej škole | `results/verify/2008-0321.json` |
| 3 | `2009-0231.txt` | 231/2009: o podrobnostiach o organizácii školského roka na základných školách, na stredných školách, | `results/verify/2009-0231.json` |
| 4 | `2011-0216.txt` | 216/2011: ktorou sa ustanovuje cenová regulácia v plynárenstve | `results/verify/2011-0216.json` |
