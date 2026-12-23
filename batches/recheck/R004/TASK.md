# Batch R004 (recheck, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R004`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2000-0453.txt` | 453/2000: ktorou sa vykonávajú niektoré ustanovenia stavebného zákona | `results/recheck/2000-0453.json` |
| 2 | `2003-0164.txt` | 164/2003: ktorou sa ustanovujú podrobnosti o organizácii telekomunikačných služieb na obdobie krízov | `results/recheck/2003-0164.json` |
| 3 | `1994-0266.txt` | 266/1994: ktorou sa určujú orgány oprávnené vydávať osvedčenia na preukázanie skutočností potrebných | `results/recheck/1994-0266.json` |
| 4 | `2001-0316.txt` | 316/2001: o rozvojových programoch poľnohospodárstva a vidieka | `results/recheck/2001-0316.json` |
| 5 | `1999-0014.txt` | 14/1999: ktorou sa ustanovujú sídla a územná pôsobnosť krajských inšpektorátov Štátnej energetickej | `results/recheck/1999-0014.json` |
| 6 | `1998-0004.txt` | 4/1998: o oslobodení nepeňažného vkladu od dovozného cla | `results/recheck/1998-0004.json` |
| 7 | `2003-0059.txt` | 59/2003: o druhoch škôl a školských zariadení na účely určenia a zvýšenia tarifného platu zamestnan | `results/recheck/2003-0059.json` |
| 8 | `1993-0119.txt` | 119/1993: o niektorých opatreniach na dofinancovanie družstevnej a individuálnej bytovej výstavby | `results/recheck/1993-0119.json` |
