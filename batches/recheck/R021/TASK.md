# Batch R021 (recheck, 4 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R021`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2005-0116.txt` | 116/2005: o opatreniach na kontrolu slintačky a krívačky | `results/recheck/2005-0116.json` |
| 2 | `2020-0179.txt` | 179/2020: ktorou sa ustanovuje spôsob kategorizácie a obsah bezpečnostných opatrení informačných tec | `results/recheck/2020-0179.json` |
| 3 | `2012-0377.txt` | 377/2012: ktorým sa ustanovujú požiadavky na ochranu zvierat používaných na vedecké účely alebo vzde | `results/recheck/2012-0377.json` |
| 4 | `1998-0281.txt` | 281/1998: ktorým sa vyhlasuje záväzná časť územného plánu veľkého územného celku Košický kraj | `results/recheck/1998-0281.json` |
