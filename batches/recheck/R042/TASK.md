# Batch R042 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R042`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2012-0276.txt` | 276/2012: ktorou sa ustanovujú štandardy kvality dodávky pitnej vody verejným vodovodom a odvádzania | `results/recheck/2012-0276.json` |
| 2 | `2003-0274.txt` | 274/2003: o vzájomnej spolupráci medzi orgánmi veterinárnej správy, orgánmi štátnej správy v zootech | `results/recheck/2003-0274.json` |
| 3 | `2023-0064.txt` | 64/2023: ktorou sa ustanovuje formulár žiadosti o preverenie zahraničnej investície, formulár na pr | `results/recheck/2023-0064.json` |
| 4 | `2012-0129.txt` | 129/2012: o požiadavkách na správnu lekárenskú prax | `results/recheck/2012-0129.json` |
| 5 | `2007-0069.txt` | 69/2007: ktorou sa vykonáva zákon č. 184/2006 Z. z. o pestovaní geneticky modifikovaných rastlín v  | `results/recheck/2007-0069.json` |
| 6 | `2012-0037.txt` | 37/2012: ktorou sa upravujú niektoré cukry | `results/recheck/2012-0037.json` |
| 7 | `2006-0232.txt` | 232/2006: o vyznačovaní ťažby dreva, označovaní vyťaženého dreva a dokladoch o pôvode dreva | `results/recheck/2006-0232.json` |
| 8 | `2003-0273.txt` | 273/2003: ktorým sa ustanovujú osobitné podmienky zdravotnej neškodnosti pri uvádzaní niektorých dru | `results/recheck/2003-0273.json` |
| 9 | `2018-0187.txt` | 187/2018: ktorou sa ustanovujú náležitosti žiadosti o investičnú pomoc, akceptácie ponuky investične | `results/recheck/2018-0187.json` |
| 10 | `2019-0200.txt` | 200/2019: o poskytovaní pomoci na dodávanie a distribúciu ovocia, zeleniny, mlieka a výrobkov z nich | `results/recheck/2019-0200.json` |
