# Batch V005 (verify, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V005`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2007-0205.txt` | 205/2007: o klasifikácii jatočne opracovaných tiel ošípaných, o odbornej príprave a o osvedčení o od | `results/verify/2007-0205.json` |
| 2 | `2007-0206.txt` | 206/2007: o klasifikácii jatočne opracovaných tiel hovädzieho dobytka, jatočne opracovaných tiel ovi | `results/verify/2007-0206.json` |
| 3 | `2008-0191.txt` | 191/2008: ktorou sa ustanovujú podrobnosti o osobitnom kvalifikačnom predpoklade na výkon štátnej sp | `results/verify/2008-0191.json` |
| 4 | `2009-0347.txt` | 347/2009: o poskytovaní dočasnej štátnej pomoci pre pestovateľov cukrovej repy | `results/verify/2009-0347.json` |
| 5 | `2010-0238.txt` | 238/2010: ktorým sa ustanovujú podrobnosti o podmienkach prenajímania, predaja, zámeny a nadobúdania | `results/verify/2010-0238.json` |
| 6 | `2010-0253.txt` | 253/2010: ktorou sa vykonáva zákon č. 49/2002 Z. z. o ochrane pamiatkového fondu v znení neskorších  | `results/verify/2010-0253.json` |
| 7 | `2010-0419.txt` | 419/2010: ktorou sa ustanovujú podrobnosti o vyhotovovaní máp povodňového ohrozenia a máp povodňovéh | `results/verify/2010-0419.json` |
| 8 | `2012-0013.txt` | 13/2012: ktorou sa ustanovujú podrobnosti o skúškach poľovníkov o hygiene a ochrane zdravia osôb, o | `results/verify/2012-0013.json` |
