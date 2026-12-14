# Batch A133 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A133`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2021-0423.txt` | 423/2021: ktorou sa ustanovujú podrobnosti o kvalifikačných predpokladoch člena posádky plavidla vyk | `results/analysis/2021-0423.json` |
| 2 | `2001-0220.txt` | 220/2001: ktorou sa ustanovujú podrobnosti o používaní štátnej vlajky Slovenskej republiky a iných v | `results/analysis/2001-0220.json` |
| 3 | `2002-0054.txt` | 54/2002: ktorou sa ustanovujú podrobnosti o technickej spôsobilosti rekreačného plavidla a odbornej | `results/analysis/2002-0054.json` |
| 4 | `2008-0438.txt` | 438/2008: ktorou sa ustanovujú pravidlá vypúšťania znečisťujúcich látok z námorných lodí do mora | `results/analysis/2008-0438.json` |
| 5 | `2014-0286.txt` | 286/2014: ktorou sa ustanovujú podrobnosti o technickej spôsobilosti námornej jachty a o odbornej sp | `results/analysis/2014-0286.json` |
| 6 | `2019-0181.txt` | 181/2019: o výške dotácie na obstaranie nájomného bytu, obstaranie technickej vybavenosti a odstráne | `results/analysis/2019-0181.json` |
| 7 | `2025-0266.txt` | 266/2025: ktorou sa ustanovuje vzor žiadosti o poskytnutie dotácie na rozvoj bývania | `results/analysis/2025-0266.json` |
| 8 | `2013-0476.txt` | 476/2013: ktorou sa vykonávajú niektoré ustanovenia zákona o výbere mýta za užívanie vymedzených úse | `results/analysis/2013-0476.json` |
| 9 | `2020-0228.txt` | 228/2020: ktorou sa vymedzujú úseky diaľnic, ciest I. triedy a ciest II. triedy s výberom mýta | `results/analysis/2020-0228.json` |
| 10 | `2024-0418.txt` | 418/2024: ktorým sa ustanovuje spôsob výpočtu mýta, sadzby mýta, spôsob určenia emisnej triedy vozid | `results/analysis/2024-0418.json` |
