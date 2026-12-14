# Batch A130 (analysis, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/ANALYST.md`.
Write one result per prompt to `results/analysis/<same name>.json`, then run
`python3 -m sklegal.batches check A130`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2020-0030.txt` | 30/2020: o dopravnom značení | `results/analysis/2020-0030.json` |
| 2 | `2005-0641.txt` | 641/2005: o prístupe na trh služieb na vybavenie cestujúcich a nákladu a pozemnej obsluhy lietadiel | `results/analysis/2005-0641.json` |
| 3 | `2005-0661.txt` | 661/2005: o ohlasovaní udalostí v civilnom letectve | `results/analysis/2005-0661.json` |
| 4 | `2006-0154.txt` | 154/2006: o používaní zariadení obmedzujúcich rýchlosť určitých kategórií motorových vozidiel | `results/analysis/2006-0154.json` |
| 5 | `2006-0344.txt` | 344/2006: o minimálnych bezpečnostných požiadavkách na tunely v cestnej sieti | `results/analysis/2006-0344.json` |
| 6 | `2006-0554.txt` | 554/2006: o povinnom používaní bezpečnostných pásov a detských zadržiavacích zariadení vo vozidlách  | `results/analysis/2006-0554.json` |
| 7 | `2006-0579.txt` | 579/2006: ktorým sa ustanovujú podmienky bezpečnej nakládky a vykládky námornej lode na hromadný nák | `results/analysis/2006-0579.json` |
| 8 | `2006-0580.txt` | 580/2006: o špecifických požiadavkách na stabilitu osobných lodí ro-ro | `results/analysis/2006-0580.json` |
| 9 | `2006-0582.txt` | 582/2006: o bezpečnostných požiadavkách na osobné lode | `results/analysis/2006-0582.json` |
| 10 | `2007-0067.txt` | 67/2007: o monitorovacom a informačnom systéme pre námornú plavbu | `results/analysis/2007-0067.json` |
