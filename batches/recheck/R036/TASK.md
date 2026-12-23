# Batch R036 (recheck, 9 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R036`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2011-0490.txt` | 490/2011: ktorou sa ustanovujú podrobnosti o podmienkach, požiadavkách a postupoch na uplatnenie ust | `results/recheck/2011-0490.json` |
| 2 | `2021-0547.txt` | 547/2021: o elektronizácii agendy verejnej správy | `results/recheck/2021-0547.json` |
| 3 | `2022-0142.txt` | 142/2022: o minimálnych požiadavkách na psychickú spôsobilosť na vykonávanie pracovnej činnosti peda | `results/recheck/2022-0142.json` |
| 4 | `2005-0505.txt` | 505/2005: ktorým sa ustanovujú pravidlá na zdravie zvierat pre dovoz živých kopytníkov na územie Eur | `results/recheck/2005-0505.json` |
| 5 | `2026-0254.txt` | 254/2026: ktorým sa ustanovujú pravidlá poskytnutia núdzovej finančnej podpory na kompenzáciu hospod | `results/recheck/2026-0254.json` |
| 6 | `2006-0309.txt` | 309/2006: o technických požiadavkách na výfukové systémy a o prípustnej hladine hluku motorových voz | `results/recheck/2006-0309.json` |
| 7 | `2022-0435.txt` | 435/2022: ktorým sa ustanovujú požiadavky na udržiavanie poľnohospodárskej plochy, aktívneho poľnoho | `results/recheck/2022-0435.json` |
| 8 | `2022-0286.txt` | 286/2022: o národnom číslovacom pláne | `results/recheck/2022-0286.json` |
| 9 | `2000-0287.txt` | 287/2000: ktorou sa vyhlasuje prírodný zdroj minerálnej vody v obci Mníchova Lehota za prírodný zdro | `results/recheck/2000-0287.json` |
