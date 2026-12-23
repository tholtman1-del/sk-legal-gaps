# Batch R024 (recheck, 5 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R024`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2016-0221.txt` | 221/2016: ktorým sa ustanovujú požiadavky na uvádzanie množiteľského materiálu ovocných drevín a ovo | `results/recheck/2016-0221.json` |
| 2 | `2007-0367.txt` | 367/2007: o opatreniach na kontrolu moru hydiny | `results/recheck/2007-0367.json` |
| 3 | `2003-0308.txt` | 308/2003: ktorým sa upravujú opatrenia na kontrolu niektorých chorôb zvierat a špecifické opatrenia  | `results/recheck/2003-0308.json` |
| 4 | `2003-0297.txt` | 297/2003: o zdravotných podmienkach pri výmenách hydiny a násadových vajec s členskými štátmi, pri i | `results/recheck/2003-0297.json` |
| 5 | `2004-0777.txt` | 777/2004: ktorým sa vydáva Zoznam chorôb, pri ktorých sa zdravotné výkony čiastočne uhrádzajú alebo  | `results/recheck/2004-0777.json` |
