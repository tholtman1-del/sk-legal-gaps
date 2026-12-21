# Batch A160 (analysis, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A160`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2014-0286.txt` | 286/2014: ktorou sa ustanovujú podrobnosti o technickej spôsobilosti námornej jachty a o odbornej sp | `results/analysis/2014-0286.json` |
| 2 | `2019-0181.txt` | 181/2019: o výške dotácie na obstaranie nájomného bytu, obstaranie technickej vybavenosti a odstráne | `results/analysis/2019-0181.json` |
| 3 | `2025-0266.txt` | 266/2025: ktorou sa ustanovuje vzor žiadosti o poskytnutie dotácie na rozvoj bývania | `results/analysis/2025-0266.json` |
| 4 | `2013-0476.txt` | 476/2013: ktorou sa vykonávajú niektoré ustanovenia zákona o výbere mýta za užívanie vymedzených úse | `results/analysis/2013-0476.json` |
| 5 | `2020-0228.txt` | 228/2020: ktorou sa vymedzujú úseky diaľnic, ciest I. triedy a ciest II. triedy s výberom mýta | `results/analysis/2020-0228.json` |
| 6 | `2024-0418.txt` | 418/2024: ktorým sa ustanovuje spôsob výpočtu mýta, sadzby mýta, spôsob určenia emisnej triedy vozid | `results/analysis/2024-0418.json` |
| 7 | `2016-0019.txt` | 19/2016: ktorou sa vykonávajú niektoré ustanovenia zákona č. 488/2013 Z. z. o diaľničnej známke a o | `results/analysis/2016-0019.json` |
| 8 | `2010-0205.txt` | 205/2010: o určených technických zariadeniach a určených činnostiach a činnostiach na určených techn | `results/analysis/2010-0205.json` |
