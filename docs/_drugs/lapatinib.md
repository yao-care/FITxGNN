---
layout: default
title: Lapatinib
parent: Pelkkä mallin ennuste (L5)
nav_order: 246
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "LAPATINIB"
predicted_indications: ["dermatofibrosarcoma protuberans"]
description: "Lapatinib: ennustettu uusi käyttöaihe Dermatofibrosarcoma protuberans (näytön taso L5). Alkuperäinen käyttöaihe: Breast Neoplasms"
---

# Lapatinib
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

## Lapatinib: Dermatofibrosarcoma protuberans
{: .text-alpha }

## Yhden lauseen yhteenveto

Lapatinibi on kaksoisvaikutteinen EGFR/HER2-tyrosiinikinaasin estäjä, jota on alun perin käytetty rintasyövän hoitoon. TxGNN-malli ennustaa sen voivan tehota **dermatofibrosarkooma protuberansiin (DFSP)**, mutta ennuste perustuu pelkästään laskennalliseen mallinnukseen: tähän suuntaan ei ole tällä hetkellä **yhtään kliinistä tutkimusta eikä julkaisua**.

## Pikakatsaus

| Kohde | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Breast Neoplasms |
| Ennustettu uusi käyttöaihe | Dermatofibrosarcoma protuberans |
| TxGNN-ennustepistemäärä | 0.9930 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odotetaan) |

## Miksi ennuste voi olla perusteltu?

Lapatinibi estää sekä EGFR- (ErbB1) että HER2-reseptoria (ErbB2), ja sitä käytetään HER2-positiivisessa rintasyövässä. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Lapatinib (epävirallinen käännös): ”Lapatinibi on 4-anilinokinatsoliinirakenteinen kinaasin estäjä, joka estää sekä epidermaalisen kasvutekijäreseptorin (EGFR [ErbB1]) että ihmisen epidermaalisen reseptorin tyyppi 2 (HER2 [ErbB2]) -reseptorien solunsisäisiä tyrosiinikinaasidomeeneja (arvioidut K i app -arvot 3nM ja 13nM, vastaavasti), ja sen dissosiaation puoliintumisaika on vähintään 300 minuuttia. Lapatinibi estää ErbB-välitteistä kasvainsolujen kasvua in vitro ja useissa eläinmalleissa.” Englanninkielinen alkuteksti: "Lapatinib is a 4-anilinoquinazoline kinase inhibitor of the intracellular tyrosine kinase domains of both Epidermal Growth Factor Receptor (EGFR [ErbB1]) and of Human Epidermal Receptor Type 2 (HER2 [ErbB2]) receptors (estimated K i app values of 3nM and 13nM, respectively) with a dissociation half-life of greater than or equal to 300 minutes. Lapatinib inhibits ErbB-driven tumor cell growth in vitro and in various animal models." ([DailyMed: Tykerb (lapatinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eee37f88-ec6a-4c30-b8aa-e2c71f93088c), versio 2026-01-27; haettu 2026-11-19).

DFSP on pehmytkudossarkooma, jota ajaa pääasiassa COL1A1-PDGFB-fuusiogeeni, joka aiheuttaa PDGFRB-reseptorin jatkuvan aktivaation. Sitä hoidetaan leikkauksella ja PDGFR-estäjä imatinibilla. Mahdollinen yhteys voisi olla jaettu reseptorityrosiinikinaasien signalointi (EGFR/ERBB:n jatkosignalointireitit, kuten PI3K/AKT ja MAPK) tai läheisyys tietämysgraafissa.

Lapatinibilla ei kuitenkaan ole osoitettua vaikutusta PDGFR:ään, joka on DFSP:n pääasiallinen ajuri. Tämä heikentää ennusteen uskottavuutta merkittävästi, vaikka pistemäärä on korkea.

## Kliinisen tutkimuksen näyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

## Kirjallisuusnäyttö

Tällä hetkellä ei ole aiheeseen liittyvää kirjallisuutta.

<!-- review:begin fi-lic-20261106-lapatinib-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Myyntilupa on peruutettu (valmistaja Novartis Europharm Limited), eikä Suomessa ole voimassa olevia myyntilupia.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-lapatinib-1 -->

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000795 | Tyverb | lapatinib | Breast Neoplasms | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-lapatinib-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Tyverb-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000795), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Tyverb on tarkoitettu rintasyövän hoitoon aikuisille potilaille, joilla on HER2 (ErbB2):ta yli-ilmentävä kasvain:
> • kapesitabiiniin yhdistettynä edenneen tai metastasoineen rintasyövän hoitoon. Taudin tulee olla etenevässä vaiheessa aiemman antrasykliinia, taksaania ja trastutsumabia sisältävän hoidon jälkeen. Trastutsumabihoito tulee olla annettu metastaattisen taudin hoidoksi.(ks. kohta 5.1).
> • trastutsumabiin yhdistettynä potilailla, joilla on hormonireseptorinegatiivinen metastasoitunut tauti, joka on edennyt aikaisemmassa/aikaisemmissa solunsalpaajaan yhdistetyissä trastutsumabihoidossa/hoidoissa (Ks. Kohta 5.1).
> • aromataasi-inhibiittoriin yhdistettynä postmenopausaalisilla naisilla, joilla on hormonireseptoripositiivinen metastasoitunut tauti ja joille ei suunnitella solunsalpaajahoitoa.

Lähde: [Tyverb — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/tyverb-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000795; valmistetiedot päivitetty 06/01/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-lapatinib-1 -->

## Sytotoksisuus

| Kohde | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Kohdennettu hoito (tyrosiinikinaasin estäjä) |
| Myelosuppression riski | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Oksettavuusluokitus | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Seurantaparametrit | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Käsittelysuojaus | Katso valmisteyhteenvedon varoitukset ja varotoimet |

## Turvallisuusnäkökohdat

- **Tietämysgraafin (PrimeKG) vasta-aihemerkinnät** (eivät perustu valmisteyhteenvedon tekstiin): pitkä QT-oireyhtymä, familiaalinen pitkä QT-oireyhtymä, torsades de pointes, maksan vajaatoiminta, kaliumin puutos, interstitiaalinen keuhkosairaus, lääkeaiheuttama maksavaurio ja sydämen vajaatoiminta.
- **Lääkeyhteisvaikutukset** (100 löydettyä yhteisvaikutusta, alla keskeisimmät):
  - **Merkittävät (Major):** loperamidi, klaritromysiini.
  - **Kohtalaiset (Moderate):** mm. famotidiini, ranitidiini, simetidiini, omepratsoli, rabepratsoli, deksalansopratsoli, deksametasoni, betametasoni, hydrokortisoni, triamsinoloni, budesonidi, aprepitantti, pioglitatsoni, saksagliptiini, bisakodyyli, pikosulfaatti ja polyetyleeniglykoli.

Muuta turvallisuustietoa varten katso valmisteyhteenveto.

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold (odotetaan)**

**Perustelut:**
- Vaikka TxGNN-pistemäärä on korkea (0,9930), ennuste on pelkkä laskennallinen ehdotus ilman kliinisiä tutkimuksia tai julkaisuja (näyttötaso L5). Lapatinibilla ei ole osoitettua vaikutusta DFSP:n pääajuriin PDGFRB:hen, ja DFSP:lle on jo vakiintunut kohdennettu hoito (imatinibi).

<!-- review:begin fi-lic-20261106-lapatinib-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Lapatinibilla ei ole osoitettua vaikutusta DFSP:n pääajuriin PDGFRB:hen, ja DFSP:lle on jo vakiintunut kohdennettu hoito (imatinibi). Lisäksi Suomen myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-lapatinib-2 -->

**Eteenpäin siirtyminen edellyttää:**
- Vaikutusmekanismitietojen täydentämistä (esim. DrugBankista) ja mekanistisen yhteyden arviointia DFSP:hen
- Prekliinistä näyttöä (esim. DFSP-solulinjat, EGFR/HER2-ekspression ja -signaloinnin tarkastelu kasvaimissa)
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkimista Fimean sivustolta turvallisuusarviota varten
- Arviota siitä, tuoko lapatinibi lisäarvoa imatinibiin verrattuna, sekä tilanteen selvittämistä
- Sydän- (QT-aika, sydämen vajaatoiminta), maksa- ja keuhkoturvallisuuden seurantasuunnitelmaa, jos jatkotutkimuksia harkitaan

<!-- review:begin fi-lic-20261106-lapatinib-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Arviota siitä, tuoko lapatinibi lisäarvoa imatinibiin verrattuna, sekä tilanteen selvittämistä, kun valmiste ei ole markkinoilla Suomessa” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-lapatinib-3 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Myyntilupa on peruutettu (valmistaja Novartis Europharm Limited), eikä Suomessa ole voimassa olevia myyntilupia” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi Suomen myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”kun valmiste ei ole markkinoilla Suomessa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Tykerb (lapatinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eee37f88-ec6a-4c30-b8aa-e2c71f93088c) |
| 2026-12-25 | Tyverb-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Tyverb — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/tyverb-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

