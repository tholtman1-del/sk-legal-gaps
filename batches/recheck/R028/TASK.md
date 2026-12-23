# Batch R028 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R028`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2011-0003.txt` | 3/2011: ktorou sa vyhlasuje Chránené vtáčie územie Slovenský raj | `results/recheck/2011-0003.json` |
| 2 | `2003-0291.txt` | 291/2003: o podmienkach zdravia zvierat pri výmene embryí hovädzieho dobytka a ich dovoze z tretích  | `results/recheck/2003-0291.json` |
| 3 | `2011-0188.txt` | 188/2011: o pamiatkových rezerváciách Vlkolínec, Špania Dolina a Osturňa | `results/recheck/2011-0188.json` |
| 4 | `2001-0530.txt` | 530/2001: o Chránenej krajinnej oblasti Východné Karpaty | `results/recheck/2001-0530.json` |
| 5 | `2022-0288.txt` | 288/2022: ktorou sa ustanovuje plán využívania frekvenčného spektra | `results/recheck/2022-0288.json` |
| 6 | `2008-0290.txt` | 290/2008: o zdravotných požiadavkách na živočíchy a produkty hospodárskeho chovu rýb a o prevencii a | `results/recheck/2008-0290.json` |
| 7 | `2002-0736.txt` | 736/2002: ktorým sa ustanovujú minimálne požiadavky na ochranu nosníc | `results/recheck/2002-0736.json` |
| 8 | `2011-0461.txt` | 461/2011: ktorým sa vyhlasujú zmeny a doplnky záväznej časti Koncepcie územného rozvoja Slovenska 20 | `results/recheck/2011-0461.json` |
| 9 | `2018-0039.txt` | 39/2018: o osobitnom finančnom vzdelávaní osôb vykonávajúcich finančné sprostredkovanie a finančné  | `results/recheck/2018-0039.json` |
| 10 | `2022-0283.txt` | 283/2022: o podrobnostiach o vybraných rádiových zariadeniach, o zriaďovaní skúšobnej komisie, o prí | `results/recheck/2022-0283.json` |
