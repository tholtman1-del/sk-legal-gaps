# sk-legal-gaps

> **Neoverené.** Každé zistenie v tomto repozitári vytvoril model AI a neskontroloval ho žiadny
> právnik ani iný človek. Ide o ukážku postupu, ktorý majú odborníci overiť a môžu na ňom stavať,
> nie o tvrdenie, že niektorý predpis je protizákonný, a nie o právne poradenstvo. Chyby, prosím,
> nahláste v záložke Issues.

Nástroj preveruje slovenské podzákonné predpisy (nariadenia vlády, vyhlášky ministerstiev) a hľadá
ustanovenia, ktoré nemusia mať platný zákonný základ. Je to slovenská replikácia štúdie Felixa
Ringeho a Linusa Folkertsa **„Legal Exploits“** (október 2026), v ktorej pomocou veľkých jazykových
modelov hľadali nemecké predpisy s ustanoveniami, ktoré nepokrýva splnomocnenie, na ktoré sa
odvolávajú. O štúdii písal
[The Register](https://www.theregister.com/ai-and-ml/2026/11/02/ai-could-break-legal-systems-by-finding-previously-hidden-loopholes/5307066).

> **Výstupom sú podnety na odborné preverenie, nie právne závery.** Pred zdieľaním si prečítajte
> [`docs/LEGAL_BACKGROUND.md`](docs/LEGAL_BACKGROUND.md) (ako sa nemecký test prenáša do
> slovenského práva a kde nie) a [`DISCLOSURE.md`](DISCLOSURE.md).

## Čo sa hľadá

Podľa **čl. 123** Ústavy SR môže ministerstvo vydať vyhlášku len „na základe a v medziach zákonov,
ak je na to zákonom splnomocnené“. Podľa **čl. 120** musí nariadenie vlády vykonávať zákon. Každý
takýto predpis sa začína úvodnou vetou, ktorá cituje splnomocňovacie ustanovenie:
*„Ministerstvo … podľa § 20c ods. 5 zákona č. 338/2000 Z. z. ustanovuje:“*.

Nástroj sa pri každom ustanovení (a pri novelizačných predpisoch pri každom novelizačnom bode) pýta:
**pokrýva ho naozaj splnomocnenie pre tohto vydavateľa v znení zákona, ktoré vtedy platilo?**

Typy medzier siahajú od vecných (`NO_STATUTORY_BASIS`, `EXCEEDS_DELEGATED_SCOPE`, `WRONG_ISSUER`,
`OBLIGATION_OR_RIGHTS_LIMIT_WITHOUT_LAW`, …) cez formálne (`MISCITED_BASIS`) až po neisté
(`BASIS_LATER_REPEALED`).

Jeden dôležitý rozdiel oproti Nemecku: na Slovensku **nie je ústavná povinnosť citovať
splnomocnenie** porovnateľná s čl. 80 ods. 1 tretej vety nemeckého Základného zákona a **neexistuje
automatická neplatnosť**. Účinnosť ustanovenia môže odňať len Ústavný súd. Nesprávne citácie preto
majú nízku prioritu a dôsledky, ktoré nástroj uvádza, sú formulované ako „kto by to mohol namietať
a ako“.

## Postup spracovania

```
Statický portál Slov-Lex ──crawl──▶ data/records/*.json ──lint──▶ data/lint.json
 (ročné zoznamy, história znení,    predpis + citované ustanovenia      deterministické príznaky,
  konsolidované znenia k dátumom)   ku dňu vydania a účinnosti +        určujú poradie
                                    všetky splnomocnenia v zákonoch
                                                │
                                   analyze (model, analytik) ──▶ data/analysis/*.json
                                                │                zistenia s citátmi
                                   verify  (model, skeptik)  ──▶ data/verify/*.json
                                                │                CONFIRMED / WEAKENED / REBUTTED
                                   report  ──────────────────▶ reports/candidates.md
                                                                 bez podrobností k vysokej škode
```

1. **`crawl`**: číta `static.slov-lex.sk` (robots.txt prehľadávanie povoľuje), štandardne jednu
   požiadavku za sekundu, a každú odpoveď ukladá do `data/cache/`. Ku každému predpisu zaznamená:
   * vyhlásený text a strojovo čitateľné odkazy z úvodnej vety na splnomocňovacie ustanovenia
     (napr. `#paragraf-20c.odsek-5`);
   * pri každom citovanom zákone konsolidované znenie platné **v deň vydania aj v deň účinnosti**
     (často sa líšia: vyhláška 5/2020 bola vydaná 27. decembra 2019 a cituje ustanovenia, ktoré
     nadobudli účinnosť až 1. januára 2020);
   * text každého citovaného ustanovenia, jeho úvodnú vetu a celý §, v ktorom je;
   * všetky splnomocnenia v týchto zákonoch, aby sa našiel základ, ktorý existuje, ale nebol
     citovaný, alebo úplne chýba;
   * či citované ustanovenie v aktuálnom znení zákona ešte existuje;
   * stav platnosti z histórie znení, nie z panela vzťahov. Zohľadní sa aj zrušenie zaznamenané len
     na stránke zrušujúceho predpisu („Predpis ruší“) a zrušenie uvedené len vo vyhlásenom texte
     zrušujúceho predpisu („Zrušuje sa vyhláška … č. 62/1994 Z. z.“, § 4 predpisu 252/1997). Rovnako
     časové obmedzenia v prechodných ustanoveniach („zostávajú platné a účinné do 31. decembra
     2013“, `CARRY_OVER_EXPIRED`). Vyhlásené zrušenie, ktoré nadobudne účinnosť až neskôr, sa za
     zrušenie nepovažuje. Novelizačný predpis sa považuje za *vyčerpaný*, keď zanikli všetky
     predpisy, ktoré mení. `sklegal status` to prepočíta pre uložené záznamy bez nového sťahovania.
2. **`lint`**: deterministické kontroly, ktoré nepotrebujú model:
   * `NO_PROVISION_CITED`;
   * `CITED_PROVISION_MISSING` (kotva neexistuje v žiadnom príslušnom znení). Mení sa na
     `CITED_PROVISION_NOT_CONSOLIDATED` (nízka), ak je ustanovenie vo vyhlásenom znení zákona a
     chýba len v konsolidáciách Slov-Lexu;
   * `CITED_PROVISION_NOT_ENABLING` (v citovanom ustanovení, jeho úvodných vetách ani v jeho § nie
     je splnomocňovací text). Je nízka, ak iné citované ustanovenie toho istého zákona splnomocňuje;
   * `DELEGATION_CHANGED_BEFORE_EFFECT`: citované ustanovenie splnomocňovalo v deň vydania predpisu,
     ale nie v deň jeho účinnosti;
   * `BASIS_GONE_WHILE_IN_FORCE`, alebo namiesto neho:
     * `BASIS_RENUMBERED`, ak sa text presunul (doslovne alebo preformulovaný s rovnakými kľúčovými
       slovami; pri rozsahu typu „písm. f) až h)“ sa porovnáva prvá citovaná položka);
     * `BASIS_CARRIED_OVER`, ak predpis udržiava prechodné ustanovenie. To ho môže v ktoromkoľvek
       zákone pomenovať číslom, alebo v samom zákone uviesť citovaný paragraf, napr. „vzory …
       ustanovené podľa § 15 v znení účinnom do 31. decembra 2019 zostávajú v platnosti“, alebo
       zachovať všetky predpisy vydané podľa zrušeného zákona bez ich pomenovania („predpisy vydané
       na základe doterajšieho zákona zostávajú v platnosti do nadobudnutia účinnosti predpisov
       vydaných na základe tohto zákona“; príznak potom uvádza, že ustanovenie platí len do
       nahradenia, čo treba overiť ručne), alebo považovať to, čo bolo určené podľa starých
       pravidiel, za určené podľa nového zákona, ak hovorí o predmete uvedenom v názve predpisu
       („ochranné pásma … určené podľa doterajších predpisov sa považujú za ochranné pásma určené
       podľa tohto zákona“, pri vyhláškach o kúpeľných ochranných pásmach; aj „vyhlásené do
       účinnosti tohto zákona“, „podľa predchádzajúcich právnych predpisov“ a všeobecná kategória
       ako „chránené územia“ pre chránenú krajinnú oblasť);
     * `AMENDMENT_BASIS_GONE` (nízka) pri novelizačnom predpise, ktorého základný predpis je stále
       v platnosti. Medzera sa posudzuje na zázname základného predpisu;
     * `BASIS_REBASED` (informácia), ak neskorší novelizačný predpis vznikol na základe dnes
       platného splnomocnenia (vydavateľ predpis „preukotvil“: vyhláška NBS 607/2008 podľa § 17e
       ods. 5 zákona 566/1992 z obdobia eura novelizovala vyhlášky, ktorých základ v § 17h zanikol);
     * nízka, ak predpis cituje aj dodnes platné splnomocnenie iného zákona (aproximačné nariadenia
       citujú popri vykonávanom zákone aj § 2 ods. 1 zákona 19/2002);
   * `BASIS_ACT_REPEALED`: predpis je platný, ale celý citovaný zákon zanikol;
   * `BASIS_REPEAL_SCHEDULED`: citovaný zákon má určený budúci koniec a predpis nie;
   * `AMENDMENT_SPENT` (informácia; takéto novely sa nepovažujú za platné);
   * `ONE_OFF_TERRITORIAL_CHANGE` (informácia): obce premenované, rozdelené alebo zlúčené ku dňu
     účinnosti;
   * `REPEALER_SPENT` (informácia): predpis len zrušil iné predpisy, takže už niet čo uplatňovať;
   * `RELATION_NOT_CITED`;
   * `CITATION_IMPRECISE` / `CITATION_FROM_TEXT` (informácia).

   Ručné verdikty v `reports/triage.json` (`false_positive`, `resolved`, `spent`, `carried_over`,
   `orphan`, `candidate`) uplatňuje `lint`. Vybavený záznam si ponechá príznaky, znížené na
   informáciu, a poznámku `TRIAGED`. `orphan` označuje skutočnú medzeru bez praktického účinku
   (predpis je vedený ako platný, jeho základ zanikol a vec dnes upravuje iný predpis); jeho
   príznaky ostávajú viditeľné ako nízke.
3. **`analyze`**: Claude číta predpis oproti jeho splnomocneniam, ustanovenie po ustanovení, a
   vracia JSON overený podľa schémy. Každé zistenie obsahuje citát predpisu, citát splnomocnenia,
   typ medzery, realistický dôsledok podľa slovenského práva, možnú škodu a istotu. Zadanie
   uprednostňuje presnosť: „väčšina predpisov medzeru nemá“.
4. **`verify`**: druhý, protistranný prechod háji ministerstvo. Zvažuje necitovaný základ, čl. 120
   ods. 1, právo EÚ, nenormatívne ustanovenia a chyby v údajoch (zlé znenie, prečíslovanie,
   čiastočne zobrazené rozsahy písmen). Prideľuje verdikt a zoznam vecí, ktoré musí overiť človek.
5. **`report`**: zoradená správa vo formáte Markdown. Kandidáti s vysokou možnou škodou sú v nej
   uvedení len číslom, na súkromné oznámenie.

## Rýchly štart

```bash
pip install -e '.[test]'
pytest -q

sklegal crawl --years 2024-2026            # ~4 s na predpis (závisí od siete), s vyrovnávacou pamäťou
sklegal status                             # obnoví stav platnosti uložených záznamov
sklegal lint                               # sekundy
sklegal analyze --limit 5 --dry-run        # zapíše zadania do data/prompts/, bez volania API

# Kroky s modelom potrebujú prístup ku Claude API:
ant auth login                             # alebo: export ANTHROPIC_API_KEY=...
sklegal analyze --min-score 2 --limit 20   # priebežne; najprv predpisy označené kontrolou
sklegal verify
sklegal report                             # → reports/candidates.md

# Celý korpus za polovičnú cenu cez Message Batches API:
sklegal analyze --batch submit   &&   sklegal analyze --batch collect
sklegal verify  --batch submit   &&   sklegal verify  --batch collect
```

Užitočné filtre: `--ids 5/2020,17/2026`, `--kinds vyhlaska`, `--in-force-only`, `--min-score N`,
`--area family,goods_consumer`.

### Oblasti práva

Slov-Lex nemá vecné triedenie, preto `sklegal/areas.py` priraďuje každému predpisu jednu alebo
viac oblastí. Používa v tomto poradí:
1. zákony, ktoré predpis cituje, napr. 36/2005 zákon o rodine → `family`,
   513/1991 Obchodný zákonník → `business`;
2. kľúčové slová v názve;
3. kľúčové slová v citovanom ustanovení, takže aproximačné nariadenie citujúce
   „§ 2 ods. 1 písm. g) zákona č. 19/2002 Z. z.“ (*ochrany spotrebiteľa*) → `goods_consumer`;
4. vydávajúce ministerstvo ako poslednú možnosť.

| Značka | Oblasť |
|---|---|
| `family` | rodina a deti |
| `social_labour` | práca a sociálne zabezpečenie |
| `goods_consumer` | výrobky, ochrana spotrebiteľa, ceny |
| `business` | obchodné spoločnosti, obchodné právo, konkurz, účtovníctvo, verejné obstarávanie |
| `tax_finance` | dane, rozpočet, bankovníctvo, poisťovníctvo |
| `health`, `agriculture_food`, `energy`, `transport`, `environment`, `construction_regional`, `education`, `justice`, `interior`, `defence`, `culture_sport`, `digital` | podľa názvu |
| `other` | nič sa nezhodovalo |

`--area` funguje pri `lint`, `analyze` a `report`. `lint` vypíše počty podľa oblastí a správa má
súhrnnú tabuľku podľa oblastí s kandidátmi zoskupenými po oblastiach. Triedenie spresníte tak, že
do tabuliek v `areas.py` doplníte číslo zákona alebo kľúčové slovo a znova spustíte `sklegal lint`
(bez nového sťahovania). Rozpory *medzi* oblasťami, napríklad medzi Občianskym zákonníkom a
zákonom o rodine, sa zatiaľ neanalyzujú.
Nastavenie modelu a úsilia: `--model` (štandardne `claude-opus-5-5`) a `--effort` (štandardne
`high`). Priame volania majú zapnuté náhradné modely pri odmietnutí na strane servera; vypnete ich
cez `--no-fallbacks`. Dávky náhradné modely nepodporujú.

### Približné náklady

Typický záznam má 10 – 30 tisíc vstupných tokenov; veľké vyhlášky s prílohami sú dlhšie (telo je
obmedzené na 150 tisíc znakov a skrátenie je výslovne označené). Pred tým, než čokoľvek miniete,
spustite `sklegal analyze --dry-run`, ktorý odhadne počet tokenov pre váš výber podľa počtu znakov.

### Bez kľúča k API: dávky pre relácie

`sklegal batches make analysis` rozdelí prácu na dávky, ktoré vedia relácie Claude Code spracovať
ručne. Každá dávka je priečinok v `batches/analysis/` s jedným súborom so zadaním na predpis
(presný text, ktorý by poslalo API) a zoznamom úloh `TASK.md`. Relácia prečíta
`batches/ANALYST.md` (rovnaké pokyny a schéma JSON ako pri `analyze`), pre každé zadanie zapíše
`results/analysis/<rok>-<číslo>.json`, skontroluje ich príkazom
`python3 -m sklegal.batches check <ID>` (len štandardná knižnica) a odošle. Celý protokol je v
`batches/README.md`.

Súčasná sada: 51 dávok (A001 – A051) pokrývajúcich 1 364 platných predpisov, ktoré nie sú novelami
a ešte nemajú analýzu, najviac po 30 predpisov alebo ~300 tisíc tokenov. A001 – A004 obsahujú 101
predpisov označených kontrolou. Po zlúčení výsledkov: `sklegal batches import`, potom
`sklegal batches make verify` pre skeptický druhý prechod (dávky V…, najlepšie v inej relácii, než
bola analytická) a potom `sklegal report`. Priebeh ukazuje `sklegal batches status`.

## Štruktúra repozitára

| Cesta | Účel |
|---|---|
| `sklegal/slovlex.py` | klient pre statický portál Slov-Lex s obmedzením rýchlosti a vyrovnávacou pamäťou |
| `sklegal/parse.py` | HTML → štruktúrované údaje: ročný zoznam, história znení, predpis, citácie, rozpoznanie splnomocnení |
| `sklegal/corpus.py` | skladá záznamy o predpisoch s časovo správnymi zneniami zákonov |
| `sklegal/status.py` | platnosť dnes, naplánovaný koniec, vyčerpané novely |
| `sklegal/lint.py` | deterministické kontroly |
| `sklegal/areas.py` | priraďovanie oblastí práva (rodina, tovar a spotrebitelia, podnikanie, …) |
| `sklegal/llm.py` | zadania, schémy JSON, priame a dávkové spúšťanie |
| `sklegal/batches.py` | pracovné balíky na analýzu a overenie v reláciách Claude Code |
| `batches/`, `results/` | dávky pre relácie a ich výsledky (sú v repozitári; `data/` nie) |
| `sklegal/report.py` | správa vo formáte Markdown |
| `docs/LEGAL_BACKGROUND.md` | nemecký a slovenský právny test, typy medzier, otvorené otázky |
| `docs/PILOT.md` | výsledky prvého behu nad rokmi 2023 – 2026 |
| `DISCLOSURE.md` | ako zaobchádzať so zisteniami |

## Obmedzenia

* **Rozsah.** Len predpisy vyhlásené s plným textom v Zbierke zákonov (*vyhlášky*, *nariadenia
  vlády*). *Výnosy* a *opatrenia* vyhlásené len oznámením a všeobecne záväzné nariadenia obcí
  (*VZN*, ktoré majú vlastný režim podľa čl. 68) nie sú zahrnuté.
* **Splnomocnenia mimo citovaných zákonov** model nedostáva, pozná ich len zo svojich vedomostí.
  Vyhláška sa môže opierať o zákon, ktorý necituje. Overovateľ to má zvážiť; skontrolovať to musí
  človek.
* **Kvalita údajov.** Konsolidované znenia na Slov-Lexe majú informatívny charakter. Záväzná je len
  Zbierka zákonov v podobe, v akej bola vyhlásená. Identifikátory kotiev sa môžu pri prečíslovaní
  ustanovení meniť.
* **Právny rámec** v `docs/LEGAL_BACKGROUND.md` označuje otvorené body značkou **[overiť]**.
  Zadania z neho vychádzajú.

## Verejný prehľad

`python3 dashboard/export.py <priečinok>` zapíše súbory CSV pre verejný prehľad a `zistenia.xml`
(všetky zistenia s podrobnosťami) z aktuálnych výsledkov, vrátane tých s vysokou možnou škodou
(pozri `DISCLOSURE.md`). `dashboard/page.html` je stránka, `dashboard/harky.json` obsahuje ručne
písané slovenské hárky k zisteniam ponúkaným recenzentovi. Export sa zastaví, ak hárky prestanú
zodpovedať tomuto výberu.

`python3 dashboard/static.py` zostaví tú istú stránku ako samostatný web v `docs/` (`index.html` a
`zistenia.xml`), ktorý sa dá čítať bez prihlásenia, napríklad cez GitHub Pages.
