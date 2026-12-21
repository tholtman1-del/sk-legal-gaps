# Batch V004 (verify, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V004`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `2005-0159.txt` | 159/2005: ktorou sa ustanovuje rozsah odbornej prípravy a požadovaných vedomostí pre skúšky odbornej | `results/verify/2005-0159.json` |
| 2 | `2005-0291.txt` | 291/2005: o vzdelávacom poriadku správcov v oblasti konkurzu a reštrukturalizácie | `results/verify/2005-0291.json` |
| 3 | `2005-0507.txt` | 507/2005: ktorou sa upravujú podrobnosti o povoľovaní terapeutického použitia hromadne vyrábaných li | `results/verify/2005-0507.json` |
| 4 | `2005-0665.txt` | 665/2005: ktorou sa vykonávajú niektoré ustanovenia zákona č. 7/2005 Z. z. o konkurze a reštruktural | `results/verify/2005-0665.json` |
| 5 | `2007-0052.txt` | 52/2007: ktorým sa ustanovujú požiadavky na uvádzanie osiva krmovín na trh | `results/verify/2007-0052.json` |
| 6 | `2007-0054.txt` | 54/2007: ktorým sa ustanovujú požiadavky na uvádzanie sadiva a sadeníc zelenín na trh | `results/verify/2007-0054.json` |
| 7 | `2007-0055.txt` | 55/2007: ktorým sa ustanovujú požiadavky na uvádzanie sadiva zemiakov na trh | `results/verify/2007-0055.json` |
| 8 | `2007-0056.txt` | 56/2007: ktorým sa ustanovujú požiadavky na uvádzanie množiteľského materiálu okrasných rastlín na  | `results/verify/2007-0056.json` |
