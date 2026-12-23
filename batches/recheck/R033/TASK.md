# Batch R033 (recheck, 10 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R033`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `1997-0047.txt` | 47/1997: o Pieninskom národnom parku | `results/recheck/1997-0047.json` |
| 2 | `2014-0254.txt` | 254/2014: ktorou sa ustanovujú náležitosti, vyhotovenie a cena kontrolnej známky určenej na označova | `results/recheck/2014-0254.json` |
| 3 | `2004-0065.txt` | 65/2004: o minimálnych podmienkach na vykonávanie rastlinolekárskej kontroly rastlín, rastlinných p | `results/recheck/2004-0065.json` |
| 4 | `2008-0341.txt` | 341/2008: o podmienkach poskytovania podpory za trvalé ukončenie výsadby vinohradov | `results/recheck/2008-0341.json` |
| 5 | `2016-0016.txt` | 16/2016: ktorou sa ustanovujú profesijné organizácie, ktorých členovia vykonávajú regulované povola | `results/recheck/2016-0016.json` |
| 6 | `2012-0238.txt` | 238/2012: ktorým sa ustanovujú opatrenia na kontrolu a eradikáciu katarálnej horúčky oviec (modrý ja | `results/recheck/2012-0238.json` |
| 7 | `2015-0220.txt` | 220/2015: o podmienkach vydávania povolení na dovoz a vývoz poľnohospodárskych výrobkov a potravinár | `results/recheck/2015-0220.json` |
| 8 | `2000-0066.txt` | 66/2000: ktorou sa vyhlasujú ochranné pásma prírodných zdrojov minerálnych stolových vôd v Trenčian | `results/recheck/2000-0066.json` |
| 9 | `2011-0492.txt` | 492/2011: o odbornom vzdelávaní v oblasti prípravkov na ochranu rastlín | `results/recheck/2011-0492.json` |
| 10 | `2002-0730.txt` | 730/2002: ktorým sa ustanovujú minimálne normy ochrany teliat | `results/recheck/2002-0730.json` |
