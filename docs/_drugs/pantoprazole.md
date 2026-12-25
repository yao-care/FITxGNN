---
layout: default
title: Pantoprazole
parent: Pelkkä mallin ennuste (L5)
nav_order: 330
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "PANTOPRAZOLE"
predicted_indications: ["duodenal obstruction"]
description: "Pantoprazole: ennustettu uusi käyttöaihe Duodenal obstruction (näytön taso L5). Alkuperäinen käyttöaihe: Gastroesophageal Reflux"
---

# Pantoprazole
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **1** kpl
{: .fs-6 .fw-300 }

---

## Sisällysluettelo
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Farmaseutin arviointiraportti

</div>

## Pantoprazole: Duodenal obstruction
{: .text-alpha }

## Yhteenveto

Pantopratsoli on protonipumpun estäjä, jota on alun perin käytetty mahalaukun happamaan refluksitautiin (gastroesofageaalinen refluksi). TxGNN-malli ennustaa sen voivan tehota **aktiiviseen peptiseen haavatautiin**. Suunnan tukena on **1 kliininen tutkimus** (vaiheen 3, päättynyt) ja **20 julkaisua** ennustetulle ensisijaiselle käyttöaiheelle. Samalla ennustelistalla on viisi muuta käyttöaihetta, joista kaksi (pohjukaissuolihaava ja aktiivinen peptinen haavatauti) saavuttaa evidenssitason L1.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Gastroesophageal Reflux |
| Ennustettu uusi käyttöaihe | Duodenal obstruction |
| TxGNN-ennustepistemäärä | 0.9921 |
| Evidenssitaso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 3/3) |
| Myyntilupien määrä | 3 (voimassa: 3) |
| Suositeltu päätös | Etene suojatoimin (Proceed with Guardrails) |

## Miksi ennuste on perusteltu?

Pantopratsoli estää peruuttamattomasti mahalaukun parietaalisolujen H+/K+-ATPaasia eli protonipumppua. Tämä vähentää mahahapon eritystä. Kyseessä on kirjallisuuteen perustuva kuvaus (mm. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Pantoprazole (epävirallinen käännös): ”Pantopratsoli on PPI, joka estää mahahapon tuotannon viimeisen vaiheen sitoutumalla kovalenttisesti (H +, K + )-ATPaasientsyymijärjestelmään mahalaukun parietaalisolun eritys­pinnalla. Tämä vaikutus johtaa sekä basaalisen että stimuloidun mahahapon erityksen estymiseen ärsykkeestä riippumatta.” Englanninkielinen alkuteksti: "Pantoprazole is a PPI that suppresses the final step in gastric acid production by covalently binding to the (H +, K + )-ATPase enzyme system at the secretory surface of the gastric parietal cell. This effect leads to inhibition of both basal and stimulated gastric acid secretion irrespective of the stimulus." ([DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b), versio 2026-11-06; haettu 2026-11-20).

Refluksitauti ja peptinen haavatauti ovat molemmat happovälitteisiä sairauksia. Sama happoeston mekanismi, joka lievittää refluksia, edistää myös haavojen paranemista ja ehkäisee uusiutumista. Peptinen haavatauti on siksi mekanistisesti suora jatke alkuperäiselle käyttöaiheelle.

Muiden ennustettujen käyttöaiheiden mekanistinen yhteys vaihtelee. Gastrojejunaalihaava ja haavan puhkeaman jälkihoito ovat happovälitteisiä, mutta näyttö on epäsuoraa. Duodenogastrinen refluksi on pääosin sapen aiheuttamaa, joten happoesto ei ratkaise sen ydinsyytä. Pohjukaissuolen tukos on mekaaninen tila, eikä pantopratsolin tehosta siihen ole näyttöä.

## Kliininen tutkimusnäyttö

Ensisijaiselle ennustetulle käyttöaiheelle (aktiivinen peptinen haavatauti):

| Tutkimusnumero | Vaihe | Tila | Osallistujat | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT02084420](https://clinicaltrials.gov/study/NCT02084420) | Vaihe 3 | Päättynyt | 323 | Satunnaistettu, kaksoissokkoutettu, aktiivikontrolloitu monikeskustutkimus: Helicobacter pylori -eradikaatio ilapratsoli- ja pantopratsolipohjaisella kolmoishoidolla (7 vrk) mahan ja/tai pohjukaissuolen haavapotilailla. Tutkimuksen otsikko on aineistossa katkaistu, joten vertailuasetelma ja päätetapahtuma tulee tarkistaa. |

Lähin vahvempi näyttö on pohjukaissuolihaavan (duodenal ulcer) osalta, jossa on useita tutkimuksia:

| Tutkimusnumero | Vaihe | Tila | Osallistujat | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT02084420](https://clinicaltrials.gov/study/NCT02084420) | Vaihe 3 | Päättynyt | 323 | Ilapratsoli vs. pantopratsoli H. pylori -eradikaatiossa haavapotilailla |
| [NCT00374101](https://clinicaltrials.gov/study/NCT00374101) | Vaihe 3 | Päättynyt | 450 | Suuri vs. tavanomainen PPI-annos verenvuotavan peptisen haavan endoskooppisen hoidon yhteydessä |
| [NCT00843063](https://clinicaltrials.gov/study/NCT00843063) | Vaihe 4 | Päättynyt | 161 | Famotidiini vs. pantopratsoli aspiriinin aiheuttaman haavan uusiutumisen ehkäisyssä |
| [NCT02467621](https://clinicaltrials.gov/study/NCT02467621) | Vaihe 4 | Päättynyt | 3350 | SUP-ICU: stressihaavan ehkäisy tehohoitopotilailla PPI:llä |
| [NCT02551744](https://clinicaltrials.gov/study/NCT02551744) | Ei sovellu | Päättynyt | 101 | Pantopratsoli vs. famotidiini haavan uusiutumisen ehkäisyssä tienopyridiinien käyttäjillä |
| [NCT00261300](https://clinicaltrials.gov/study/NCT00261300) | Vaihe 3 | Päättynyt | 100 | Pitkäaikainen pantopratsolihoito kroonisissa happoperäisissä oireissa; pieni, ei spesifinen pohjukaissuolihaavalle |
| [NCT01182597](https://clinicaltrials.gov/study/NCT01182597) | Vaihe 3 | Tuntematon | 190 | Suun kautta vs. suonensisäinen PPI korkean riskin verenvuotohaavoissa |
| [NCT00161096](https://clinicaltrials.gov/study/NCT00161096) | Vaihe 3 | Tuntematon | 276 | Pantopratsoli 20 mg tarvittaessa vs. päivittäin kroonisessa happolääkityksessä |

Joukossa on myös peruttuja tai ennenaikaisesti päättyneitä tutkimuksia (NCT00881413, NCT00839488, NCT03038009), jotka eivät tuota käyttökelpoista näyttöä.

Muille ennustetuille käyttöaiheille (gastrojejunaalihaava, haavan puhkeama, duodenogastrinen refluksi, pohjukaissuolen tukos) ei ole rekisteröityjä kliinisiä tutkimuksia.

## Kirjallisuusnäyttö

Ensisijaiselle käyttöaiheelle löytyneestä kirjallisuudesta merkittävimmät kohteet:

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|---------|-----|------|------|---------|
| [38345252](https://pubmed.ncbi.nlm.nih.gov/38345252/) | 2024 | Systemaattinen katsaus ja meta-analyysi | Am J Gastroenterol | P-CAB-lääkkeet vs. PPI vaikean (C/D) ruokatorvitulehduksen paranemisessa |
| [38384180](https://pubmed.ncbi.nlm.nih.gov/38384180/) | 2024 | RCT | Gut Liver | Tegopratsoni endoskooppisen resektion aiheuttamien haavojen hoidossa |
| [10638560](https://pubmed.ncbi.nlm.nih.gov/10638560/) | 2000 | Kliininen tutkimus | Am J Gastroenterol | Pantopratsoli vs. ranitidiini pohjukaissuolihaavan hoidossa (Brasilia) |
| [15244210](https://pubmed.ncbi.nlm.nih.gov/15244210/) | 2003 | Kliininen tutkimus | Hepatogastroenterology | Lansopratsoli vs. pantopratsoli aktiivisessa pohjukaissuolihaavassa ja H. pylori -eradikaatiossa |
| [19938880](https://pubmed.ncbi.nlm.nih.gov/19938880/) | 2009 | Katsaus | Clin Drug Investig | Pantopratsolin farmakologia ja kliininen käyttö |
| [21534455](https://pubmed.ncbi.nlm.nih.gov/21534455/) | 2011 | Katsaus | Med Arh | PPI-lääkkeet refluksitaudin hoidossa |
| [11060758](https://pubmed.ncbi.nlm.nih.gov/11060758/) | 2000 | Katsaus | Expert Opin Investig Drugs | Uudet hoitomenetelmät mahalaukun ja pohjukaissuolen haavoihin |
| [38652367](https://pubmed.ncbi.nlm.nih.gov/38652367/) | 2024 | Eläinkoe | Inflammopharmacology | Pantopratsolin ja mesenkymaalisten kantasolujen yhdistelmä rotan mahahaavassa |

Pohjukaissuolihaavan osalta vahvimmat suorat tutkimukset ovat satunnaistetut vertailut:

<!-- review:begin fi-lic-20261106-pantoprazole-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kaikki kolme myyntilupaa (valmistaja Takeda GmbH) on peruutettu, eikä voimassa olevia lupia ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-pantoprazole-1 -->

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|---------|-----|------|------|---------|
| [7569755](https://pubmed.ncbi.nlm.nih.gov/7569755/) | 1995 | RCT | Scand J Gastroenterol | Pantopratsoli vs. ranitidiini akuutissa pohjukaissuolihaavassa |
| [7614102](https://pubmed.ncbi.nlm.nih.gov/7614102/) | 1995 | RCT | Eur J Gastroenterol Hepatol | Pantopratsoli 40 mg vs. omepratsoli 20 mg akuutissa pohjukaissuolihaavassa |
| [7781461](https://pubmed.ncbi.nlm.nih.gov/7781461/) | 1995 | RCT | Dig Dis Sci | Pantopratsoli vs. ranitidiini 276 potilaalla |
| [8882382](https://pubmed.ncbi.nlm.nih.gov/8882382/) | 1996 | Katsaus | Drugs | Pantopratsoli oli ranitidiinia parempi ja omepratsolin veroinen lyhytaikaishoidossa |

## Markkinatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/001013 | Pantozol Control | pantoprazole | Gastroesophageal Reflux | Voimassa |
| EMEA/H/C/001097 | Controloc Control | pantoprazole | Gastroesophageal Reflux | Voimassa |
| EMEA/H/C/001098 | Somac Control | pantoprazole | Gastroesophageal Reflux | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-pantoprazole-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Controloc Control-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/001097), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> CONTROLOC Control on tarkoitettu refluksioireiden (esim. närästys, happaman mahansisällön nousu takaisin ruokatorveen) lyhytaikaiseen hoitoon aikuisille.

Lähde: [Controloc Control — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/controloc-control-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/001097; valmistetiedot päivitetty 25/05/2023; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-pantoprazole-1 -->

## Turvallisuushuomiot

- **Tietokannan vasta-aiheet (tietämysgraafiin perustuvat, eivät valmisteyhteenvedosta):** osteoporoosi, postmenopausaalinen osteoporoosi, luunmurtuma ja pernisiöösi anemia.
- **Lääkeyhteisvaikutukset:** yhteisvaikutuksia on kirjattu yhteensä 100. Näytteessä merkittäviä (Major) ovat:
  - asalabrutinibi
  - atsanaviiri

  Keskivaikeita (Moderate) ovat mm. hydroklooritiatsidi, alpelisibi, amfoterisiini B, amikasiini, amfetamiini, fenofibraatti, apalutamidi, armodafiniili, atorvastatiini, bosutinibi ja bumetanidi. Vähäisiä (Minor) ovat mm. asetyylisalisyylihappo, aksitinibi, bortetsomibi, brivarasetaami ja syanokobalamiini.

Valmisteyhteenvedon varoitukset ja vasta-aiheet puuttuvat, joten ne tulee tarkistaa valmisteyhteenvedosta.

## Johtopäätös ja jatkotoimet

**Päätös: Etene suojatoimin (Proceed with Guardrails)**

**Perustelut:**
- Pantopratsolin happoestomekanismi sopii suoraan peptisen haavataudin ja pohjukaissuolihaavan hoitoon, ja näille on useita vaiheen 3 tutkimuksia sekä satunnaistettuja vertailuja ranitidiiniin ja omepratsoliin. Peptisen haavataudin ensisijaisessa ennusteessa suoraa tukea antaa kuitenkin vain yksi päättynyt vaiheen 3 tutkimus, jonka otsikko on katkaistu.
- Muiden ennustettujen käyttöaiheiden päätökset: gastrojejunaalihaava, haavan puhkeama ja duodenogastrinen refluksi ovat tutkimuskysymystasolla (L3), ja pohjukaissuolen tukos on pidossa (Hold; L5), koska tila on mekaaninen eikä happoesto ratkaise sitä.

<!-- review:begin fi-lic-20261106-pantoprazole-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Muiden ennustettujen käyttöaiheiden päätökset: gastrojejunaalihaava, haavan puhkeama ja duodenogastrinen refluksi ovat tutkimuskysymystasolla (L3), ja pohjukaissuolen tukos on pidossa (Hold; L5), koska tila on mekaaninen eikä happoesto ratkaise sitä. / Suomessa kaikki myyntiluvat on peruutettu, mikä rajoittaa suoraa käyttöönottoa.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-pantoprazole-2 -->

**Etenemiseksi tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (turvallisuusseulonnan estävä aineistopuute)
- Tutkimuksen NCT02084420 vertailuasetelman ja päätetapahtuman varmistus
- Virallinen mekanismitieto (DrugBank)
- Myyntilupatilanteen selvitys Suomessa
- Luustoon liittyvien vasta-aiheiden (osteoporoosi, murtumat) ja B12-puutteen arviointi pitkäaikaiskäytössä

<!-- review:begin fi-lic-20261106-pantoprazole-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Myyntilupatilanteen selvitys Suomessa, koska voimassa olevia lupia ei ole” Poistettu: ilmoitettu myyntilupien määrä tai tila ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-pantoprazole-3 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Kaikki kolme myyntilupaa (valmistaja Takeda GmbH) on peruutettu, eikä voimassa olevia lupia ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Suomessa kaikki myyntiluvat on peruutettu, mikä rajoittaa suoraa käyttöönottoa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”koska voimassa olevia lupia ei ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-20 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b) |
| 2026-12-25 | Controloc Control-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Controloc Control — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/controloc-control-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

