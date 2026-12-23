# Batch R025 (recheck, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R025`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2003-0294.txt` | 294/2003: o požiadavkách na zdravie zvierat koňovitých pri ich premiestňovaní, ich výmene s členským | `results/recheck/2003-0294.json` |
| 2 | `2002-0532.txt` | 532/2002: ktorou sa ustanovujú podrobnosti o všeobecných technických požiadavkách na výstavbu a o vš | `results/recheck/2002-0532.json` |
| 3 | `2012-0186.txt` | 186/2012: o prehodnocovaní autorizovaných prípravkov na ochranu rastlín | `results/recheck/2012-0186.json` |
| 4 | `2011-0297.txt` | 297/2011: o lesnej hospodárskej evidencii | `results/recheck/2011-0297.json` |
| 5 | `2015-0075.txt` | 75/2015: ktorým sa ustanovujú pravidlá poskytovania podpory v súvislosti s opatreniami programu roz | `results/recheck/2015-0075.json` |
| 6 | `2009-0350.txt` | 350/2009: ktorou sa vykonávajú niektoré ustanovenia zákona č. 313/2009 Z. z. o vinohradníctve a viná | `results/recheck/2009-0350.json` |
