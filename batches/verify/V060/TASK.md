# Batch V060 (verify, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/VERIFIER.md`.
Write one result per prompt to `results/verify/<same name>.json`, then run
`python3 -m sklegal.batches check V060`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `1993-0024.txt` | 24/1993: o postupe pri uplatnení nároku na odpočet zaplatenej dane z obratu a dovoznej dane pri zás | `results/verify/1993-0024.json` |
| 2 | `1993-0055.txt` | 55/1993: ktorým sa oslobodzujú od dane z príjmov dotácie poskytované zo štátneho rozpočtu pre podni | `results/verify/1993-0055.json` |
| 3 | `2006-0052.txt` | 52/2006: o odbornej spôsobilosti | `results/verify/2006-0052.json` |
| 4 | `2019-0400.txt` | 400/2019: ktorou sa vydáva Etický kódex štátneho zamestnanca | `results/verify/2019-0400.json` |
| 5 | `2020-0076.txt` | 76/2020: o spôsobe určenia poklesu čistého obratu a príjmov z podnikania a z inej samostatnej zárob | `results/verify/2020-0076.json` |
| 6 | `2020-0131.txt` | 131/2020: o splatnosti poistného na sociálne poistenie v čase mimoriadnej situácie, núdzového stavu  | `results/verify/2020-0131.json` |
| 7 | `2020-0445.txt` | 445/2020: ktorou sa ustanovuje rozsah a spôsob získavania údajov o hazardných hrách zo servera prevá | `results/verify/2020-0445.json` |
| 8 | `2023-0113.txt` | 113/2023: o záujme Slovenskej republiky udeliť národné vízum vybraným skupinám štátnych príslušníkov | `results/verify/2023-0113.json` |
