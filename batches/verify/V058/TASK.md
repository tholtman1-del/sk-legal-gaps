# Batch V058 (verify, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V058`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `1994-0165.txt` | 165/1994: o podrobnostiach o usmerňovaní mzdovej náročnosti produkcie v podnikateľských subjektoch v | `results/verify/1994-0165.json` |
| 2 | `2002-0325.txt` | 325/2002: o poskytovaní darov a jednorazového mimoriadneho odškodnenia na úseku ochrany pred požiarm | `results/verify/2002-0325.json` |
| 3 | `2004-0286.txt` | 286/2004: ktorým sa ustanovuje zoznam prác a pracovísk, ktoré sú zakázané mladistvým zamestnancom, a | `results/verify/2004-0286.json` |
| 4 | `2004-0340.txt` | 340/2004: ktorou sa ustanovujú podrobnosti o šifrovej ochrane informácií | `results/verify/2004-0340.json` |
| 5 | `2006-0611.txt` | 611/2006: o hasičských jednotkách | `results/verify/2006-0611.json` |
| 6 | `2010-0045.txt` | 45/2010: ktorou sa ustanovujú podrobnosti na zaistenie bezpečnosti a ochrany zdravia pri poľnohospo | `results/verify/2010-0045.json` |
