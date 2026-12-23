# Batch R052 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R052`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2005-0605.txt` | 605/2005: o podrobnostiach poskytovania údajov z majetkovej evidencie a prevádzkovej evidencie o obj | `results/recheck/2005-0605.json` |
| 2 | `2021-0290.txt` | 290/2021: ktorým sa vyhlasuje prírodná rezervácia Pokoradzské jazierka | `results/recheck/2021-0290.json` |
| 3 | `2020-0193.txt` | 193/2020: ktorou sa vykonávajú niektoré ustanovenia Obchodného zákonníka o likvidácii | `results/recheck/2020-0193.json` |
| 4 | `2004-0122.txt` | 122/2004: o Chránenej krajinnej oblasti Latorica | `results/recheck/2004-0122.json` |
| 5 | `2008-0293.txt` | 293/2008: ktorou sa ustanovujú podrobnosti o rozsahu odbornej prípravy, obsahu skúšky, zložení skúšo | `results/recheck/2008-0293.json` |
| 6 | `2021-0291.txt` | 291/2021: ktorým sa vyhlasuje národná prírodná rezervácia Plavno | `results/recheck/2021-0291.json` |
| 7 | `2024-0137.txt` | 137/2024: o podrobnostiach týkajúcich sa zmeny podniku poskytujúceho službu prístupu k internetu | `results/recheck/2024-0137.json` |
| 8 | `2021-0292.txt` | 292/2021: ktorým sa vyhlasuje chránený areál Laborec | `results/recheck/2021-0292.json` |
| 9 | `2014-0165.txt` | 165/2014: o filmovom projekte | `results/recheck/2014-0165.json` |
| 10 | `2002-0210.txt` | 210/2002: ktorým sa ustanovujú podrobnosti označovania kombinovaných práčok so sušičkou pre domácnos | `results/recheck/2002-0210.json` |
