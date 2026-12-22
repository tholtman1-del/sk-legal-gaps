# Batch V044 (verify, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V044`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2004-0776.txt` | 776/2004: ktorým sa vydáva Katalóg zdravotných výkonov | `results/verify/2004-0776.json` |
| 2 | `2005-0321.txt` | 321/2005: o rozsahu praxe v niektorých zdravotníckych povolaniach | `results/verify/2005-0321.json` |
| 3 | `2006-0033.txt` | 33/2006: o podrobnostiach posudzovania zdravotnej spôsobilosti osôb na poskytovanie služieb v oblas | `results/verify/2006-0033.json` |
| 4 | `2006-0100.txt` | 100/2006: ktorou sa ustanovujú požiadavky na prírodnú liečivú vodu a prírodnú minerálnu vodu, podrob | `results/verify/2006-0100.json` |
| 5 | `2006-0447.txt` | 447/2006: o organizácii poskytovania zdravotnej starostlivosti v Zbore väzenskej a justičnej stráže | `results/verify/2006-0447.json` |
| 6 | `2007-0003.txt` | 3/2007: ktorou sa vyhlasujú ochranné pásma prírodných minerálnych zdrojov v Novej Ľubovni | `results/verify/2007-0003.json` |
| 7 | `2008-0640.txt` | 640/2008: o verejnej minimálnej sieti poskytovateľov zdravotnej starostlivosti | `results/verify/2008-0640.json` |
| 8 | `2012-0021.txt` | 21/2012: ktorou sa ustanovujú podrobnosti o internetovom výdaji liekov alebo zdravotníckych pomôcok | `results/verify/2012-0021.json` |
