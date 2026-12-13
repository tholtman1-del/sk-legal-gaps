# Batch V002 (verify, 16 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V002`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2002-0691.txt` | 691/2002: o požiadavkách na kvalifikáciu a odbornú spôsobilosť a ďalšie vzdelávanie zamestnancov vyk | `results/verify/2002-0691.json` |
| 2 | `2003-0059.txt` | 59/2003: o druhoch škôl a školských zariadení na účely určenia a zvýšenia tarifného platu zamestnan | `results/verify/2003-0059.json` |
| 3 | `2003-0164.txt` | 164/2003: ktorou sa ustanovujú podrobnosti o organizácii telekomunikačných služieb na obdobie krízov | `results/verify/2003-0164.json` |
| 4 | `2003-0278.txt` | 278/2003: o systéme identifikácie a registrácie hovädzieho dobytka a označovaní hovädzieho mäsa a pr | `results/verify/2003-0278.json` |
| 5 | `2003-0280.txt` | 280/2003: o zdravotných problémoch, ktoré ovplyvňujú výmenu s hovädzím dobytkom a ošípanými | `results/verify/2003-0280.json` |
| 6 | `2003-0420.txt` | 420/2003: ktorou sa ustanovuje územie Chránenej krajinnej oblasti Horná Orava a jej zóny | `results/verify/2003-0420.json` |
| 7 | `2004-0153.txt` | 153/2004: ktorým sa ustanovujú záväzné limity a termíny pre rozsah opätovného použitia častí starých | `results/verify/2004-0153.json` |
| 8 | `2004-0319.txt` | 319/2004: ktorou sa ustanovujú zóny Pieninského národného parku | `results/verify/2004-0319.json` |
| 9 | `2004-0342.txt` | 342/2004: o požiadavkách na obchod s koňovitými zvieratami určenými na súťaženie a o ustanovení podm | `results/verify/2004-0342.json` |
| 10 | `2004-0534.txt` | 534/2004: ktorým sa ustanovujú princípy organizácie veterinárnych kontrol produktov vstupujúcich na  | `results/verify/2004-0534.json` |
| 11 | `2004-0681.txt` | 681/2004: ktorou sa ustanovujú kritériá posudzovania trhovej praxe | `results/verify/2004-0681.json` |
| 12 | `2006-0487.txt` | 487/2006: o požiadavkách na sledovanie krvi, zložiek z krvi a transfúznych liekov, na formu a spôsob | `results/verify/2006-0487.json` |
| 13 | `2006-0619.txt` | 619/2006: ktorou sa ustanovuje vzor tlačiva oznámenia o množstve prijatého a vydaného liehu a stave  | `results/verify/2006-0619.json` |
| 14 | `2008-0323.txt` | 323/2008: o špeciálnych výchovných zariadeniach | `results/verify/2008-0323.json` |
| 15 | `2010-0237.txt` | 237/2010: ktorým sa ustanovujú podrobnosti o postupe Slovenského pozemkového fondu pri poskytovaní n | `results/verify/2010-0237.json` |
| 16 | `2020-0237.txt` | 237/2020: ktorým sa vyhlasuje prírodná rezervácia Vihorlatský prales a jej ochranné pásmo | `results/verify/2020-0237.json` |
