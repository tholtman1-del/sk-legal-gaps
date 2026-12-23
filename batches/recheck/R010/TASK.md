# Batch R010 (recheck, 6 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R010`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2003-0280.txt` | 280/2003: o zdravotných problémoch, ktoré ovplyvňujú výmenu s hovädzím dobytkom a ošípanými | `results/recheck/2003-0280.json` |
| 2 | `2003-0420.txt` | 420/2003: ktorou sa ustanovuje územie Chránenej krajinnej oblasti Horná Orava a jej zóny | `results/recheck/2003-0420.json` |
| 3 | `2009-0439.txt` | 439/2009: ktorou sa vyhlasuje Chránené vtáčie územie Muránska planina – Stolica | `results/recheck/2009-0439.json` |
| 4 | `2007-0052.txt` | 52/2007: ktorým sa ustanovujú požiadavky na uvádzanie osiva krmovín na trh | `results/recheck/2007-0052.json` |
| 5 | `2008-0321.txt` | 321/2008: o jazykovej škole | `results/recheck/2008-0321.json` |
| 6 | `2020-0237.txt` | 237/2020: ktorým sa vyhlasuje prírodná rezervácia Vihorlatský prales a jej ochranné pásmo | `results/recheck/2020-0237.json` |
