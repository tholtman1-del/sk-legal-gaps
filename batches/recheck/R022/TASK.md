# Batch R022 (recheck, 8 regulations)

Follow `batches/README.md`. Instructions and output schema: `batches/RECHECKER.md`.
Write one result per prompt to `results/recheck/<same name>.json`, then run
`python3 -m sklegal.batches check R022`, commit only those result files and push.

| # | Prompt | Regulation | Result |
|---|---|---|---|
| 1 | `1998-0263.txt` | 263/1998: ktorým sa vyhlasuje záväzná časť územného plánu veľkého územného celku Banskobystrický kra | `results/recheck/1998-0263.json` |
| 2 | `2002-0528.txt` | 528/2002: ktorým sa vyhlasuje záväzná časť Koncepcie územného rozvoja Slovenska 2001 | `results/recheck/2002-0528.json` |
| 3 | `2003-0307.txt` | 307/2003: ktorým sa upravujú požiadavky na zdravie zvierat pri obchode a dovoze produktov živočíšneh | `results/recheck/2003-0307.json` |
| 4 | `2019-0361.txt` | 361/2019: o vzdelávaní v profesijnom rozvoji | `results/recheck/2019-0361.json` |
| 5 | `2007-0050.txt` | 50/2007: o registrácii odrôd pestovaných rastlín | `results/recheck/2007-0050.json` |
| 6 | `2020-0397.txt` | 397/2020: o centrálnom registri evidencie publikačnej činnosti a centrálnom registri evidencie umele | `results/recheck/2020-0397.json` |
| 7 | `1998-0149.txt` | 149/1998: ktorým sa vyhlasuje záväzná časť územného plánu veľkého územného celku Trenčiansky kraj | `results/recheck/1998-0149.json` |
| 8 | `1998-0223.txt` | 223/1998: ktorým sa vyhlasuje záväzná časť územného plánu veľkého územného celku Žilinský kraj | `results/recheck/1998-0223.json` |
