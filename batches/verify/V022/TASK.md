# Batch V022 (verify, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V022`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2003-0397.txt` | 397/2003: ktorou sa ustanovujú podrobnosti o meraní množstva vody dodanej verejným vodovodom a množs | `results/verify/2003-0397.json` |
| 2 | `2004-0755.txt` | 755/2004: ktorým sa ustanovuje výška neregulovaných platieb, výška poplatkov a podrobnosti súvisiace | `results/verify/2004-0755.json` |
| 3 | `2005-0457.txt` | 457/2005: ktorou sa ustanovujú podrobnosti o náležitostiach manipulačného poriadku vodnej stavby | `results/verify/2005-0457.json` |
| 4 | `2006-0169.txt` | 169/2006: o konkrétnych vlastnostiach stabilného hasiaceho zariadenia a polostabilného hasiaceho zar | `results/verify/2006-0169.json` |
| 5 | `2006-0234.txt` | 234/2006: ktorou sa vyhlasuje Chránené vtáčie územie Sysľovské polia | `results/verify/2006-0234.json` |
| 6 | `2006-0593.txt` | 593/2006: ktorou sa vyhlasuje Chránené vtáčie územie Dolné Považie | `results/verify/2006-0593.json` |
