---
layout: default
title: Asfotase Alfa
parent: Pelkkä mallin ennuste (L5)
nav_order: 48
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Asfotase Alfa: ennustettu uusi käyttöaihe Mitokondrion oksidatiivisen fosforylaation häiriö (ydin-DNA:n poikkea… (näytön taso L5). Alkuperäinen käyttöaihe: Hypofosfatasia"
monitor_inn: "ASFOTASE ALFA"
predicted_indications: ["mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "Steel syndrome", "exocrine pancreatic insufficiency", "Scheie syndrome", "Hurler syndrome", "lysosomal storage disease with skeletal involvement", "familial apolipoprotein C-II deficiency", "esophageal varices with bleeding", "esophageal varices without bleeding", "cystinosis"]
---

# Asfotase Alfa
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **10** kpl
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

## Asfotaasi alfa: Hypofosfatasiasta mitokondrion oksidatiivisen fosforylaation häiriöön (ydin-DNA:n poikkeavuudet)
{: .text-alpha }

## Yhden lauseen yhteenveto

Asfotaasi alfa on rekombinantti entsyymivalmiste, jota on alun perin käytetty **hypofosfatasian** hoitoon.
TxGNN-malli ennustaa sen voivan tehota **ydin-DNA:n poikkeavuuksista johtuvaan mitokondrion oksidatiivisen fosforylaation häiriöön**,
mutta ennusteen tueksi ei ole **yhtään kliinistä tutkimusta eikä julkaisua**, joten näyttö perustuu pelkkään mallin ennusteeseen.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Hypofosfatasia |
| Ennustettu uusi käyttöaihe | Mitokondrion oksidatiivisen fosforylaation häiriö (ydin-DNA:n poikkeavuudet) |
| TxGNN-ennusteen pistemäärä | 0,9995 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on (tai ei ole) perusteltu?

Asfotaasi alfa on rekombinantti kudosepäspesifinen alkalisen fosfataasin (TNSALP) fuusioproteiini. Se hydrolysoi epäorgaanista pyrofosfaattia ja muita fosfaattisubstraatteja ja tukee siten luun mineralisaatiota. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Asfotase Alfa (epävirallinen käännös): ”HPP:n aiheuttaa TNSALP-entsyymiaktiivisuuden puutos, joka johtaa useiden TNSALP:n substraattien, kuten epäorgaanisen pyrofosfaatin (PPi), pitoisuuksien suurenemiseen. TNSALP on metalloentsyymi, joka katalysoi fosfomonoesterien hydrolyysiä, jolloin vapautuu epäorgaanista fosfaattia ja alkoholia.” Englanninkielinen alkuteksti: "HPP is caused by a deficiency in TNSALP enzyme activity, which leads to elevations in several TNSALP substrates, including inorganic pyrophosphate (PPi). TNSALP is a metallo-enzyme that catalyzes the hydrolysis of phosphomonoesters with release of inorganic phosphate and alcohol." ([DailyMed: Strensiq (asfotase alfa) prescribing information, Alexion Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3387574f-5eaa-4501-a71d-4cbfbd563031), versio 2025-12-12; haettu 2026-11-19).

Mitokondrion oksidatiivisen fosforylaation häiriöt johtuvat ydin-DNA:n koodaamien hengitysketjun komponenttien viasta. Solunulkoinen alkalisen fosfataasin korvaushoito ei ilmeisesti vaikuta tähän reittiin. Selkeää mekanistista yhteyttä alkuperäisen ja uuden käyttöaiheen välillä ei siis ole tunnistettu.

Korkea TxGNN-pistemäärä on pelkästään graafipohjainen ennuste, jota eivät tue kliiniset tutkimukset tai kirjallisuus. Sitä tulee pitää hypoteesina, ei näyttönä.

### Muut ennustetut käyttöaiheet

Aineistossa oli yhteensä kymmenen ennustetta, joilla kaikilla näytön taso on L5 ja suositus Hold. Mekanistista perustetta ei löytynyt yhdellekään:

| Sija | Ennustettu käyttöaihe | Pistemäärä | Huomio |
|------|------|------|------|
| 2 | Steelin oireyhtymä | 0,9991 | Luustofenotyypin päällekkäisyys; patogeneesi liittyy kollageeni XXVII:ään |
| 3 | Haiman ulkoerityksen vajaatoiminta | 0,9989 | Hoidetaan suun kautta otettavilla haimaentsyymeillä; ei korvaa haiman entsyymejä |
| 4 | Scheien oireyhtymä | 0,9985 | Lysosomaalinen varastosairaus, hoitona laronidaasi |
| 5 | Hurlerin oireyhtymä | 0,9975 | Ei vaikutusta glykosaminoglykaanien hajotukseen |
| 6 | Lysosomaalinen varastosairaus, johon liittyy luustomuutoksia | 0,9973 | Ei korjaa lysosomaalista perussyytä |
| 7 | Perheellinen apolipoproteiini C-II:n puutos | 0,9971 | Ei biologista perustetta; todennäköisesti graafiartefakti |
| 8 | Ruokatorven suonikohjut, vuotavat | 0,9968 | Portaalihypertensio; ei yhteyttä |
| 9 | Ruokatorven suonikohjut, ei vuotoa | 0,9968 | Sama pistemäärä kuin edellisellä, jaettu graafiesitys |
| 10 | Kystinoosi | 0,9965 | Systiinin kuljetushäiriö; hoitona kysteamiini |

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/003794 | Strensiq | asfotase alfa | Hypophosphatasia | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-asfotase_alfa-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Strensiq-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/003794), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Strensiq on tarkoitettu pitkäkestoiseksi entsyymikorvaushoidoksi lapsuusiässä ilmennyttä hypofosfatasiaa sairastaville kaikenikäisille potilaille sairauden luusto-oireiden hoitoon (ks. kohta 5.1).

Lähde: [Strensiq — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/strensiq-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/003794; valmistetiedot päivitetty 18/03/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-asfotase_alfa-1 -->

## Turvallisuusnäkökohdat

Turvallisuustietoja ei ole tämän raportin aineistossa saatavilla. Lääkeyhteisvaikutuksia ei löytynyt. Tarkista turvallisuustiedot valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu vain graafipohjaiseen malliin: kliinisiä tutkimuksia ja julkaisuja ei ole, mekanistista yhteyttä ei ole tunnistettu.

<!-- review:begin fi-lic-20261106-asfotase_alfa-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ennuste perustuu vain graafipohjaiseen malliin: kliinisiä tutkimuksia ja julkaisuja ei ole, mekanistista yhteyttä ei ole tunnistettu, ja ainoa Suomen myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-asfotase_alfa-1 -->

**Jatkoon tarvitaan:**
- Valmisteyhteenvedon varoitus- ja vasta-aihetietojen hankinta Fimean sivuilta (nykyinen estävä tietoaukko turvallisuusseulonnassa)
- Yksityiskohtaiset vaikutusmekanismitiedot (esim. DrugBankista)
- Prekliininen tai mekanistinen näyttö TNSALP-korvaushoidon vaikutuksesta mitokondrion hengitysketjun häiriöihin

<!-- review:begin fi-lic-20261106-asfotase_alfa-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Prekliininen tai mekanistinen näyttö TNSALP-korvaushoidon vaikutuksesta mitokondrion hengitysketjun häiriöihin / Myyntiluvan peruutuksen syyn ja valmisteen saatavuuden selvitys Suomessa” Poistettu: väite oli ristiriidassa myyntilupatietojen kanssa (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-asfotase_alfa-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”ja ainoa Suomen myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Myyntiluvan peruutuksen syyn ja valmisteen saatavuuden selvitys Suomessa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Strensiq (EMEA/H/C/003794) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Strensiq (asfotase alfa) prescribing information, Alexion Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3387574f-5eaa-4501-a71d-4cbfbd563031) |
| 2026-12-25 | Strensiq-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Strensiq — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/strensiq-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

