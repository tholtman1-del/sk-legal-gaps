# Právne východiská: od nemeckých „legal exploits“ k slovenskému právu

> **Stav:** pracovná poznámka na vytvorenie preverovacieho nástroja. Nie je to právne poradenstvo.
> Body označené **[overiť]** vychádzajú z môjho najlepšieho porozumenia a pred zverejnením
> akéhokoľvek zistenia alebo spoľahnutím sa naň ich musí skontrolovať odborník na slovenské
> verejné právo.

## 1. Čo Ringe a Folkerts zistili v Nemecku

Felix Ringe a Linus Folkerts („Legal Exploits“, 28. októbra 2026, felixringe.com/legal-exploits)
použili veľké jazykové modely na vyhľadanie nemeckých nariadení (*Rechtsverordnungen*), ktorých
ustanovenia **nepokrýva zákonné splnomocnenie, na ktoré sa predpis odvoláva**. Všetky tri
zverejnené prípady sú **novelizačné predpisy**:

| Prípad | Predpis | Chyba | Tvrdený dôsledok |
|---|---|---|---|
| 1 | BKV § 9 ods. 5, dôvernosť podkladov poradnej rady (novela 2026) | cituje SGB VII § 9 ods. 1, ale zodpovedajúce splnomocnenie je § 9 ods. 1a štvrtá veta | druhá a tretia veta neplatné → podklady možno získať podľa zákona o slobode informácií (IFG) |
| 2 | AufenthV, príloha C, doplnenie Mali do zoznamu letiskových tranzitných víz (2015) | cituje § 69 a časti § 99 AufenthG, nie § 99 ods. 3a | zápis Mali neplatný → tranzit bez víza |
| 3 | príloha SAZV, doplnenie JSEC (2025) | vynecháva SG § 30c ods. 6 v spojení s § 93 ods. 2 bod 7 | zápis neplatný |

Právnou pákou je **čl. 80 ods. 1 tretia veta Základného zákona (Grundgesetz)**: nariadenie musí
uviesť svoj právny základ (*Zitiergebot*, povinnosť citovať) a Spolkový ústavný súd považuje
ustanovenia nepokryté citovaným základom za **neplatné**. Článok neuvádza postup spracovania,
zadania, názvy modelov ani úspešnosť. Tento repozitár si ich dodáva sám.

## 2. Slovenský rámec

### Kto môže vydávať podzákonné predpisy

| Predpis | Ústavný základ | Požiadavka |
|---|---|---|
| **Nariadenie vlády** | čl. 120 ods. 1 Ústavy SR: „Vláda na vykonanie zákona môže vydávať nariadenia.“ | Musí *vykonávať zákon* a zostať v jeho medziach. Pre nariadenia podľa čl. 120 ods. 1 **nie je potrebné osobitné splnomocnenie**. |
| **Aproximačné nariadenie vlády** (preberanie práva EÚ) | čl. 120 ods. 2 + zákon č. 19/2002 Z. z. **[overiť aktuálne znenie]** | Môže upravovať veci práva EÚ v medziach, ktoré určuje uvedený zákon. |
| **Vyhláška / výnos** ministerstva alebo iného ústredného orgánu | čl. 123: „…na základe a v medziach zákonov môžu vydávať všeobecne záväzné právne predpisy, **ak sú na to zákonom splnomocnené**.“ | Potrebuje **výslovné zákonné splnomocnenie** pre *tento* orgán a musí zostať v jeho medziach. |
| Každý predpis ukladajúci **povinnosti** | čl. 13 ods. 1 písm. a): povinnosti len „zákonom alebo na základe zákona, v jeho medziach“ | Vyhláška nemôže vytvárať povinnosti nad rámec, ktorý dovoľuje zákon. |
| Každý predpis **obmedzujúci základné práva** | čl. 13 ods. 2: medze „len zákonom“ | Podzákonné predpisy nemôžu obmedzovať základné práva. |

Slovenská obdoba nemeckého testu sa teda najostrejšie uplatňuje na **vyhlášky ministerstiev**. Pri
nariadeniach vlády je test voľnejší: *vykonáva* ustanovenie zákon a zostáva v jeho medziach?

### Citácia (úvodná veta)

Slovenské vyhlášky sa začínajú vetou: *„Ministerstvo … podľa § X ods. Y zákona č. …/… Z. z. …
ustanovuje:“*. Vyplýva to z **Legislatívnych pravidiel vlády SR** a z praxe tvorby predpisov,
**nie z Ústavy** **[overiť]**. Slovensko nemá výslovnú ústavnú povinnosť citovať, ktorá by
zodpovedala čl. 80 ods. 1 tretej vete Základného zákona.

**Dôsledok pre tento projekt.** Slovenská *nesprávna citácia* (ustanovenie pokryté necitovaným
platným splnomocnením) je pravdepodobne len formálna chyba, nie dôvod neplatnosti **[overiť]**.
Rozhodujúca otázka je **vecná**: pokrýva ustanovenie *vôbec nejaké* platné splnomocnenie pre
*tohto* vydavateľa? Nástroj preto medzery radí takto:

1. **Vecné medzery.** Ustanovenie nepokrýva žiadne splnomocnenie, vydavateľ je nesprávny,
   ustanovenie prekračuje splnomocnenie, odporuje zákonu alebo ukladá povinnosti či obmedzuje
   práva bez zákonného základu. Na týchto podnetoch záleží.
2. **Formálne medzery.** Citovaný základ je nesprávny alebo chýba, ale ustanovenie pokrýva
   necitované splnomocnenie. Uvádzajú sa s nižšou prioritou.
3. **Stratený základ.** Predpis je stále platný, ale jeho splnomocňovacie ustanovenie bolo neskôr
   zrušené alebo prepísané. Či takýto predpis zaniká, alebo platí, kým ho nezrušia, je podľa môjho
   porozumenia nevyjasnené **[overiť]**.

### Žiadna automatická neplatnosť

Nemecká doktrína považuje nepokryté ustanovenie za neplatné od začiatku. Na Slovensku je preskum
**sústredený na Ústavnom súde**:

* **Čl. 125 ods. 1 písm. b).** Súd rozhoduje, či sú nariadenia vlády a vyhlášky ministerstiev v
  súlade s Ústavou, ústavnými zákonmi, medzinárodnými zmluvami a **zákonmi**.
* **Čl. 125 ods. 3.** Ak zistí nesúlad, ustanovenia **strácajú účinnosť**. Vydavateľ ich musí do
  6 mesiacov uviesť do súladu, inak strácajú platnosť.
* **Čl. 130 ods. 1.** Návrh môže podať: najmenej pätina poslancov, prezident, vláda, súd,
  generálny prokurátor, verejný ochranca práv (vo svojej pôsobnosti) a ďalší **[overiť úplný
  zoznam]**.
* **Čl. 144 ods. 2.** Sudca, ktorý sa domnieva, že vyhláška použiteľná vo veci odporuje zákonu,
  musí konanie prerušiť a predložiť vec Ústavnému súdu **[overiť znenie]**.

Cesta „zneužitia“ na Slovensku je teda takáto: namietnuť chybu v konaní, aby ju súd predložil,
alebo ju priniesť niekomu, kto je oprávnený podať návrh. **Neplatí**, že „ustanovenie je neplatné
a môžem ho dnes ignorovať“. Pole `practical_consequence` pri každom podnete to musí odrážať.

## 3. Typy medzier, ktoré nástroj používa

| Kód | Význam | Zaradenie |
|---|---|---|
| `NO_STATUTORY_BASIS` | Ustanovenie nepokrýva žiadne splnomocnenie v citovanom zákone (ani zjavne inde) | vecná |
| `EXCEEDS_DELEGATED_SCOPE` | Splnomocnenie existuje, ale ustanovenie ide nad rámec jeho predmetu alebo medzí | vecná |
| `WRONG_ISSUER` | Splnomocnenie je určené inému orgánu (inému ministerstvu, vláde) | vecná |
| `CONTRA_LEGEM` | Ustanovenie odporuje zákonu, ktorý vykonáva | vecná |
| `OBLIGATION_OR_RIGHTS_LIMIT_WITHOUT_LAW` | Ukladá povinnosti alebo obmedzuje práva, ktoré zákon nepredpokladá (čl. 13) | vecná |
| `CITED_BASIS_NONEXISTENT` | Citované ustanovenie neexistovalo, keď bol predpis vydaný alebo nadobudol účinnosť | formálna → vecná, ak ho nič iné nepokrýva |
| `MISCITED_BASIS` | Pokryté len necitovaným splnomocnením | formálna |
| `BASIS_LATER_REPEALED` | Predpis je stále platný; jeho splnomocnenie zaniklo | neistá |
| `OTHER` | Čokoľvek iné, na čo sa má pozrieť človek | — |

## 4. Zodpovedné zaobchádzanie

Podľa postupu Ringeho a Folkertsa zverejňujte len podnety, ktorých zneužitie by nespôsobilo vážnu
škodu. Ostatné oznámte súkromne vydávajúcemu ministerstvu a podľa potreby Legislatívnej rade vlády
SR alebo subjektu oprávnenému podľa čl. 130. Pozri [`DISCLOSURE.md`](../DISCLOSURE.md).
