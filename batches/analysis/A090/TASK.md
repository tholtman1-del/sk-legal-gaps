# Batch A090 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A090`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2004-0767.txt` | 767/2004: o náležitostiach správy o činnosti zdravotnej poisťovne | `results/analysis/2004-0767.json` |
| 2 | `2004-0771.txt` | 771/2004: o forme a náležitostiach pitevného protokolu, o zozname pracovísk, na ktorých sa vykonávaj | `results/analysis/2004-0771.json` |
| 3 | `2009-0365.txt` | 365/2009: o liekoch a zdravotníckych pomôckach, ktoré môže obstarať zdravotná poisťovňa | `results/analysis/2009-0365.json` |
| 4 | `2015-0180.txt` | 180/2015: o spôsobe preukazovania splnenia podmienok na vydanie povolenia na vykonávanie verejného z | `results/analysis/2015-0180.json` |
| 5 | `2018-0020.txt` | 20/2018: ktorou sa ustanovuje minimálny počet lôžok na účely poskytovania ošetrovateľskej starostli | `results/analysis/2018-0020.json` |
| 6 | `2018-0115.txt` | 115/2018: ktorým sa ustanovuje výška úhrad zdravotnej poisťovne za poskytovanie zubno-lekárskej poho | `results/analysis/2018-0115.json` |
| 7 | `2022-0009.txt` | 9/2022: ktorou sa ustanovuje percento určené pre jednotlivé typy zdravotnej starostlivosti z celko | `results/analysis/2022-0009.json` |
| 8 | `2023-0100.txt` | 100/2023: ktorou sa ustanovuje percento určené pre jednotlivé typy zdravotnej starostlivosti a minim | `results/analysis/2023-0100.json` |
| 9 | `2024-0055.txt` | 55/2024: ktorou sa ustanovuje minimálna celková suma z celkovej sumy výdavkov určenej na zdravotnú  | `results/analysis/2024-0055.json` |
| 10 | `2025-0062.txt` | 62/2025: ktorou sa definujú podmienky úhrady a úhrada podľa klasifikačného systému pre definovanú č | `results/analysis/2025-0062.json` |
