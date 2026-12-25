---
layout: default
title: Crizotinib
parent: Pelkkä mallin ennuste (L5)
nav_order: 120
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "CRIZOTINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "pulmonary sulcus neoplasm", "lung germ cell tumor", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
description: "Crizotinib: ennustettu uusi käyttöaihe Ientten fibromatoosi (fibromatosis, gingival) (näytön taso L5). Alkuperäinen käyttöaihe: Carcinoma, Non-Small-Cell Lung"
---

# Crizotinib
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **9** kpl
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

## Crizotinib: Ientten fibromatoosi (fibromatosis, gingival)
{: .text-alpha }

## Yhden lauseen yhteenveto

Crizotinibi on ALK-, ROS1- ja MET-kinaasien estäjä, jota on alun perin käytetty ei-pienisoluisen keuhkosyövän hoitoon.
TxGNN-malli ennustaa sen sopivan parhaiten sijoittuneeseen käyttöaiheeseen **ientten fibromatoosi** (hereditary gingival fibromatosis) erittäin korkealla pistemäärällä, mutta ennusteelle ei löydy **yhtään kliinistä tutkimusta eikä julkaisua**.
Tämän raportin tiedoissa vahvimmat ennusteet liittyvät muihin kohteisiin (esim. keuhkon sukusolukasvain), joissa näyttö on kuitenkin vain epäsuoraa.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Carcinoma, Non-Small-Cell Lung |
| Ennustettu uusi käyttöaihe | Ientten fibromatoosi (fibromatosis, gingival) |
| TxGNN-ennustepistemäärä | 0.9981 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Crizotinib (epävirallinen käännös): ”Kritsotinibi on reseptorityrosiinikinaasien estäjä; näihin kuuluvat ALK, hepatosyyttien kasvutekijän reseptori (HGFR, c-Met), ROS1 (c-ros) ja Recepteur d'Origine Nantais (RON). Translokaatiot voivat vaikuttaa ALK-geeniin, mikä johtaa onkogeenisten fuusioproteiinien ilmentymiseen.” Englanninkielinen alkuteksti: "Crizotinib is an inhibitor of receptor tyrosine kinases including ALK, Hepatocyte Growth Factor Receptor (HGFR, c-Met), ROS1 (c-ros), and Recepteur d'Origine Nantais (RON). Translocations can affect the ALK gene resulting in the expression of oncogenic fusion proteins." ([DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7), versio 2026-10-29; haettu 2026-11-20). Tunnetun tiedon mukaan crizotinibi on ATP-kilpaileva pienmolekyylinen tyrosiinikinaasin estäjä, joka kohdistuu ALK-, ROS1- ja MET-reseptoreihin. Sen teho on osoitettu ALK- tai ROS1-uudelleenjärjestäytyneessä ei-pienisoluisessa keuhkosyövässä.

Ientten perinnöllisen fibromatoosin ja ALK/ROS1/MET-signaloinnin välillä ei ole aineiston perusteella nähtävissä uskottavaa yhteyttä. Ennuste perustuu pelkästään mallin laskemaan pistemäärään (sijoitus 2504), eikä sille ole kliinistä eikä kirjallisuuteen perustuvaa tukea. Korkea pistemäärä ei siis yksinään riitä perusteeksi.

Muiden ennustettujen kohteiden osalta tilanne vaihtelee:
- **Keuhkon hilussyöpä** ja **hyvänlaatuinen keuhkokasvain**: näyttö koskee pääosin jo hyväksyttyä ALK/ROS1-positiivista keuhkosyöpää, joten kyse ei ole varsinaisesta uudelleenkäytöstä.
- **Keuhkon sukusolukasvain**: mukana on tuumorista riippumattomia tutkimuksia (faasi 1b ja NCI-MATCH), joiden hyöty edellyttäisi ALK/ROS1/MET-muutosta.
- **Keuhkon hamartooma**: ainoa julkaisu on ALK-negatiivisen tulehduksellisen myofibroblastikasvaimen tapausselostus, joka tukee ennustetta vain heikosti.

---

## Kliinisen tutkimuksen näyttö

Ensisijaiselle ennusteelle (ientten fibromatoosi) ei ole rekisteröityjä kliinisiä tutkimuksia. Seuraavassa on tiedot niistä tutkimuksista, jotka liittyvät aineiston toiseksi lähimpään tuumorista riippumattomaan ennusteeseen (keuhkon sukusolukasvain):

| Tutkimusnumero | Vaihe | Tila | Osallistujia | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT01121588](https://clinicaltrials.gov/study/NCT01121588) | Vaihe 1 | Päätetty ennenaikaisesti | 44 | Crizotinibin turvallisuus ja teho ALK-geenimuutoksia sisältävissä kasvaimissa (ei keuhkosyöpä); ei erityinen sukusolukasvaimille |
| [NCT02465060](https://clinicaltrials.gov/study/NCT02465060) | Vaihe 2 | Aktiivinen, ei rekrytoi | 6452 | NCI-MATCH-korituutkimus: geenitestiin perustuva hoito edenneissä kasvaimissa; crizotinibi yksi monista haaroista |

---

## Kirjallisuusnäyttö

Ensisijaiselle ennusteelle ei ole saatavilla aiheeseen liittyvää kirjallisuutta. Seuraavassa on esimerkkejä muiden ennustettujen kohteiden kirjallisuudesta, jotka kuvaavat näytön luonnetta:

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|---------|-----|------|------|---------|
| [25470694](https://pubmed.ncbi.nlm.nih.gov/25470694/) | 2014 | RCT | N Engl J Med | Crizotinibi vs. solunsalpaaja ALK-positiivisessa keuhkosyövässä ensilinjassa (jo hyväksytty käyttöaihe) |
| [28586279](https://pubmed.ncbi.nlm.nih.gov/28586279/) | 2017 | RCT | N Engl J Med | Alektinibi vs. crizotinibi hoitamattomassa ALK-positiivisessa keuhkosyövässä |
| [30280657](https://pubmed.ncbi.nlm.nih.gov/30280657/) | 2018 | RCT | N Engl J Med | Brigatinibi vs. crizotinibi ALK-positiivisessa keuhkosyövässä |
| [33568345](https://pubmed.ncbi.nlm.nih.gov/33568345/) | 2021 | Kliininen tutkimus | Clin Cancer Res | Crizotinibin teho ALK-poikkeavassa uusiutuneessa/hoitoresistentissä neuroblastoomassa |
| [39716454](https://pubmed.ncbi.nlm.nih.gov/39716454/) | 2024 | Tapausselostus | Am J Case Rep | Crizotinibi ja solunsalpaajat ROS1-positiivisessa paikallisesti levinneessä keuhkoadenokarsinoomassa: patologinen täysi vaste |
| [34011083](https://pubmed.ncbi.nlm.nih.gov/34011083/) | 2021 | Tapausselostus | Medicine | ALK-negatiivinen keuhkon tulehduksellinen myofibroblastikasvain |

Huomio: RCT-tutkimukset koskevat pahanlaatuista ALK-positiivista keuhkosyöpää eli jo hyväksyttyä käyttöaihetta, eivät ennustettuja uusia kohteita.

---

## Tiedot Suomen markkinoilta

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/002489 | Xalkori | crizotinib | Carcinoma, Non-Small-Cell Lung | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-crizotinib-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Xalkori-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/002489), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> XALKORI on tarkoitettu monoterapiana
> - ensilinjan hoidoksi aikuisille, joilla on edennyt anaplastinen lymfoomakinaasi (ALK) -positiivinen ei-pienisoluinen keuhkosyöpä (non-small cell lung cancer, NSCLC)

Lähde: [Xalkori — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/xalkori-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/002489; valmistetiedot päivitetty 26/11/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-crizotinib-1 -->

## Sytotoksisuus

Crizotinibi on kohdennettu syöpälääke (tyrosiinikinaasin estäjä), eikä perinteinen sytotoksinen solunsalpaaja.

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Kohdennettu hoito (ALK/ROS1/MET-kinaasin estäjä) |
| Luuydinsuppression riski | Tarkempia tietoja ei ole saatavilla; katso valmisteyhteenvedon varoitukset ja varotoimet |
| Pahoinvointia aiheuttavuus | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Seurattavat parametrit | Maksa-arvot, EKG (QT-aika, sydämen syke) ja verenkuva; perustuu aineiston tapausselostuksiin |
| Käsittelysuojaus | Katso valmisteyhteenvedon varoitukset ja varotoimet |

---

## Turvallisuushuomiot

**Lääkkeiden yhteisvaikutukset:** Yhteisvaikutushaussa löytyi yhteensä 100 yhteisvaikutusta. Tärkeimpiä **merkittäviksi (Major)** luokiteltuja:
- Klaritromysiini
- Sisapridi
- Dolasetroni
- Eliglustaatti
- Granisetroni

**Kohtalaisia (Moderate)** yhteisvaikutuksia on mm. famotidiinin, metformiinin, loperamidin, bupropionin, aprepitantin, deksametasonin, bisakodyylin ja budesonidin kanssa.

**Kirjallisuudessa raportoidut haittavaikutukset (tapausselostukset):** kuolemaan johtanut maksan vajaatoiminta, sydäntoksisuus (bradykardia, QT-ajan pidentyminen, sick sinus -oireyhtymä), monimuotoinen punavihoittuma sekä ruokatorven eroosio lapsipotilaalla.

Varoituksista ja vasta-aiheista katso valmisteyhteenveto.

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odota)**

**Perustelut:**
- Ensisijaiselle ennusteelle (ientten fibromatoosi) on vain mallin pistemäärä (L5) eikä yhtään tutkimusta tai julkaisua, eikä biologista yhteyttä ALK/ROS1/MET-estoon ole nähtävissä. Lisäksi valmisteyhteenvedon turvallisuustiedot puuttuvat.

<!-- review:begin fi-lic-20261112-crizotinib-2 -->

> **Tarkistuskorjaus (2026-11-12)**: Alun perin tässä luki: ”Lisäksi Suomen myyntilupa on mitätöity ja valmisteyhteenvedon turvallisuustiedot puuttuvat.” Poistettu: EMA:n keskitetysti myönnettyjen myyntilupien tietojen (2026-11-09) mukaan Xalkorin (EMEA/H/C/002489) myyntilupa on voimassa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261112-crizotinib-2 -->

**Jatkoon tarvitaan:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankinta Fimeasta (estää turvallisuusseulonnan etenemisen)
- Vaikutusmekanismin (MOA) tiedot DrugBankista
- Ennustetun käyttöaiheen biologisen perustelun selvitys (esim. kinaasireitit fibroblastien lisääntymisessä)
- Jos selvitystä jatketaan, kohdennettava mieluummin keuhkoalueen kohteisiin (esim. keuhkon sukusolukasvain, ALK/ROS1-positiiviset kasvaimet), joissa on tuumorista riippumattomia tutkimuksia
- Tarkistettava crizotinibin markkinatilanne Suomessa ja mahdolliset korvaavat valmisteet

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-12 | Taulukko: Xalkori (EMEA/H/C/002489) on voimassa, ei mitätöity | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Poistettu: ”Suomen myyntilupa on mitätöity” | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-20 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7) |
| 2026-12-25 | Xalkori-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Xalkori — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/xalkori-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

