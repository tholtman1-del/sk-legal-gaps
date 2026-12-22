# Batch V043 (verify, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V043`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2007-0553.txt` | 553/2007: ktorou sa ustanovujú podrobnosti o požiadavkách na prevádzku zdravotníckych zariadení z hľ | `results/verify/2007-0553.json` |
| 2 | `2008-0259.txt` | 259/2008: o podrobnostiach o požiadavkách na vnútorné prostredie budov a o minimálnych požiadavkách  | `results/verify/2008-0259.json` |
| 3 | `2008-0585.txt` | 585/2008: ktorou sa ustanovujú podrobnosti o prevencii a kontrole prenosných ochorení | `results/verify/2008-0585.json` |
| 4 | `2022-0446.txt` | 446/2022: o posudzovaní zdravotnej spôsobilosti občana na prijatie do štátnej služby profesionálneho | `results/verify/2022-0446.json` |
