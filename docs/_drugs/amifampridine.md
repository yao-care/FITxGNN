---
layout: default
title: Amifampridine
parent: Pelkkä mallin ennuste (L5)
nav_order: 29
drugbank_id: DB11640
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Amifampridine: ennustettu uusi käyttöaihe Glaukooma (näytön taso L5). Alkuperäinen käyttöaihe: Lambert-Eatonin myasteeninen oireyhtymä"
monitor_inn: "AMIFAMPRIDINE"
predicted_indications: ["glaucoma", "acute intermittent porphyria"]
---

# Amifampridine
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **2** kpl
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

## Amifampridiini: glaukooma
{: .text-alpha }

## Yhteenveto

Amifampridiini on lääke, jota on alun perin käytetty Lambert-Eatonin myasteenisen oireyhtymän (LEMS) hoitoon. TxGNN-malli ennustaa sen voivan tehota **glaukoomaan**, mutta ennustetta tukevat vain mallilaskelmat: tähän mennessä kerätyissä tiedoissa ei ole **yhtään kliinistä tutkimusta eikä julkaisua**.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Lambert-Eatonin myasteeninen oireyhtymä |
| Ennustettu uusi käyttöaihe | Glaukooma |
| TxGNN-ennustepisteet | 0,9971 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 2/2) |
| Myyntilupien määrä | 2 (voimassa: 2) |
| Suositeltu päätös | Hold (odota) |

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Amifampridine (epävirallinen käännös): ”Mekanismia, jolla amifampridiini saa aikaan terapeuttisen vaikutuksensa LEMS-potilailla, ei ole täysin selvitetty. Amifampridiini on laajakirjoinen kaliumkanavan salpaaja.” Englanninkielinen alkuteksti: "The mechanism by which amifampridine exerts its therapeutic effect in LEMS patients has not been fully elucidated. Amifampridine is a broad-spectrum potassium channel blocker." ([DailyMed: Firdapse (amifampridine phosphate) prescribing information, Catalyst Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f015fe60-3128-4a43-8c31-19fc6b5def3f), versio 2026-04-16; haettu 2026-11-20). Yleisen farmakologisen tiedon mukaan amifampridiini (3,4-diaminopyridiini) salpaa jänniteherkkiä kaliumkanavia, pidentää presynaptista depolarisaatiota ja lisää asetyylikoliinin vapautumista hermo-lihasliitoksessa. Tämä selittää sen tehon LEMS-taudissa.

Yhteys glaukoomaan on toistaiseksi vain teoreettinen. Se voisi liittyä hermosolujen ärtyvyyden tai verkkokalvon gangliosolujen toiminnan muokkaamiseen, mutta tätä tukevaa mekanistista tietoa ei ole. Alkuperäisen ja uuden käyttöaiheen samankaltaisuutta ei ole arvioitu. Silmään annosteluun ei myöskään ole perustetta, ja reittien yhteensopivuus on arvioimatta.

Toinen mallin ennustama käyttöaihe on akuutti ajoittainen porfyria (pistemäärä 0,9932). Sekin on pelkkä mallin ennuste ilman kliinistä tai kirjallisuusnäyttöä. Amifampridiinin kouristuskynnystä laskeva vaikutus on huolenaihe tässä taudissa, koska akuuteissa kohtauksissa voi esiintyä kouristuksia.

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

## Kirjallisuusnäyttö

Tällä hetkellä ei ole saatavilla aiheeseen liittyvää kirjallisuutta.

<!-- review:begin fi-lic-20261106-amifampridine-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Molemmat myyntiluvat on peruutettu, joten valmistetta ei tällä hetkellä ole voimassa olevalla myyntiluvalla.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-amifampridine-1 -->

## Tiedot Suomen markkinoilta

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/001032 | Firdapse (previously Zenas) | amifampridine | Lambert-Eaton Myasthenic Syndrome | Voimassa |
| EMEA/H/C/005839 | Amifampridine SERB | amifampridine phosphate | Lambert-Eaton Myasthenic Syndrome; Paraneoplastic Syndromes, Nervous System; Nervous System Neoplasms; Parane… | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-amifampridine-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Amifampridine SERB-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/005839), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Aikuisten Lambert-Eatonin myasteenisen oireyhtymän (LEMS) oireiden hoitoon.

Lähde: [Amifampridine SERB — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/amifampridine-serb-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/005839; valmistetiedot päivitetty 24/05/2022; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-amifampridine-1 -->

## Turvallisuusnäkökohdat

- **Lääkeaineyhteisvaikutukset:** Tietokannasta löytyi yhteensä 68 yhteisvaikutusta. Vakavuudeltaan **merkittäväksi (Major)** luokiteltu on bupropioni. Muut esimerkit ovat **kohtalaisia (Moderate)**:
  - kortikosteroidit: hydrokortisoni, betametasoni, deksametasoni, prednisoloni, prednisoni
  - ruokahalua hillitsevät ja stimuloivat lääkkeet: fentermiini, fenfluramiini, deksfenfluramiini, dietyylipropioni, matsindoli, sibutramiini, efedriini
  - opioidit: morfiini, oopiumi
  - muut: levofloksasiini, metoklopramidi, dronabinoli, polyetyleeniglykoli (elektrolyyteillä)
- **Yleinen huomio:** Systeeminen kaliumkanavan salpaus voi lisätä kouristus- ja sydänriskejä. Tämä perustuu farmakologiseen arvioon, ei pakkausselosteen tietoon.

Muista varoituksista ja vasta-aiheista tietoja ei ole saatavilla. Tarkista ne valmisteyhteenvedosta.

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu pelkästään TxGNN-mallin pisteisiin (näytön taso L5). Kliinisiä tutkimuksia, kirjallisuutta tai mekanistista tukea ei ole.
- Kouristusriski, 68 yhteisvaikutusta lisäävät kehitystyön epävarmuutta.

<!-- review:begin fi-lic-20261106-amifampridine-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kouristusriski, 68 yhteisvaikutusta ja peruutetut myyntiluvat lisäävät kehitystyön epävarmuutta.” Poistettu: väite oli ristiriidassa myyntilupatietojen kanssa (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-amifampridine-2 -->

**Eteenpäin siirtyminen edellyttää:**
- Vaikutusmekanismin tietojen täydentämistä (esim. DrugBankista).
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkimista Fimeasta ja turvallisuusarviota ennen jatkoa.
- Prekliinisiä tai mekanistisia tutkimuksia amifampridiinin ja glaukooman yhteydestä.
- Antoreitin ja silmään kohdistuvan annostelun arviointia.

<!-- review:begin fi-lic-20261106-amifampridine-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Antoreitin ja silmään kohdistuvan annostelun arviointia. / Markkinatilanteen selvittämistä, koska voimassa olevia myyntilupia ei ole.” Poistettu: ilmoitettu myyntilupien määrä tai tila ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-amifampridine-3 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Molemmat myyntiluvat on peruutettu, joten valmistetta ei tällä hetkellä ole voimassa olevalla myyntiluvalla” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”ja peruutetut myyntiluvat” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Markkinatilanteen selvittämistä, koska voimassa olevia myyntilupia ei ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-20 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Firdapse (amifampridine phosphate) prescribing information, Catalyst Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f015fe60-3128-4a43-8c31-19fc6b5def3f) |
| 2026-12-25 | Amifampridine SERB-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Amifampridine SERB — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/amifampridine-serb-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

