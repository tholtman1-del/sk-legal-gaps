# sk-legal-gaps

> **Unverified.** Every finding here was produced by an AI model and no lawyer or other person has
> checked it. This is a demonstration of a process for experts to check and build on, not a claim
> that any regulation is unlawful, and not legal advice. Please report mistakes under Issues.

Screen Slovak secondary legislation (government regulations, ministerial decrees) for
provisions that may lack a valid statutory basis. This is a Slovak replication of Felix Ringe
and Linus Folkerts' **"Legal Exploits"** (Oct 2026), which used LLMs to find German regulations
whose provisions are not covered by the enabling act they cite. The study was covered by
[The Register](https://www.theregister.com/ai-and-ml/2026/11/02/ai-could-break-legal-systems-by-finding-previously-hidden-loopholes/5307066).

> **Output = candidates for expert review, not legal conclusions.** Read
> [`docs/LEGAL_BACKGROUND.md`](docs/LEGAL_BACKGROUND.md) (how the German test translates to
> Slovak law, and where it does not) and [`DISCLOSURE.md`](DISCLOSURE.md) before sharing anything.

## What is being looked for

Under **Art. 123** of the Slovak Constitution, a ministry may issue a decree (*vyhláška*) only
"on the basis and within the limits of statutes, if empowered by statute". Under **Art. 120**,
a government regulation must implement a statute. Each such instrument opens with a formula
citing its enabling provision: *"Ministerstvo … podľa § 20c ods. 5 zákona č. 338/2000 Z. z.
ustanovuje:"*.

The tool asks, for every provision (and, for amending regulations, every amendment point):
**does a delegation to this issuer, in the version of the act in force at the time, actually
cover it?**

Gap types range from material (`NO_STATUTORY_BASIS`, `EXCEEDS_DELEGATED_SCOPE`, `WRONG_ISSUER`,
`OBLIGATION_OR_RIGHTS_LIMIT_WITHOUT_LAW`, …) to formal (`MISCITED_BASIS`) and uncertain
(`BASIS_LATER_REPEALED`).

One important difference from Germany: Slovakia has **no constitutional duty to cite**
comparable to Art. 80(1) sentence 3 of the Basic Law, and **no automatic nullity**. Only the
Constitutional Court can strip a provision of effect. So miscitations rank low, and the
consequences the tool reports are framed as "who could raise this, and how".

## Pipeline

```
Slov-Lex static portal ──crawl──▶ data/records/*.json ──lint──▶ data/lint.json
 (year index, version history,     regulation + cited provisions        deterministic flags,
  consolidated texts by date)      at issue & effective date +          used to order the queue
                                   all enabling clauses in cited acts
                                                │
                                   analyze (LLM, analyst) ──▶ data/analysis/*.json
                                                │                candidate findings, quoted
                                   verify  (LLM, sceptic)  ──▶ data/verify/*.json
                                                │                CONFIRMED / WEAKENED / REBUTTED
                                   report  ──────────────────▶ reports/candidates.md
                                                                 high-harm items withheld
```

1. **`crawl`**: reads `static.slov-lex.sk` (robots.txt allows crawling), one request per
   second by default, with every response cached in `data/cache/`. For each regulation it
   records:
   * the published text and the opening formula's machine-readable links to the enabling
     provisions (e.g. `#paragraf-20c.odsek-5`);
   * for each cited act, the consolidated version in force **on the issue date and on the
     effective date** (they often differ: decree 5/2020 was issued on 27 Dec 2019 and cites
     provisions that only took effect on 1 Jan 2020);
   * the text of each cited provision, its lead-in, and its enclosing §;
   * every enabling clause in those acts, to spot a basis that exists but was not cited, or is
     missing altogether;
   * whether the cited provision still exists in the act's current version;
   * in-force status from the version history, not the relations panel. A repeal recorded only on
     the repealing act's page ("Predpis ruší") is also honoured, as is a repeal stated only in the
     repealer's promulgated text ("Zrušuje sa vyhláška … č. 62/1994 Z. z.", 252/1997 § 4). So are time limits in
     transitional clauses ("zostávajú platné a účinné do 31. decembra 2013",
     `CARRY_OVER_EXPIRED`). A published repeal
     that takes effect later does not count as repealed. An amending regulation counts as
     *spent* once every regulation it amends has lapsed. `sklegal status` recomputes this for
     stored records without a full re-crawl.
2. **`lint`**: deterministic checks that need no model:
   * `NO_PROVISION_CITED`;
   * `CITED_PROVISION_MISSING` (the anchor exists in no relevant version). It becomes
     `CITED_PROVISION_NOT_CONSOLIDATED` (low) when the unit is in the act as published, so that
     only Slov-Lex's consolidations lack it;
   * `CITED_PROVISION_NOT_ENABLING` (no enabling language in the cited unit, its lead-ins or
     its §). It is low when another cited provision of the same act is enabling;
   * `DELEGATION_CHANGED_BEFORE_EFFECT`: the cited unit was enabling when the regulation was
     issued but not on its effective date;
   * `BASIS_GONE_WHILE_IN_FORCE`, or instead:
     * `BASIS_RENUMBERED` when the text moved (verbatim, or reworded with the same key words;
       for a range such as „písm. f) až h)“ the first cited item is matched);
     * `BASIS_CARRIED_OVER` when a transitional clause keeps the regulation alive. The clause
       may name it by number in any act, or name the cited section in the act itself, e.g.
       „vzory … ustanovené podľa § 15 v znení účinnom do 31. decembra 2019 zostávajú v
       platnosti“, or keep every regulation issued under the repealed act without naming it
       („predpisy vydané na základe doterajšieho zákona zostávajú v platnosti do nadobudnutia
       účinnosti predpisov vydaných na základe tohto zákona“; the flag then says the clause lasts
       only until a replacement, which has to be checked by hand), or deem what was set under
       the old rules to be set under the new act when the clause speaks of what the regulation's
       title is about („ochranné pásma … určené podľa doterajších predpisov sa považujú za
       ochranné pásma určené podľa tohto zákona“, for decrees declaring spa protection zones;
       also „vyhlásené do účinnosti tohto zákona“ and „podľa predchádzajúcich právnych predpisov“,
       and a general category such as „chránené územia“ for a protected landscape area);
     * `AMENDMENT_BASIS_GONE` (low) for an amending regulation whose base is still in force.
       The gap is judged on the base regulation's record;
     * `BASIS_REBASED` (info) when a later regulation amending it was issued under an enabling
       provision in force today (the issuer re-based it: NBS decree 607/2008 under the euro-era
       § 17e(5) of 566/1992 amended decrees whose § 17h basis was gone);
     * low when the regulation also cites an enabling provision of another act still in force
       (approximation decrees cite 19/2002 § 2(1) next to the act they implement);
   * `BASIS_ACT_REPEALED`: the regulation is in force but the whole cited act has lapsed;
   * `BASIS_REPEAL_SCHEDULED`: the cited act has a future end date and the regulation does not;
   * `AMENDMENT_SPENT` (informational; such amendments are not treated as in force);
   * `ONE_OFF_TERRITORIAL_CHANGE` (informational): municipalities renamed, divided or merged on
     the effective date;
   * `REPEALER_SPENT` (informational): the regulation only repealed other regulations, so
     nothing is left to apply;
   * `RELATION_NOT_CITED`;
   * `CITATION_IMPRECISE` / `CITATION_FROM_TEXT` (informational).

   Manual verdicts in `reports/triage.json` (`false_positive`, `resolved`, `spent`,
   `carried_over`, `orphan`, `candidate`) are applied by `lint`. A cleared record keeps its
   flags, downgraded to info, plus a `TRIAGED` note. `orphan` marks a real gap without practical
   effect (the regulation is listed as in force, its basis is gone, and its subject is now
   governed elsewhere); its flags stay visible as low.
3. **`analyze`**: Claude reads the regulation against its delegations, provision by provision,
   and returns schema-validated JSON. Each finding includes the regulation quote, the
   delegation quote, the gap type, the realistic Slovak-law consequence, harm potential and
   confidence. The prompt favours precision: "most regulations have no gap".
4. **`verify`**: a second, adversarial pass argues the ministry's side. It considers an
   uncited basis, Art. 120(1), EU law, non-normative provisions, and data artefacts (wrong
   version, renumbering, partially shown letter ranges). It assigns a verdict and a list of
   checks a human must make.
5. **`report`**: a ranked Markdown report. Candidates rated high harm are listed by id only,
   for private disclosure.

## Quick start

```bash
pip install -e '.[test]'
pytest -q

sklegal crawl --years 2024-2026            # ~4 s per regulation (network-bound), cached
sklegal status                             # refresh in-force status of stored records
sklegal lint                               # seconds
sklegal analyze --limit 5 --dry-run        # write prompts to data/prompts/, no API call

# Model stages need Claude API credentials:
ant auth login                             # or: export ANTHROPIC_API_KEY=...
sklegal analyze --min-score 2 --limit 20   # live, streamed; lint-flagged first
sklegal verify
sklegal report                             # → reports/candidates.md

# Whole corpus at half price via the Message Batches API:
sklegal analyze --batch submit   &&   sklegal analyze --batch collect
sklegal verify  --batch submit   &&   sklegal verify  --batch collect
```

Useful filters: `--ids 5/2020,17/2026`, `--kinds vyhlaska`, `--in-force-only`, `--min-score N`,
`--area family,goods_consumer`.

### Areas of law

Slov-Lex has no subject classification, so `sklegal/areas.py` tags each regulation with one or
more areas. It uses, in order:
1. the parent acts the regulation cites, e.g. 36/2005 zákon o rodine → `family`,
   513/1991 Obchodný zákonník → `business`;
2. keywords in the title;
3. keywords in the cited provision, so an approximation regulation citing
   „§ 2 ods. 1 písm. g) zákona č. 19/2002 Z. z.“ (*ochrany spotrebiteľa*) → `goods_consumer`;
4. the issuing ministry, as a fallback.

| Tag | Area |
|---|---|
| `family` | family and children |
| `social_labour` | labour and social security |
| `goods_consumer` | products, consumer protection, prices |
| `business` | companies, commercial and trade law, insolvency, accounting, procurement |
| `tax_finance` | tax, budget, banking, insurance |
| `health`, `agriculture_food`, `energy`, `transport`, `environment`, `construction_regional`, `education`, `justice`, `interior`, `defence`, `culture_sport`, `digital` | as named |
| `other` | nothing matched |

`--area` works on `lint`, `analyze` and `report`. `lint` prints counts per area, and the report
has a per-area summary table, with candidates grouped by area. To refine the tagging, add an act
number or keyword to the tables in `areas.py` and re-run `sklegal lint` (no re-crawl needed).
Analysis of conflicts *between* areas, such as the Civil Code against the Family Act, is not
covered yet.
Model and effort settings: `--model` (default `claude-opus-5-5`) and `--effort` (default `high`).
Live calls enable server-side refusal fallbacks; turn them off with `--no-fallbacks`. Batches
do not support fallbacks.

### Rough cost

A typical record renders to 10–30k input tokens; large decrees with annexes are longer (the
body is capped at 150k characters, with an explicit marker where text is cut). Run
`sklegal analyze --dry-run` for a character-based token estimate of your selection before
spending anything.

### Without an API key: session batches

`sklegal batches make analysis` splits the work into batches that Claude Code sessions can do by
hand. Each batch is a folder under `batches/analysis/` with one prompt file per regulation (the
exact text the API pipeline would send) and a `TASK.md` checklist. A session reads
`batches/ANALYST.md` (the same instructions and JSON schema as `analyze`), writes one
`results/analysis/<year>-<number>.json` per prompt, checks them with
`python3 -m sklegal.batches check <ID>` (standard library only) and pushes. The full protocol is in
`batches/README.md`.

The current set: 51 batches (A001–A051) covering the 1,364 regulations in force that are not
amendments and have no analysis yet, at most 30 regulations or ~300k tokens each. A001–A004 hold
the 101 lint-flagged regulations. After merging results: `sklegal batches import`, then
`sklegal batches make verify` for the sceptical second pass (V… batches, best done by a different
session than the analyst), then `sklegal report`. `sklegal batches status` shows progress.

## Repository layout

| Path | Purpose |
|---|---|
| `sklegal/slovlex.py` | rate-limited, cached HTTP client for the static Slov-Lex portal |
| `sklegal/parse.py` | HTML → structured data: year index, version history, regulation, citations, delegation detection |
| `sklegal/corpus.py` | assembles per-regulation records with the time-correct statute versions |
| `sklegal/status.py` | in force today, scheduled end, spent amendments |
| `sklegal/lint.py` | deterministic checks |
| `sklegal/areas.py` | area-of-law tagging (family, goods/consumers, business, …) |
| `sklegal/llm.py` | prompts, JSON schemas, live and batch execution |
| `sklegal/batches.py` | work packets for running analyze/verify in Claude Code sessions |
| `batches/`, `results/` | the session batches and their results (committed; `data/` is not) |
| `sklegal/report.py` | Markdown report |
| `docs/LEGAL_BACKGROUND.md` | German vs Slovak legal test, gap taxonomy, open questions to verify |
| `docs/PILOT.md` | results of a first run over 2023–2026 |
| `DISCLOSURE.md` | how to handle findings |

## Limitations

* **Scope.** Only instruments published with full text in the Collection of Laws (*vyhlášky*,
  *nariadenia vlády*). *Výnosy* and *opatrenia* published only by notice, and municipal
  ordinances (*VZN*, which have their own Art. 68 regime), are not covered.
* **Delegations outside the cited acts** are not supplied to the model, except through what the
  model knows. A decree may rest on an act it does not cite. The verifier is told to consider
  this; a human must check it.
* **Data quality.** Consolidated versions on Slov-Lex are informative, not authoritative. Only
  the Collection of Laws as published is binding. Anchor IDs can change when provisions are
  renumbered.
* **The legal framing** in `docs/LEGAL_BACKGROUND.md` marks its open points **[verify]**.
  The prompts depend on it.

## Public dashboard

`python3 dashboard/export.py <outdir>` writes the dashboard's CSV files and `zistenia.xml` (every finding with its details) from the current results, including those rated high harm (see `DISCLOSURE.md`). `dashboard/page.html` is the page, `dashboard/harky.json` the hand-written Slovak sheets for the findings offered to a reviewer. The export stops if the sheets no longer match that short list.

`python3 dashboard/static.py` builds the same page as a standalone site in `docs/` (`index.html` and `zistenia.xml`), readable without any sign-in, for example with GitHub Pages.
