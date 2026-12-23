# Pilotný beh: Zbierka zákonov 2023 – 2026

**Dátum:** 13. decembra 2026 · **Rozsah:** všetky nariadenia vlády a vyhlášky ministerstiev
vyhlásené s plným textom v rokoch 2023 – 2026 · **Vykonané kroky:** crawl a lint.
Kroky s modelom (`analyze`, `verify`) sa **nespustili**, lebo v použitom prostredí nebol prístup k
API. Všetko nižšie pochádza z deterministických krokov a z ručnej kontroly každého zvyšného
príznaku.

## Korpus

| | |
|---|---|
| Preverené predpisy | 6 042 (všetky vyhlášky, nariadenia vlády, výnosy a opatrenia z rokov 1993 – 2026) |
| Stále v platnosti (13. 12. 2026) | 2 779, z toho 1 379 nie je novelizačných |
| Stránky uložené zo static.slov-lex.sk | ~16 900 (nové zostavenie z pamäte nepotrebuje žiadne požiadavky) |
| Čas sťahovania | prvý pilot (2023 – 2026, 743 záznamov) trval ~45 minút; roky 1993 – 2022 niekoľko hodín, po jednotlivých rokoch |

Počty podľa oblastí sú v `reports/candidates.md` („By area“).

### Výsledok úplného behu (1993 – 2026)

* 2 104 záznamov má nejaký príznak kontroly; takmer všetky sú informatívne alebo nízke (vyčerpané
  novely, prečíslované ustanovenia, zachovanie prechodnými ustanoveniami, časovo obmedzené
  opatrenia).
* 53 záznamov bolo posúdených ručne (`reports/triage.json`): 3 **kandidáti**, 19 osirelých, 18
  vyčerpaných, 8 zachovaných, 4 vyriešené, 1 falošný poplach.
* Po posúdení majú strednú úroveň len traja kandidáti: **29/2023**, **323/2008** (v znení
  542/2021) a **164/2003**. Žiadny záznam nemá vysokú úroveň.
* Väčšina skutočných medzier v staršom práve sú *osirelé* predpisy: stále vedené ako platné, so
  zaniknutým základom a s vecou, ktorú dnes upravuje iný predpis. Sú to nálezy z oblasti právnej
  hygieny, nie živé konflikty.
* Beh odhalil aj chyby v údajoch Slov-Lexu o platnosti: zrušenia nezaznamenané na žiadnej stránke
  (62/1994 zrušený § 4 predpisu 252/1997, spolu 11 záznamov), otvorené znenia, po ktorých
  nasledujú ďalšie (291/2014), a zrušujúce predpisy bez datovanej histórie (35/2025). Nástroj
  dnes opravuje všetky tri.

## Výsledky kontroly a čo pilot naučil detektor

Prvý prechod kontroly označil 329 predpisov. Takmer všetky boli **artefakty**, čo viedlo k piatim
opravám, ktoré sú dnes v kóde:

1. **Novšia formulácia.** Novšie zákony splnomocňujú cez *„vykonávací (právny) predpis“* namiesto
   *„všeobecne záväzný právny predpis“*. Medzi slovami *„môže“* a *„nariadením vlády ustanoviť“*
   bývajú aj dlhé vsuvky.
2. **Budúce znenia.** Slov-Lex uvádza aj konsolidované znenia, ktoré nadobudnú účinnosť v
   budúcnosti (niektoré až v roku 2029). „Aktuálne“ musí znamenať *platné dnes*.
3. **Prečíslovanie.** Novely často prečíslujú odseky: § 77 ods. 8 predpisu 8/2009 sa stal § 77
   ods. 6 a § 155 ods. 11 predpisu 245/2008 sa stal § 155 ods. 9. Zostavovač dnes hľadá citovaný
   text v dnes platnom zákone a hlási `BASIS_RENUMBERED` (informácia), ak inde nájde zhodu aspoň
   90 %.
4. **Porovnanie rovnakého s rovnakým.** Kontrola splnomocnenia „vtedy“ započítavala úvodnú vetu,
   kontrola „teraz“ nie.
5. **Rozloženie stránky.** Niektoré predpisy majú úvodnú vetu v `predpis.odsek-1` a podpisový blok
   používa rovnaké identifikátory. Parser dnes vyberá úvodnú vetu podľa polohy aj znenia.

Po opravách:

| Príznak | Počet | Po ručnej kontrole |
|---|---|---|
| `CITED_PROVISION_MISSING` | 0 | Každé citované ustanovenie existuje v znení platnom v deň vydania alebo účinnosti. |
| `BASIS_RENUMBERED` (informácia) | 19 | Splnomocnenie pretrváva pod novým číslom. |
| `BASIS_GONE_WHILE_IN_FORCE` | 2 | **2 kandidáti** (nižšie). |
| `BASIS_NO_LONGER_ENABLING` | 4 | 1 preformulované a presunuté (358/2023 → § 9b ods. 19 zákona 576/2004); 3 novely medzičasom zrušeného predpisu o odmenách väzňov (vec prešla na ministerstvo podľa § 102 ods. 1 zákona 475/2005). |
| `CITED_PROVISION_NOT_ENABLING` | 2 | 11/2025 vykonáva § 449 ods. 2 Občianskeho zákonníka podľa čl. 120 ods. 1, čo je pri nariadení vlády prípustné. 127/2026 je zrušenie (pozri riadok vyššie). |
| `NO_PROVISION_CITED` | 1 | 371/2023 používa vetu podľa čl. 120 ods. 1 *„na vykonanie zákona č. 5/2004 Z. z.“*, čo je prípustné. |

**Záver:** mechanické chyby v citáciách sú v novšej slovenskej legislatíve zriedkavé. Úvodné vety
sú generované strojovo a prepojené odkazmi a žiadny zo 743 predpisov necituje ustanovenie, ktoré by
neexistovalo. Tak ako v nemeckej štúdii, zaujímavá otázka je vecná: *pokrýva* citované
splnomocnenie každé ustanovenie? Na tú dokáže odpovedať len krok s modelom.

## Kandidáti na odborné preverenie

Všetci neoverení. Pred zdieľaním pozri `DISCLOSURE.md`.

### A. Základ odstránený, predpis stále v platnosti

1. **29/2023 Z. z.** (vyhláška Ministerstva zdravotníctva o „okolnostiach hodných osobitného
   zreteľa“ pre osobitnú cenovú reguláciu liekov). Cituje **§ 21 ods. 15 zákona č. 363/2011
   Z. z.** Toto ustanovenie v znení účinnom od 1. novembra 2026 chýba. Prechodné ustanovenie § 98k
   odkazuje na konania podľa § 21 „v znení účinnom do 31. októbra 2026“. Treba overiť: či
   novelizujúci zákon vyhlášku výslovne alebo nepriamo nezrušil, alebo systém nenahradil.
2. **22/2024 Z. z.** (novela nariadenia vlády o príspevku na ubytovanie). Cituje **§ 27k ods. 9
   zákona č. 91/2010 Z. z.** (podpora cestovného ruchu). V dnes platnom znení nezostalo žiadne
   splnomocnenie k príspevkom na ubytovanie. Treba overiť: či sa systém nepresunul do iného zákona
   (porov. § 36a zákona 480/2002) a či základné nariadenie nebolo zrušené.

Či slovenský predpis po zrušení splnomocňovacieho ustanovenia zaniká, alebo platí, kým ho
nezrušia alebo nevyslovia jeho nesúlad, je jeden z otvorených bodov **[overiť]** v
`LEGAL_BACKGROUND.md`.

### B. Splnomocnenie určené inému (predchádzajúcemu) orgánu

3. **Vyhlášky Ministerstva hospodárstva o dovoze potravín z Ukrajiny.** 131/2023 (zákaz;
   novelizovaná 158/2023 a zrušená 167/2023) a 364/2023 (nadväzujúci zákaz, stále platný;
   novelizovaný 447/2023 a 17/2025). Opierajú sa o **§ 56 ods. 1 písm. a) zákona č. 42/1980 Zb.**
   Toto splnomocnenie patrí *federálnemu ministerstvu zahraničného obchodu ČSSR*. Ide o otázku typu
   `WRONG_ISSUER`: zjavnou obranou je prechod pôsobnosti, ktorý treba overiť podľa kompetenčného
   zákona. Obchodné opatrenia navyše patria do výlučnej právomoci EÚ. O tejto sérii sa vtedy veľa
   písalo; je uvedená ako skúška, že postup vynesie na povrch známe sporné predpisy, nie ako objav.

## Analýza 15 predpisov priamo v relácii (13. 12. 2026)

Kľúč k API nebol, preto kroky analytika a overovateľa urobila ručne relácia Claude Code, nie
`sklegal analyze`/`verify`. Vstupom boli zadania z `analyze --dry-run` a doplnkové texty zákonov
zo Slov-Lexu. Výsledky sú vo formáte postupu (`data/analysis/`, `data/verify/`, každý s poznámkou
`_meta`) a správa je v `reports/candidates.md`. **Nezávislosť je znížená:** ten istý model v tom
istom kontexte každé zistenie napísal aj napádal.

Vzorka: 4 kandidáti z kontroly a 3 predpisy z rodinného práva, 4 o tovare a spotrebiteľoch a 4
obchodné. Výsledok: 10 zistení v 7 predpisoch. 4 boli CONFIRMED a 6 WEAKENED. Žiadne nemá vysokú
škodu.

| Predpis | Zistenie | Verdikt |
|---|---|---|
| 29/2023 (MZ, cenová regulácia liekov) | Základ zrušil zákon 258/2026, ale vyhláška nebola zrušená a stále je vedená ako platná | CONFIRMED (právna hygiena, nízka škoda) |
| 22/2024 | Bez zistenia: vyčerpaná novela, základný predpis zrušený. **Artefakt nástroja** | – |
| 131/2023, 364/2023 (MH, zákazy ukrajinských potravín) | Rozpor s výlučnou obchodnou právomocou EÚ; splnomocnenie federálneho ministerstva (WRONG_ISSUER, oslabené na MISCITED_BASIS) | CONFIRMED / WEAKENED |
| 352/2025 (NV, mimoriadne sociálne dotácie) | § 3ya ods. 6 predpokladá, že sú splnené podmienky § 8a rozpočtových pravidiel z *iného* zákona (523/2004), čo § 15a zákona 544/2010 nedovoľuje; mimoriadna doložka použitá na bežné náklady regionálnych sociálnych služieb | CONFIRMED / WEAKENED |
| 11/2025 (NV, náklady pohrebu podľa Občianskeho zákonníka) | Viaže „primerané“ náklady pohrebu na strop 2 324,40 € zo sociálneho poistenia. Možné obmedzenie nároku na náhradu škody v nariadení podľa čl. 120 ods. 1, len kým nenadobudne účinnosť nový Občiansky zákonník 260/2026 (1. 7. 2027) | WEAKENED |
| 237/2026 (MF, strop cien pohonných látok) | Nevymedzená „nákupná cena“ (vnútroskupinová transferová cena) oslabuje strop marže | WEAKENED |
| 112/2026 (MH, označovanie obuvi) | Výnimka pre REACH sa v smernici 94/11/ES nenašla; prakticky prázdna | WEAKENED |
| 222/2026, 5/2025, 174/2026, 143/2026, 178/2026, 421/2025, 247/2025 | Bez zistenia | – |

Čo to ukazuje: v tejto vzorke najzaujímavejšie výsledky priniesla **kontrola predpisu oproti iným
zákonom** (523/2004 pri 352/2025, nový Občiansky zákonník pri 11/2025). Žiadna kontrola citácií ich
nezachytí a kontrola neoznačila ani jeden z týchto predpisov.

### Obnovenie stavu platnosti (v ten istý deň)

`sklegal status` prepočítal platnosť všetkých 743 záznamov. Stav sa zmenil pri 76 záznamoch. 32
noviel je dnes označených ako vyčerpané (ich základný predpis zanikol). 24 záznamov, ktoré boli
nesprávne vedené ako neplatné, sa zostavilo nanovo s kontrolou oproti dnes platnému zneniu zákona.

Nové výsledky kontroly:

* **BASIS_ACT_REPEALED** (zrušený celý citovaný zákon): tri prípady, všetky vysvetlené prechodnými
  ustanoveniami.
  - 151/2024 a jeho novela 36/2025 (príspevok na ubytovanie odídencov) sa opierajú o zákon o azyle
    480/2002. Ten zrušil zákon 69/2026 od 12. júna 2026, ale § 90 zákona 69/2026 ponecháva
    151/2024 v platnosti do nového vykonávacieho predpisu podľa § 69 ods. 18. Nástroj to dnes
    rozpozná (`BASIS_CARRIED_OVER`).
  - 38/2025 mení vyhlášku 453/2000 podľa starého stavebného zákona 50/1976 (zrušeného od 1. apríla
    2025). Vyhlášku 453/2000 ponecháva v platnosti „najneskôr do 31. marca 2027“ stavebný zákon
    **25/2025**, nie zákon, ktorý zrušil 50/1976 (200/2022). Nástroj dnes hľadá takéto ustanovenie
    vo všetkých uložených zákonoch a nachádza 25/2025. Pozor: Slov-Lex pri 453/2000 neuvádza
    koniec platnosti, hoci ho zákon určuje.
* **BASIS_REPEAL_SCHEDULED**: 11/2025. Informácia: menené nariadenie 87/1995 sa zrušuje spolu s
  Občianskym zákonníkom z roku 1964 dňom 30. júna 2027 (§ 1919 bod 6 zákona 260/2026).
* 352/2025: mimoriadna situácia vyhlásená vládou 26. februára 2022 (prílev osôb z Ukrajiny) podľa
  mesačnej správy Ministerstva vnútra 12/2025 v decembri 2025 stále trvala. Časová podmienka § 15a
  zákona 544/2010 bola teda splnená.

### Posúdenie príznakov za roky 1993 – 2026 (13. 12. 2026)

Verdikty sú v `reports/triage.json` a uplatňuje ich `lint`.

| Záznam | Príznak | Verdikt |
|---|---|---|
| 29/2019 | `CITED_PROVISION_MISSING` | Cituje „§ 66 písm. l) a o)“ zákona 221/2006, kde má § odseky; písmená sú v ods. 1. Dnes `CITATION_IMPRECISE` (informácia). |
| 197/2018 | `NO_PROVISION_CITED` | Slov-Lex nemá v úvodnej vete odkaz; citácia sa dnes číta z textu. |
| 367/2019, 63/2017 | `CITED_PROVISION_NOT_ENABLING` | § 15 ods. 5 zákona 563/2009 prestal 1. januára 2020 splnomocňovať na vzory daňových priznaní vyhláškou, čo je aj deň účinnosti 367/2019. § 165i ods. 1 ponecháva v platnosti vzory určené podľa starého § 15. **Zachované** (nový všeobecný detektor). |
| 223/2021 | `CITED_PROVISION_NOT_ENABLING` | Cituje doterajší § 4 ods. 2 colného zákona, aby zrušil vzor vyhlásenia o hotovosti. Konzistentné: **falošný poplach**. |
| 161/2016, 36/2017, 197/2017 | `BASIS_GONE_WHILE_IN_FORCE` | Splnomocnenie k vývozným náhradám (§ 31 ods. 1 zákona 199/2004) zaniklo a zanikol aj vykonávací text v 161/2016. **Vyriešené**. |
| 253/2020 | `BASIS_GONE_WHILE_IN_FORCE` | Dočasná ochrana z obdobia COVID, predĺžiteľná len do 31. decembra 2020. **Vyčerpané**. |
| 287/2019 | `CITED_PROVISION_NOT_ENABLING` | Popri splnomocňovacom § 22 zákona 18/1996 cituje aj hmotnoprávny § 3 ods. 3. Dnes automaticky nízka. |
| 110/2016 | `BASIS_GONE_WHILE_IN_FORCE` | § 100 ods. 1 písm. f) – h) zákona o športe 440/2015 sú dnes § 100 ods. 1 písm. a) – c) (Ministerstvo športu). Nástroj porovnával celý odsek namiesto citovaných písmen; opravené a záznam dnes ukazuje `BASIS_RENUMBERED`. |
| 215 – 218/2015, 280/2015 | `BASIS_GONE_WHILE_IN_FORCE` | Predpisy rozširujúce kolektívnu zmluvu na odvetvie; trvajú tak dlho ako zmluva. Dnes `COLLECTIVE_AGREEMENT_EXTENSION` (informácia). |
| 84, 222, 449/2015, 292/2015 | `BASIS_ACT_REPEALED` | Občiansky súdny poriadok 99/1963 zanikol v roku 2016, ale ostatné citované zákony (757/2004, 301/2005, 233/1995) a menené vyhlášky stále platia. Dnes nízka. |
| 394/2014, 85/2014 | `BASIS_ACT_REPEALED` / `BASIS_GONE_WHILE_IN_FORCE` | Platové tarify na rok 2015 a kvóta SO₂ na rok 2015: **vyčerpané** jednoročné opatrenia. |
| 253/2014, 252/2014, 254/2014, 397/2014 | `CITED_PROVISION_NOT_ENABLING` / `NO_PROVISION_CITED` | Medzery detektora, dnes opravené: „vyhlási … všeobecne záväzným právnym predpisom“ sa číta ako splnomocnenie; počíta sa spolu citované ustanovenie ktoréhokoľvek zákona; zákony odkázané bez kotvy sa čítajú z textu. |
| 91/2013 | `BASIS_ACT_REPEALED` | Zákon 452/2021 ju ponechal najviac na šesť mesiacov; zanikla 31. júla 2022 (nahradená 224/2024). Dnes `CARRY_OVER_EXPIRED`. |
| 11/2013 | `BASIS_ACT_REPEALED` | Vzor žiadosti o investičnú pomoc v cestovnom ruchu podľa nahradeného zákona 561/2007: **vyčerpané**. |
| 422/2012 | `BASIS_GONE_WHILE_IN_FORCE` | § 6 ods. 8 zákona 314/2012 sa stal § 6 ods. 7, preformulovaný na úvodnú vetu a písmená; dnes sa spáruje. |
| 189, 216 – 219/2011 | `BASIS_ACT_REPEALED` | § 43 ods. 3 zákona 250/2012: „zostávajú platné a účinné do 31. decembra 2013“. Zanikli zo zákona (`CARRY_OVER_EXPIRED`). |
| 134/2011, 135/2011 | `BASIS_GONE_WHILE_IN_FORCE` | Zrušené § 15 zákona 392/2015. Zrušenie je uvedené len na stránke zrušujúceho predpisu; index zrušení ho dnes zachytí. |
| 536/2011 | `CITED_PROVISION_MISSING` | § 53 ods. 6 zákona 530/2011 je vo vyhlásenom texte, ale chýba vo všetkých konsolidáciách Slov-Lexu. Dnes `CITED_PROVISION_NOT_CONSOLIDATED` (nízka). |
| 461/2011 | `BASIS_ACT_REPEALED` | Zmeny KURS 2001 podľa starého stavebného zákona; § 40b ods. 4 zákona 200/2022 uplatňuje záväzné časti schválené podľa starých pravidiel až do novej KURS (do 31. marca 2027). **Zachované** (nepriamo). |
| 409/2010 | `BASIS_ACT_REPEALED` | Vianočný príspevok „v roku 2010“. Dnes `TIME_LIMITED_BY_TITLE` (informácia). |
| 312/2010, 448/2010 | `NO_PROVISION_CITED` | Neštandardné značkovanie (úvodná veta v bloku názvu / v Čl. I); parser ju dnes nájde. |
| 21/2009 | `BASIS_ACT_REPEALED` | Zrušený predpisom 357/2015; história nemá dátum konca. Zrušenie účinným predpisom dnes prevažuje nad otvorenou históriou. |
| 365/2009 | `BASIS_GONE_WHILE_IN_FORCE` | § 6 ods. 12 písm. b) zákona 581/2004 sa stal § 6 ods. 6 písm. b) (podobnosť 85 %, to isté písmeno): prečíslované. |
| 246/2009 | `BASIS_GONE_WHILE_IN_FORCE` | Čl. I zrušil § 18 opatrenia NBS 180/2012 skôr, než základ zanikol; zostal len vyčerpaný novelizačný článok. **Vyriešené**. |
| 323/2009, 324/2009 | `BASIS_ACT_REPEALED` | Jednoročné sumy (akademický rok 2010/2011; sumy dávok podľa nahradeného zákona 599/2003). **Vyčerpané**. |
| 523/2008, 549 – 550/2008, 40/2008 | `DELEGATION_CHANGED_BEFORE_EFFECT` / `BASIS_ACT_REPEALED` | Novelizačné predpisy: problém základu sa posudzuje na menenom predpise. Všetky príznaky základu pri novele sú dnes nízke; základný predpis sa číta z názvu, ak Slov-Lex nemá vzťah „Predpis mení“. |
| 420/2008, 336/2008 | `BASIS_ACT_REPEALED` | Limity školného „na akademický rok 2009/2010“ (dnes rozpoznané z tela predpisu) a sumy dávok v slovenských korunách: **vyčerpané**. |
| 319/2008, 48/2008, 57/2015 | `CITED_PROVISION_NOT_ENABLING` / `MISSING` | Odkaz Slov-Lexu smeruje na iný §, než uvádza jeho vlastný text (§ 89 → #paragraf-90). Dnes sa sleduje text (`CITATION_LINK_FIXED`). |
| 342/2008 | `CITED_PROVISION_NOT_ENABLING` | „ustanoví osobitný predpis, ktorý vydá ministerstvo“ sa dnes číta ako splnomocnenie. |
| 418/2006 | `BASIS_ACT_REPEALED` | Jednorazové odpustenie nedoplatkov sankcií na daniach k 1. januáru 2007 podľa 511/1992: **vyčerpané**. |
| 619/2006 | `BASIS_GONE_WHILE_IN_FORCE` | Vzor MF pre mesačné hlásenie o liehu v spotrebiteľskom balení. Zákon 52/2009 od 1. marca 2009 zrušil ohlasovaciu povinnosť aj splnomocnenie na vzor (§ 44 ods. 18 – 19 zákona 105/2004). Stále vedené ako platné: **osirelé**. |
| 487/2006 | `BASIS_ACT_REPEALED` | Vyhláška o sledovateľnosti krvi podľa 140/1998. § 143 ods. 7 zákona 362/2011 ponecháva predpisy podľa starého zákona *do účinnosti predpisov podľa nového* a opatrenie MZ z 2. januára 2016 (73/2016) ju nahradilo. Nástroj dnes takéto nepomenované prechodné ustanovenia v zrušujúcom zákone rozpozná a uvedie podmienku. **Osirelé** (zaniklo v roku 2016, stále vedené ako platné). |
| 450/2005 | `BASIS_ACT_REPEALED` | Ďalšie jednorazové odpustenie nedoplatkov sankcií na daniach podľa § 103 ods. 9 zákona 511/1992: **vyčerpané**. |
| 175/2005 | `BASIS_ACT_REPEALED` | Jediným obsahom je zrušenie vyhlášky 156/2004. Dnes `REPEALER_SPENT` (informácia), čo sa týka aj ďalších 13 čisto zrušujúcich predpisov. |
| 41, 47, 116, 505/2005 | `BASIS_GONE_WHILE_IN_FORCE` | Veterinárne vyhlášky „na vykonanie § 3“ veterinárneho zákona 488/2002, ktorého Čl. I zrušil § 56 zákona 39/2007. Ich hlavným základom je splnomocnenie na aproximačné predpisy § 2 ods. 1 písm. k) zákona 19/2002, stále platné, a zákon 39/2007 uvádza 41/2005 a 505/2005 ako uplatniteľné právo. Dnes nízka. Mnohé preberajú smernice, ktoré medzičasom nahradilo európske nariadenie o zdraví zvierat (2016/429); či majú ešte obsah, je otázka práva EÚ, nie domáceho základu. |
| 55 – 58, 144, 162, 239, 551, 553, 554/2005 | `BASIS_ACT_REPEALED` | Vyhlášky MZ o uznaní minerálnych prameňov a vyhlásení kúpeľných ochranných pásiem podľa 277/1994. § 50 ods. 1 a 12 kúpeľného zákona 538/2005 považuje pramene uznané a pásma určené podľa starých pravidiel za uznané a určené podľa nového zákona. **Zachované**; dnes sa rozpozná (párovanie podľa kľúčových slov názvu). Prvá verzia všeobecného detektora nesprávne chápala § 50 ods. 5, ktorý sa týka *povolení*, ako zachovanie vyhlášok do roku 2007. |
| 153/2004 | `BASIS_GONE_WHILE_IN_FORCE` | Ciele recyklácie starých vozidiel podľa zákona o odpadoch 223/2001, ktorého Čl. I zrušil zákon 79/2015. Nový zákon má tie isté ciele v prílohe. **Osirelé**. |
| 681/2004 | `BASIS_GONE_WHILE_IN_FORCE` | Kritériá MF pre „uznanú trhovú prax“ podľa § 132 ods. 6 zákona 566/2001. § 132 bol vypustený 1. júla 2016, keď nastúpilo európske nariadenie o zneužívaní trhu (čl. 13 MAR). **Osirelé**. |
| 59/2003 | `BASIS_ACT_REPEALED` | Zoznam typov škôl MŠ na zvýšenie platu podľa zákona o verejnej službe 313/2001, ktorý v roku 2004 nahradil zákon 553/2003 bez obdobného pravidla. **Osirelé**. |
| 268/2003 | `BASIS_GONE_WHILE_IN_FORCE` | Jedno z každoročných zvýšení náhrady za stratu na zárobku (§ 447 ods. 3 Občianskeho zákonníka); od augusta 2004 sa zvyšovanie riadi predpismi o sociálnom poistení. Dnes `AMOUNT_ADJUSTMENT_SUPERSEDED` (pravidlo dnes zahŕňa aj úpravy náhrad a dôchodkov, ktorých splnomocnenie zaniklo). |
| 138, 292, 431, 433, 530/2001 | `BASIS_ACT_REPEALED` | Chránené krajinné oblasti a národné prírodné pamiatky vyhlásené podľa 287/1994. § 104 ods. 18 zákona 543/2002: „Chránené územia vyhlásené do účinnosti tohto zákona sa považujú za chránené územia vyhlásené (ustanovené) podľa tohto zákona“. **Zachované**; detektor dnes túto formuláciu číta a „chránené územia“ priraďuje ku konkrétnym druhom. |
| 596/2001 | `BASIS_ACT_REPEALED` | Pamiatkové rezervácie (Bardejov, Bratislava, Levoča …) podľa 27/1987; zákon 49/2002 považuje rezervácie „chránené podľa predchádzajúcich právnych predpisov“ za rezervácie podľa nového zákona. **Zachované** (rozpoznané). |
| 456, 464, 465/2001 | `BASIS_GONE_WHILE_IN_FORCE` | Vyhlášky NBS o manipulácii s hotovosťou podľa § 17h zákona 566/1992, ktorý bol k 1. januáru 2008 prepísaný pre euro. NBS ich novelizovala predpisom 607/2008 vydaným podľa nových § 17b ods. 5, § 17e ods. 5 a § 17f ods. 10. Dnes `BASIS_REBASED` (informácia): neskoršia novela vydaná podľa platného splnomocnenia dáva predpisu nový základ. |
| 183/1997, 194/1996 | `BASIS_ACT_REPEALED` | Zvýšenie zárobkov „v období od 1. júla 1997 do 30. júna 1998“ / „v čase od 1. júla 1996 do 30. júna 1997“. Dnes `TIME_LIMITED_BY_TITLE`: minulé obdobie v úvodnom texte sa počíta ako minulý rok. |
| 13/1997 | `BASIS_ACT_REPEALED` | Rastlinolekárske kontroly dovozu podľa 285/1995 (ako 41/2002). **Osirelé**. |
| 224/1997, 257/1997 | `BASIS_GONE_WHILE_IN_FORCE` / `BASIS_ACT_REPEALED` | Obsah revitalizačného projektu podľa revitalizačného zákona z roku 1997 (systém ukončený v roku 2000); štátna záruka pre štátne peňažné ústavy, všetky transformované na akciové spoločnosti podľa § 121 zákona 483/2001, ktorý existujúce záruky zachoval. **Vyčerpané**. |
| 149, 223, 263, 281/1998 | `BASIS_ACT_REPEALED` | Záväzné časti štyroch územných plánov regiónov (ÚP VÚC Trenčín, Žilina, Banská Bystrica, Košice) podľa 50/1976. § 40 ods. 3 – 4 zákona 200/2022: územnoplánovacia dokumentácia schválená podľa starých pravidiel ostáva podkladom do nahradenia, ale 1. apríla 2032 zaniká, ak nebude nahradená do 31. marca 2032. **Zachované** (s termínom). |
| 366, 367, 368/1998 | `BASIS_ACT_REPEALED` | Ďalšie energetické vyhlášky podľa 70/1998 (kvalifikácia, žiadosti o licencie, údaje). **Osirelé**. |
| 4/1998, 53/1998 | `BASIS_ACT_REPEALED` | Oslobodenie nepeňažných vkladov od cla podľa colného zákona z roku 1996 (od roku 2004 je clo vecou práva EÚ); odborná príprava inšpektorov ochrany zvierat podľa 115/1995. **Osirelé**. |
| 192/1998 | `BASIS_ACT_REPEALED` | Daňové prázdniny pre výrobcov založených v roku 1998: **vyčerpané**. |
| 14/1999, 265/1999 | `BASIS_ACT_REPEALED` | Energetické vyhlášky podľa 70/1998 (sídla regionálnych inšpektorátov Štátnej energetickej inšpekcie; pripojenie a meranie plynu), zrušeného so zákonom v roku 2005 zákonom 656/2004 bez prechodného zachovania. **Osirelé**. |
| 74/2001, 197/2000 | `BASIS_GONE_WHILE_IN_FORCE` | Jednorazové premenovanie a rozdelenie obcí (§ 3 – 4 zákona 221/1996, prepísané v roku 2002): **vyčerpané**. Dnes automaticky `ONE_OFF_TERRITORIAL_CHANGE` (informácia). |
| 316/2001 | `BASIS_ACT_REPEALED` | Predvstupové (z obdobia SAPARD) programy rozvoja poľnohospodárstva: **vyčerpané**. |
| 528/2002 | `BASIS_ACT_REPEALED` | Záväzná časť KURS 2001; § 40b ods. 4 zákona 200/2022, ako pri 461/2011. **Zachované**. |
| 41/2002 | `BASIS_ACT_REPEALED` | Vyhláška o rastlinolekárskej kontrole podľa 285/1995 (zrušeného v roku 2005); vec dnes upravuje 405/2011 a nariadenie EÚ 2016/2031. **Osirelé**. |
| 93/2002 | `BASIS_GONE_WHILE_IN_FORCE` | Žiadosti o predchádzajúci súhlas pre centrálneho depozitára; § 102 zákona 566/2001 vypustený v decembri 2016 (nariadenie EÚ o centrálnych depozitároch). **Osirelé**. |
| 1995 | – | Žiadne stredné ani vysoké príznaky. |
| 62/1994 | `BASIS_ACT_REPEALED` | Zrušená § 4 nástupníckej vyhlášky 252/1997, čo Slov-Lex nezaznamenáva na žiadnej stránke. Index zrušení dnes číta aj „Zrušuje sa vyhláška … č. N/Y“ z vyhlásených textov (len celé predpisy, nie „§ …“ ani novely uvedené za „v znení“). Tým sa v korpuse 11 záznamov zmenilo na neplatné, napr. 19/2000 (35/2025), 417/2004 (77/2016), 239/2007 (160/2008), 366/2015 (89/2024). |
| 135/1994 | `NO_PROVISION_CITED` (vysoký) | Vyhláška o vyhostení podľa „§ 391a ods. 3 Trestného poriadku“ (citovaný len názvom; starý poriadok 141/1961). Nový poriadok 301/2005 upravuje výkon vyhostenia sám (§§ 441 – 444) a na vyhlášku nesplnomocňuje. **Osirelé**. |
| 2/1994, 266/1994 | `BASIS_ACT_REPEALED` | Limity kontaminantov v potravinách podľa zákona o zdravotníctve 20/1966 (dnes Potravinový kódex a právo EÚ); orgány potvrdzujúce doby zamestnania podľa zákona o sociálnom zabezpečení 100/1988 (nahradeného 461/2003). **Osirelé**. |
| 24, 32, 76, 119/1993 | `BASIS_ACT_REPEALED` / `BASIS_GONE_WHILE_IN_FORCE` | Prechodné opatrenia prvého roka Slovenskej republiky: odpočty zásob pri prechode na DPH, štátny vyrovnávací príspevok z roku 1990, zaniknutý fond pôdy podľa 307/1992, dobiehanie podpory bytovej výstavby spred roku 1990. **Vyčerpané** (stále vedené ako platné). |
| 261/1993 | `BASIS_ACT_REPEALED` | Oslobodenie nepeňažných vkladov od cla podľa colného zákona z roku 1992, ako 4/1998. **Osirelé**. |
| **164/2003** | `BASIS_ACT_REPEALED` | **Kandidát.** Pozri nižšie. |
| **542/2021 → 323/2008** | `BASIS_GONE_WHILE_IN_FORCE` | **Kandidát.** Pozri nižšie. |

**323/2008 (vyhláška o špeciálnych výchovných zariadeniach), v znení 542/2021.** Vydaná podľa § 129
školského zákona 245/2008: organizácia výchovno-vzdelávacieho procesu v špeciálnych výchovných
zariadeniach, individuálne reedukačné programy, formy a metódy. Reforma školského zákona 323/2025
§ 129 vypustila s účinnosťou od **1. januára 2026**.

* Nový § 128 splnomocňuje len na časť tohto základu: vnútornú štruktúru, prijímanie a prepúšťanie,
  úteky, personálne zabezpečenie, vreckové a záchytné miestnosti „výchovných zariadení“.
* Žiadne prechodné ustanovenie nezachováva vyhlášky vydané podľa § 129 a 323/2008 nebola zrušená.
* Medzi vykonávacími predpismi zákona sa nenachádza náhradná vyhláška (december 2026).
* § 161y ods. 9 ponecháva liečebno-výchovné sanatóriá v režime spred roku 2026 do 31. augusta 2027.

Otvorená otázka: aký základ majú dnes ustanovenia vyhlášky o výchovno-vzdelávacom procese,
reedukačných programoch a metódach?

**164/2003 (prednostné telekomunikačné spojenie v kríze).** Vyhláška vtedajšieho Ministerstva
dopravy, pôšt a telekomunikácií podľa § 31 ods. 4 zákona o hospodárskej mobilizácii 414/2002.
Vymedzuje systém „prednostného spojenia“: kto sú prednostní užívatelia (od prezidenta po obce,
ozbrojené sily a nemocnice) a čo musia zabezpečiť operátori.

* Zákon 179/2011 zrušil 414/2002 od 1. augusta 2011 bez prechodného zachovania. Organizáciu
  elektronických komunikácií uvádza ako mobilizačné opatrenie, ale na vyhlášku o nej
  nesplnomocňuje (splnomocňuje len ministerstvá hospodárstva a životného prostredia).
* § 94 ods. 1 zákona o elektronických komunikáciách 452/2021 dnes splnomocňuje na „podrobnosti o
  prioritnom spojení“ **Ministerstvo vnútra**. Medzi vykonávacími predpismi zákona takáto vyhláška
  nie je (december 2026).
* 164/2003 je stále vedená ako platná. Jej zoznam prednostných užívateľov stále uvádza Slovenskú
  televíziu a Slovenský rozhlas, zrušené v roku 2011.

Otvorená otázka: na akom základe operátori a orgány dnes uplatňujú zoznam z roku 2003 a upravilo
ministerstvo vnútra prioritné spojenie v inej forme?

## Dávky pre relácie A001 – A004 a V001 – V002 (13. 12. 2026)

101 platných predpisov označených kontrolou analyzovali štyri relácie Claude Code (po jednej na
dávku, bez API) a 35 z nich so zisteniami preverili ďalšie dve relácie v úlohe skeptických
overovateľov (`results/`). Spolu s 15 skoršími analýzami v relácii: 52 zistení, z toho
**10 CONFIRMED, 32 WEAKENED, 10 REBUTTED**.

Potvrdené zistenia:

| Predpis | Ustanovenie | Medzera | Škoda |
|---|---|---|---|
| **366/1998** (energetická kvalifikácia) | § 7 ods. 2 | CONTRA_LEGEM: dovoľuje uznať spôsobilosť bez skúšky, ktorú vyžaduje § 4 ods. 7 zákona 70/1998 | stredná |
| **691/2002** | § 4 ods. 7 | Povinnosť bez zákona: zamestnanec platí za opakovanú skúšku | nízka |
| 131/2023, 364/2023 | § 1 písm. b) | CONTRA_LEGEM (zákazy ukrajinských potravín, pozri vyššie) | stredná |
| 352/2025 | § 3ya ods. 6 | Prekračuje splnomocnenie (pozri vyššie) | nízka |
| 29/2023, 368/1998, 93/2002, 681/2004, 619/2006 | celý predpis | Základ neskôr zrušený; stále vedené ako platné | nízka |

Pozoruhodné zistenia WEAKENED, ponechané na posúdenie človekom: 237/2010 § 1 ods. 1 posledná veta
(domnelé odmietnutie náhradného pozemku, ktoré mení reštitučný nárok na peniaze), 278/2003 § 20
ods. 5 (zviera nariadené usmrtiť bez náhrady), 121/2002 § 12 ods. 2 (predchádzajúce posúdenie
hasičmi pri podujatiach, ktoré nepatrí medzi formy dozoru uvedené v zákone), 164/2003 a 323/2008
(dvaja kandidáti z kontroly). Overovatelia vyvrátili okrem iných 121/2002 § 10 (povinnosti
vlastníkov lesov).

Dve veci treba mať na pamäti: analýza v relácii je ten istý model, aký by použil postup cez API,
ale robí to ručne a oveľa rýchlejšie, než sa čakalo (minúty na dávku), takže jej hĺbka kolíše; a
analýzy 2023 – 2026 overila tá istá relácia, ktorá ich písala, kým dávkové overili samostatné
relácie.

## Ďalšie kroky

1. Spustiť kroky s modelom. Bez kľúča k API použiť dávky pre relácie (`batches/README.md`): 51
   analytických dávok, najprv A001 – A004 (predpisy označené kontrolou). S kľúčom: spustiť
   `analyze` → `verify` nad korpusom. 743 záznamov pilotu dalo ~6,3 milióna tokenov
   (`analyze --dry-run`); celý korpus je asi osemkrát väčší, preto začať s označenými alebo
   platnými záznamami. Polovičnú cenu dáva `--batch submit`, objem zníži `--area` alebo
   `--in-force-only`.
2. Hotovo (13. 12.): sťahovanie rozšírené na roky 1993 – 2022. Kategória „stratený základ“ je pri
   starších predpisoch bohatšia, ale väčšinou ide o osirelé a vyčerpané opatrenia; pribudol jeden
   kandidát (164/2003).
3. Hotovo (13. 12.): splnomocnenia, ktoré sa presunuli *aj* preformulovali, sa párujú podľa
   spoločných kľúčových slov (hrubé kmene) so splnomocňovacími ustanoveniami dnešného zákona
   (`current_delegation_match`, prah 75 %). Vyriešilo to 358/2023, 341/2023, 511/2022, 223/2022 a
   480/2022; 29/2023 zostáva označená (35 %).
4. Hotovo (13. 12.): vyčerpané novely, naplánované zrušenia, zrušené citované zákony, rozpoznanie
   prechodného zachovania v zrušujúcom zákone. Prechodné ustanovenia v príbuznom zákone (25/2025
   pre 453/2000) sa dnes hľadajú vo všetkých uložených zákonoch. Stále otvorené: pevné dátumy
   konca určené zákonom, ktoré chýbajú v histórii Slov-Lexu.
5. Nechať odborníka na slovenské verejné právo vyriešiť body **[overiť]** v
   `LEGAL_BACKGROUND.md`. Zadania z nich vychádzajú.
