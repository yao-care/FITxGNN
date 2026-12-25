---
layout: default
title: Erdafitinib
parent: Pelkkä mallin ennuste (L5)
nav_order: 172
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "ERDAFITINIB"
predicted_indications: ["pulmonary hypertension", "kyphoscoliotic heart disease", "amenorrhea (disease)", "rheumatoid arthritis", "amyotrophic lateral sclerosis", "brachydactyly-syndactyly syndrome"]
description: "Erdafitinib: ennustettu uusi käyttöaihe Keuhkoverenpainetauti (pulmonary hypertension) (näytön taso L5). Alkuperäinen käyttöaihe: Urologic Neoplasms"
---

# Erdafitinib
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **6** kpl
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

## Erdafitinib: Keuhkoverenpainetauti (pulmonary hypertension)
{: .text-alpha }

## Yhden lauseen yhteenveto

Erdafitinibi on FGFR-tyrosiinikinaasin estäjä, jota on käytetty urologisten kasvainten hoitoon. TxGNN-malli ennustaa sen voivan tehota **keuhkoverenpainetautiin** (pulmonary hypertension), mutta ennusteen tueksi ei ole tällä hetkellä **yhtään kliinistä tutkimusta eikä julkaisua**. Näyttö perustuu vain mallin ennusteeseen.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Urologic Neoplasms |
| Ennustettu uusi käyttöaihe | Keuhkoverenpainetauti (pulmonary hypertension) |
| TxGNN-ennustepisteet | 0.9938 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

Erdafitinibi on pan-FGFR-estäjä (FGFR1–4), joka estää fibroblastikasvutekijän reseptorien signalointia. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Erdafitinib (epävirallinen käännös): ”Erdafitinibi on kinaasin estäjä, joka in vitro -tietojen perusteella sitoutuu FGFR1:een, FGFR2:een, FGFR3:een ja FGFR4:ään ja estää niiden entsymaattista aktiivisuutta. Erdafitinibi esti FGFR:n fosforylaatiota ja signalointia sekä heikensi solujen elinkykyä solulinjoissa, jotka ilmentävät FGFR-geenimuutoksia, mukaan lukien pistemutaatiot, amplifikaatiot ja fuusiot.” Englanninkielinen alkuteksti: "Erdafitinib is a kinase inhibitor that binds to and inhibits enzymatic activity of FGFR1, FGFR2, FGFR3 and FGFR4 based on in vitro data. Erdafitinib inhibited FGFR phosphorylation and signaling and decreased cell viability in cell lines expressing FGFR genetic alterations, including point mutations, amplifications, and fusions." ([DailyMed: Balversa (erdafitinib) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee), versio 2025-10-24; haettu 2026-11-19).

FGF/FGFR-signaloinnin on esitetty osallistuvan keuhkovaltimoiden uudelleenmuovautumiseen sekä sileälihas- ja endoteelisolujen lisääntymiseen keuhkovaltimoverenpainetaudissa. Siksi biologinen peruste on olemassa. Alkuperäinen käyttöaihe (urologiset kasvaimet) ja ennustettu käyttöaihe ovat kuitenkin kliinisesti hyvin kaukana toisistaan, eikä yhteyttä ole osoitettu tutkimuksin.

Ennuste perustuu pelkästään TxGNN-pisteisiin. FGFR:n esto aiheuttaa lisäksi lääkeaineluokalle tyypillisiä haittoja, kuten hyperfosfatemiaa, mikä on otettava huomioon mahdollisessa jatkokehityksessä.

### Muut ennustetut käyttöaiheet

Muut ennusteet ovat samoin vain mallipohjaisia (taso L5, suositus Hold):

| Ennustettu käyttöaihe | TxGNN-pisteet | Huomio |
|------|------|------|
| Kyphoscoliotic heart disease | 0.9927 | Selvää mekanistista yhteyttä FGFR:n estoon ei ole |
| Amenorrea | 0.9926 | Suoraa mekanistista perustetta ei löydetty; FGFR:n esto voi pahentaa lisääntymisterveyden häiriöitä |
| Nivelreuma | 0.9925 | Uskottava mutta validoimaton peruste; yksi epäsuora katsausartikkeli |
| Amyotrofinen lateraaliskleroosi | 0.9906 | Vaikutuksen suunta epäselvä, esto voi olla haitallinen |
| Brakydaktylia-syndaktylia-oireyhtymä | 0.9903 | Synnynnäinen kehityshäiriö, estäjä tuskin korjaa muodostuneita epämuodostumia |

---

## Kliininen näyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Ensisijaiselle ennusteelle (keuhkoverenpainetauti) ei ole saatavilla aiheeseen liittyvää kirjallisuutta.

Yksi viite löytyi nivelreumaennusteelle (sijalla 4):

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [31862477](https://pubmed.ncbi.nlm.nih.gov/31862477/) | 2020 | Katsaus | Pharmacological research | Yleiskatsaus FDA:n hyväksymien pienmolekyylisten proteiinikinaasinestäjien ominaisuuksiin (mm. erdafitinibi). Ei sisällä nivelreumaa koskevaa erdafitinibitietoa, joten antaa vain epäsuoran taustan. |

---

## Tiedot Suomen markkinoista

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/006050 | Balversa | Erdafitinib | Urologic Neoplasms | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-erdafitinib-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Balversa-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/006050), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Balversa monoterapiana on tarkoitettu sellaisten aikuispotilaiden hoitoon, joilla on leikkaukseen soveltumaton tai metastasoitunut uroteelikarsinooma, jossa on tietynlaisia fibroblastikasvutekijäreseptorin 3 (FGFR3) geenimuutoksia, ja jotka ovat aiemmin saaneet vähintään yhden PD-1:n tai PD-L1:n estäjää sisältävän hoitolinjan leikkaukseen soveltumattoman tai metastasoituneen sairauden hoitoon (ks. kohta 5.1).

Lähde: [Balversa — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/balversa-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/006050; valmistetiedot päivitetty 23/06/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-erdafitinib-1 -->

## Sytotoksisuus

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Kohdennettu hoito (FGFR-tyrosiinikinaasin estäjä) |
| Luuydinsuppressioriski | Tarkemmat tiedot puuttuvat; katso valmisteyhteenvedon varoitukset ja varotoimet |
| Oksentelua aiheuttava vaikutus | Tarkemmat tiedot puuttuvat; katso valmisteyhteenveto |
| Seurattavat parametrit | Seerumin fosfaatti (FGFR-estäjille tyypillinen hyperfosfatemia), verenkuva sekä maksan ja munuaisten toiminta |
| Käsittelysuojaus | Katso valmisteyhteenvedon varoitukset ja varotoimet |

---

## Turvallisuushuomiot

**Lääkeinteraktiot:** Tietokannasta löytyi yhteensä 100 interaktiota, joista alla on esimerkkejä.

- **Merkittävä (Major):** kolekalsiferoli, deksametasoni, kalsiumfosfaatti, kalsifediolli, kalsitrioli, kalsiumasetaatti, klaritromysiini, magnesiumoksidi, magnesiumsulfaatti, magnesiumkloridi
- **Kohtalainen (Moderate):** metformiini, loperamidi, saksagliptiini, eliglustaatti, empagliflotsiini, linagliptiini, naldemedini, naloksegoli, prukalopridi, rifaksimiini

Muista turvallisuustiedoista katso valmisteyhteenveto.

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odota)**

**Perustelut:**
- Kaikki ennusteet perustuvat vain TxGNN-malliin (taso L5) ilman kliinisiä tutkimuksia tai suoraa kirjallisuutta. Valmisteyhteenvedon turvallisuustiedot puuttuvat.

<!-- review:begin fi-lic-20261106-erdafitinib-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ainoa tieto Suomen myyntiluvasta on peruutettu, ja valmisteyhteenvedon turvallisuustiedot puuttuvat.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-erdafitinib-1 -->

**Jatkotoimien edellytykset:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkiminen Fimeasta
- Vaikutusmekanismitietojen täydentäminen (DrugBank)
- Prekliinisen tutkimusnäytön kerääminen FGFR-estosta keuhkoverenpainetaudissa
- Turvallisuusarvio, erityisesti hyperfosfatemian ja muiden FGFR-estäjille tyypillisten haittojen osalta
- Annostelureittien ja lääkemuotojen yhteensopivuuden selvitys

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Ainoa tieto Suomen myyntiluvasta on peruutettu, ja v” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Balversa (EMEA/H/C/006050) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Balversa (erdafitinib) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee) |
| 2026-12-25 | Balversa-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Balversa — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/balversa-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

