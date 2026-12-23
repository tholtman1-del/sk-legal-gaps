# Batch V067 (verify, 7 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V067`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2001-0022.txt` | 22/2001: ktorou sa ustanovujú podrobnosti o zaradení vodných ciest a ich jednotlivých úsekov do prí | `results/verify/2001-0022.json` |
| 2 | `2001-0220.txt` | 220/2001: ktorou sa ustanovujú podrobnosti o používaní štátnej vlajky Slovenskej republiky a iných v | `results/verify/2001-0220.json` |
| 3 | `2002-0054.txt` | 54/2002: ktorou sa ustanovujú podrobnosti o technickej spôsobilosti rekreačného plavidla a odbornej | `results/verify/2002-0054.json` |
| 4 | `2008-0055.txt` | 55/2008: o projektovej dokumentácii stavieb diaľnic a ciest pre motorové vozidlá | `results/verify/2008-0055.json` |
| 5 | `2008-0438.txt` | 438/2008: ktorou sa ustanovujú pravidlá vypúšťania znečisťujúcich látok z námorných lodí do mora | `results/verify/2008-0438.json` |
| 6 | `2010-0205.txt` | 205/2010: o určených technických zariadeniach a určených činnostiach a činnostiach na určených techn | `results/verify/2010-0205.json` |
| 7 | `2010-0245.txt` | 245/2010: o odbornej spôsobilosti, zdravotnej spôsobilosti a psychickej spôsobilosti osôb pri prevád | `results/verify/2010-0245.json` |
