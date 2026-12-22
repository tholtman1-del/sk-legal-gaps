# Batch V047 (verify, 1 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V047`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2025-0236.txt` | 236/2025: o minimálnych požiadavkách na personálne zabezpečenie a materiálno-technické vybavenie vyb | `results/verify/2025-0236.json` |
