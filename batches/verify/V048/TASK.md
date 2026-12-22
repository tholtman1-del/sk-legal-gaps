# Batch V048 (verify, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V048`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `1994-0302.txt` | 302/1994: ktorou sa vykonávajú niektoré ustanovenia zákona Národnej rady Slovenskej republiky o matr | `results/verify/1994-0302.json` |
| 2 | `2002-0628.txt` | 628/2002: ktorou sa vykonávajú niektoré ustanovenia zákona o archívoch a registratúrach a o doplnení | `results/verify/2002-0628.json` |
| 3 | `2004-0337.txt` | 337/2004: ktorou sa upravujú podrobnosti o certifikácii mechanických zábranných prostriedkov a techn | `results/verify/2004-0337.json` |
| 4 | `2004-0339.txt` | 339/2004: o bezpečnosti technických prostriedkov | `results/verify/2004-0339.json` |
| 5 | `2004-0699.txt` | 699/2004: o zabezpečení stavieb vodou na hasenie požiarov | `results/verify/2004-0699.json` |
| 6 | `2004-0765.txt` | 765/2004: o výške úhrady za úkony Úradu pre dohľad nad zdravotnou starostlivosťou | `results/verify/2004-0765.json` |
| 7 | `2013-0091.txt` | 91/2013: ktorou sa ustanovujú podrobnosti o poskytovaní identifikácie volajúceho a o poskytovaní lo | `results/verify/2013-0091.json` |
| 8 | `2013-0301.txt` | 301/2013: o priemyselnej bezpečnosti a o bezpečnostnom projekte podnikateľa | `results/verify/2013-0301.json` |
