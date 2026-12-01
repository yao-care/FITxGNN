---
layout: default
title: Reteplase
parent: Pelkkä mallin ennuste (L5)
nav_order: 376
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "RETEPLASE"
predicted_indications: ["congenital coronary artery anomaly", "coronary stenosis", "heparin cofactor 2 deficiency", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations", "antithrombin deficiency type 2", "hemolytic anemia due to glucophosphate isomerase deficiency"]
description: "Reteplase: ennustettu uusi käyttöaihe Congenital coronary artery anomaly (näytön taso L5). Alkuperäinen käyttöaihe: Myocardial Infarction"
---

# Reteplase
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **7** kpl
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

## Reteplase: Congenital coronary artery anomaly
{: .text-alpha }

## Yhden virkkeen yhteenveto

Reteplaasi on yhdistelmä-kudosplasminogeeniaktivaattorin muunnos, jota on alun perin käytetty sydäninfarktin hoitoon.
TxGNN-malli ennustaa sen voivan tehota **posteroinferioriseen sydäninfarktiin**, mutta ennuste perustuu pelkkään mallilaskentaan: tähän kohteeseen ei ole rekisteröityjä kliinisiä tutkimuksia eikä julkaisuja. Lisäksi kohde on alkuperäisen käyttöaiheen alatyyppi, ei varsinainen uusi käyttöaihe.

## Pikayhteenveto

| Kohde | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Myocardial Infarction |
| Ennustettu uusi käyttöaihe | Congenital coronary artery anomaly |
| TxGNN-ennusteen pistemäärä | 0.9980 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Keskitetty EU-myyntilupa (EMA) peruttu (1/1) – kansallisia myyntilupia (Fimea) ei ole tässä käytetyissä tiedoissa |
| Myyntilupien määrä | 1 (voimassa: 0) |
| Suositeltu päätös | Hold (odota) |

## Miksi ennuste on perusteltu?

Reteplaasi on yhdistelmä-DNA-tekniikalla tuotettu kudosplasminogeeniaktivaattorin muunnos. Se muuttaa plasminogeenin plasmiiniksi, joka liuottaa sepelvaltimoa tukkivan trombin. ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Reteplase vaikutusmekanismiksi (epävirallinen käännös): ”Kudostyypin plasminogeenin aktivaattori, eksogeeninen proteiini”. Englanninkielinen alkuteksti: "Tissue-type plasminogen activator exogenous protein" ([ChEMBL CHEMBL2107885 (reteplase): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107885), CC BY-SA 3.0; haettu 2026-11-19).

Posteroinferiorinen sydäninfarkti on hyväksytyn käyttöaiheen (sydäninfarkti) anatominen alatyyppi. Mekanistinen yhteys on siksi uskottava: molemmissa tilanteissa taustalla on sepelvaltimon trombiin liittyvä tukos. Samasta syystä kyse ei ole aidosta lääkkeen uudelleenkäytöstä. Korkea pistemäärä kuvastaa pikemminkin sitä, että kohde on lähellä alkuperäistä käyttöaihetta.

Muut ennustetut kohteet ovat enimmäkseen heikosti perusteltuja. Perinnölliset trombofiliat (hepariinikofaktori 2:n puutos, antitrombiinin puutos tyyppi 2) voisivat teoriassa liittyä akuuttiin tromboosiin, mutta liuotushoito ei korjaa taustasairautta ja siihen liittyy verenvuotoriski. Kromosomipoikkeama, beetatalassemia ja glukoosifosfaatti-isomeraasin puutoksen aiheuttama hemolyyttinen anemia eivät ole uskottavia kohteita, ja ne ovat todennäköisesti tietämysgraafin artefakteja.

## Kliiniset tutkimukset

Toistaiseksi ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia. Tämä koskee ensisijaista ennustetta sekä kaikkia muita ennustettuja kohteita.

## Kirjallisuusnäyttö

Ensisijaiselle kohteelle (posteroinferiorinen sydäninfarkti) ei ole kirjallisuutta. Alla on lähimpien muiden ennustettujen kohteiden kirjallisuus. Se tukee ennustetta vain välillisesti.

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [15800019](https://pubmed.ncbi.nlm.nih.gov/15800019/) | 2005 | Kohortti (GUSTO-V-aineiston jälkianalyysi) | European Heart Journal | Aktivoidun partiaalisen tromboplastiiniajan (aPTT) yhteys kliinisiin tuloksiin, kun annettiin tavanomainen reteplaasiannos tai puolikas annos reteplaasia yhdessä abtsiksimabin kanssa. Kohteena sepelvaltimostenoosi. |
| [11079647](https://pubmed.ncbi.nlm.nih.gov/11079647/) | 2000 | Kliininen tutkimus | Journal of the American College of Cardiology | Varhaisen pallolaajennuksen (PCI) hyödyntäminen reteplaasin jälkeen, abtsiksimabin kanssa tai ilman (SPEED/GUSTO-4-pilotti) sydäninfarktissa. |
| [21351226](https://pubmed.ncbi.nlm.nih.gov/21351226/) | 2011 | Tapausselostus | Catheterization and Cardiovascular Interventions | Suojaamattoman vasemman päärungon primaari-PCI sepelvaltimoon laitetuilla lääkepinnoitetuilla stenteillä, apuna sepelvaltimonsisäinen reteplaasi; potilaalla posterolateraalinen infarkti. |
| [16786798](https://pubmed.ncbi.nlm.nih.gov/16786798/) | 2005 | Tapausselostus | Przeglad Lekarski | Alaseinän ja oikean kammion infarkti potilaalla, jolla synnynnäinen eteisväliseinän aukko. Reteplaasi ja abtsiksimabi johtivat EKG:n perusteella reperfuusioon. |
| [34512848](https://pubmed.ncbi.nlm.nih.gov/34512848/) | 2021 | Tapausselostus / katsaus (EKG-diagnostiikka) | Pan African Medical Journal | De Winter -kuvio spontaanin sepelvaltimotukoksen tunnistamisessa. Diagnostinen artikkeli, ei näyttöä reteplaasin hyödystä. |

## Myyntiluvat Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000105 | Rapilysin | reteplase | Myocardial Infarction | Peruttu |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

Myyntiluvat ja niiden tila ovat yllä olevassa taulukossa.

<!-- review:begin fi-lic-20261201s-reteplase-1 -->

> **Tarkistuskorjaus (2026-12-01)**: Alun perin tässä luki: ”Myyntilupa on peruutettu, eikä voimassa olevia myyntilupia ole.” Kiinteät myyntilupien määrät ja tilat poistettiin (tarkistus 2026-12-01), koska ne muuttuvat EMA:n viikoittain päivittyvien tietojen mukana; ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Kansallisia myyntilupia (Fimea) ei ole näissä tiedoissa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261201s-reteplase-1 -->

## Turvallisuusnäkökohdat

- **Lääkeyhteisvaikutukset:** Yhteisvaikutushaku tuotti yhteensä 100 tulosta. Merkittävimmät (vaikeusaste "Major") ovat vuotoriskiä lisäävien tai hyytymiseen vaikuttavien lääkkeiden kanssa:
  - abtsiksimabi
  - apiksabaani
  - betriksabaani
  - akalabrutinibi
  - avapritinibi
  - deferasiroksi
  - ibritumomabitiuksetaani
  - tositumomabi (myös I-131)
- Keskivaikeita (Moderate) yhteisvaikutuksia on mm. asetyylisalisyylihapon, ibuprofeenin, ketorolaakin, selekoksibin, aminokapronihapon, omega-3-rasvahappojen, deksfenfluramiinin, fenfluramiinin ja sibutramiinin kanssa.

Muiden turvallisuustietojen osalta katso valmisteyhteenveto.

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odota)**

**Perustelut:**
- Ensisijaiselle ennusteelle on vain mallipohjainen tuki (L5), eikä kliinisiä tutkimuksia tai julkaisuja ole. Kohde on lisäksi jo hyväksytyn käyttöaiheen alatyyppi.

<!-- review:begin fi-lic-20261201s-reteplase-2 -->

> **Tarkistuskorjaus (2026-12-01)**: Alun perin tässä luki: ”Ainoa valmiste on peruutettu markkinoilta Suomessa.” Kiinteät myyntilupien määrät ja tilat poistettiin (tarkistus 2026-12-01), koska ne muuttuvat EMA:n viikoittain päivittyvien tietojen mukana; ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Kansallisia myyntilupia (Fimea) ei ole näissä tiedoissa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261201s-reteplase-2 -->

**Jatkaminen edellyttää seuraavaa:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkiminen Fimean sivustolta (turvallisuusseulonnan estävä tietoaukko)
- Vaikutusmekanismin yksityiskohtaisten tietojen täydentäminen DrugBankista
- Arvio siitä, onko alatyypin erillinen arviointi lainkaan tarpeen, koska se kuuluu jo hyväksyttyyn sydäninfarktin käyttöaiheeseen
- Sepelvaltimostenoosin tarkastelu mahdollisena jatkotutkimuskysymyksenä (reteplaasia on tutkittu PCI:n apuna), mutta nykyinen näyttö on vain epäsuoraa
- Vuotoriskin arviointi yhteisvaikutusten osalta, erityisesti antikoagulanttien ja verihiutaleiden estäjien kanssa

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella (päivitetty 2026-11-20; aiempi versio tallessa lokissa) | [ChEMBL CHEMBL2107885 (reteplase): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107885) |
| 2026-12-01 | „Myyntilupa on peruutettu, eikä voimassa olevia myyntilupia ole.“ → „Myyntiluvat ja niiden tila ovat yllä olevassa taulukossa.“ | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „Ainoa valmiste on peruutettu markkinoilta Suomessa.“ → „(poistettu)“ | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

