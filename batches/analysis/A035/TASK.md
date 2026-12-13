# Batch A035 (analysis, 30 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A035`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2021-0096.txt` | 96/2021: ktorou sa ustanovujú kritériá určovania poradia očkovania osôb proti ochoreniu COVID-19 | `results/analysis/2021-0096.json` |
| 2 | `2022-0132.txt` | 132/2022: ktorou sa ustanovujú podrobnosti o priebehu overenia ovládania štátneho jazyka a hodnotení | `results/analysis/2022-0132.json` |
| 3 | `2022-0133.txt` | 133/2022: ktorou sa ustanovujú vzory diplomov o špecializácii a certifikátov | `results/analysis/2022-0133.json` |
| 4 | `2022-0417.txt` | 417/2022: o minimálnych požiadavkách na personálne zabezpečenie a materiálno-technické vybavenie det | `results/analysis/2022-0417.json` |
| 5 | `2024-0208.txt` | 208/2024: ktorou sa určuje rozsah ošetrovateľskej praxe poskytovanej sestrou samostatne, samostatne  | `results/analysis/2024-0208.json` |
| 6 | `2025-0042.txt` | 42/2025: o verejnej optimálnej sieti poskytovateľov všeobecnej ambulantnej starostlivosti, poskytov | `results/analysis/2025-0042.json` |
| 7 | `2025-0236.txt` | 236/2025: o minimálnych požiadavkách na personálne zabezpečenie a materiálno-technické vybavenie vyb | `results/analysis/2025-0236.json` |
| 8 | `2026-0113.txt` | 113/2026: ktorou sa ustanovujú minimálne požiadavky na personálne zabezpečenie a materiálno-technick | `results/analysis/2026-0113.json` |
| 9 | `2025-0116.txt` | 116/2025: ktorou sa ustanovujú sídla staníc záchrannej zdravotnej služby, typy ambulancií záchrannej | `results/analysis/2025-0116.json` |
| 10 | `2012-0262.txt` | 262/2012: ktorou sa ustanovuje zoznam farmaceuticko-nákladových skupín na obdobie od 1. júla 2012 do | `results/analysis/2012-0262.json` |
| 11 | `2012-0264.txt` | 264/2012: ktorou sa ustanovujú podrobnosti o zaraďovaní poistencov do farmaceuticko-nákladových skup | `results/analysis/2012-0264.json` |
| 12 | `2012-0265.txt` | 265/2012: ktorou sa ustanovuje index rizika nákladov na zdravotnú starostlivosť na obdobie od 1. júl | `results/analysis/2012-0265.json` |
| 13 | `2012-0417.txt` | 417/2012: ktorou sa ustanovuje zoznam farmaceuticko-nákladových skupín na rok 2013 | `results/analysis/2012-0417.json` |
| 14 | `2012-0418.txt` | 418/2012: ktorou sa ustanovuje index rizika nákladov na zdravotnú starostlivosť na rok 2013 | `results/analysis/2012-0418.json` |
| 15 | `2013-0341.txt` | 341/2013: ktorou sa ustanovuje cezhraničná zdravotná starostlivosť, ktorá podlieha predchádzajúcemu  | `results/analysis/2013-0341.json` |
| 16 | `2013-0447.txt` | 447/2013: ktorou sa ustanovuje zoznam farmaceuticko-nákladových skupín na rok 2014 | `results/analysis/2013-0447.json` |
| 17 | `2013-0448.txt` | 448/2013: ktorou sa ustanovuje index rizika nákladov na zdravotnú starostlivosť na rok 2014 | `results/analysis/2013-0448.json` |
| 18 | `2014-0232.txt` | 232/2014: ktorou sa upravuje postup poskytovateľa zdravotnej starostlivosti, zdravotnej poisťovne a  | `results/analysis/2014-0232.json` |
| 19 | `2014-0396.txt` | 396/2014: ktorou sa ustanovuje index rizika nákladov na zdravotnú starostlivosť na rok 2015 | `results/analysis/2014-0396.json` |
| 20 | `2015-0413.txt` | 413/2015: ktorou sa ustanovuje index rizika nákladov na zdravotnú starostlivosť na rok 2016 | `results/analysis/2015-0413.json` |
| 21 | `2015-0414.txt` | 414/2015: ktorou sa ustanovuje zoznam farmaceuticko-nákladových skupín na rok 2016 | `results/analysis/2015-0414.json` |
| 22 | `2016-0379.txt` | 379/2016: ktorou sa ustanovuje zoznam farmaceuticko-nákladových skupín na rok 2017 | `results/analysis/2016-0379.json` |
| 23 | `2016-0380.txt` | 380/2016: ktorou sa ustanovuje index rizika nákladov na zdravotnú starostlivosť na rok 2017 | `results/analysis/2016-0380.json` |
| 24 | `2017-0346.txt` | 346/2017: ktorou sa ustanovuje index rizika nákladov na zdravotnú starostlivosť na rok 2018 | `results/analysis/2017-0346.json` |
| 25 | `2017-0347.txt` | 347/2017: ktorou sa ustanovuje zoznam farmaceuticko-nákladových skupín na rok 2018 | `results/analysis/2017-0347.json` |
| 26 | `2018-0067.txt` | 67/2018: ktorou sa ustanovujú podrobnosti o mesačnom prerozdeľovaní preddavkov na poistné na verejn | `results/analysis/2018-0067.json` |
| 27 | `2018-0159.txt` | 159/2018: o podrobnostiach o vykazovaní preddavkov na poistné na verejné zdravotné poistenie a o roč | `results/analysis/2018-0159.json` |
| 28 | `2018-0402.txt` | 402/2018: ktorou sa ustanovuje zoznam farmaceuticko-nákladových skupín na rok 2019 | `results/analysis/2018-0402.json` |
| 29 | `2018-0403.txt` | 403/2018: ktorou sa ustanovuje index rizika nákladov na zdravotnú starostlivosť na rok 2019 | `results/analysis/2018-0403.json` |
| 30 | `2018-0404.txt` | 404/2018: ktorou sa ustanovuje zoznam viacročných nákladových skupín | `results/analysis/2018-0404.json` |
