---
layout: default
title: Letermovir
parent: Pelkkä mallin ennuste (L5)
nav_order: 260
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "LETERMOVIR"
predicted_indications: ["vulvovaginal candidiasis"]
description: "Letermovir: ennustettu uusi käyttöaihe Vulvovaginal candidiasis (näytön taso L5). Alkuperäinen käyttöaihe: Cytomegalovirus Infections"
---

# Letermovir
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

## Letermovir: Vulvovaginal candidiasis
{: .text-alpha }

## Yhteenveto

Letermoviiri on sytomegalovirusinfektioiden (CMV) hoitoon kehitetty viruslääke. TxGNN-malli ennustaa sen mahdollisesti tehoavan **vulvovaginaaliseen kandidiaasiin**. Ennusteen tueksi ei ole löytynyt **yhtään kliinistä tutkimusta eikä julkaisua**, joten ennuste perustuu pelkästään mallin laskentaan.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Cytomegalovirus Infections |
| Ennustettu uusi käyttöaihe | Vulvovaginal candidiasis |
| TxGNN-ennustepistemäärä | 0.9988 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

## Miksi ennuste voisi olla perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohtien ”Mechanism of Action” ja ”Microbiology” mukaan valmisteesta Letermovir (epävirallinen käännös): ”PREVYMIS on CMV:hen vaikuttava viruslääke. […] Letermoviiri estää CMV:n DNA-terminaasikompleksia (pUL51, pUL56 ja pUL89), jota tarvitaan viruksen DNA:n prosessointiin ja pakkaamiseen. Biokemiallinen karakterisointi ja elektronimikroskopia osoittivat, että letermoviiri vaikuttaa oikean yksikköpituuden genomien tuotantoon ja häiritsee virionien kypsymistä.” Englanninkielinen alkuteksti: "PREVYMIS is an antiviral drug against CMV. […] Letermovir inhibits the CMV DNA terminase complex (pUL51, pUL56, and pUL89) which is required for viral DNA processing and packaging. Biochemical characterization and electron microscopy demonstrated that letermovir affects the production of proper unit length genomes and interferes with virion maturation." ([DailyMed: Prevymis (letermovir) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1b49df80-be4f-47e0-a0b7-123f3e69395b), versio 2026-01-14; haettu 2026-11-19). Tunnetun farmakologian mukaan letermoviiri on CMV-spesifinen antiviraali, joka estää viruksen terminaasikompleksia (pUL56/UL89/UL51).

Ennusteen biologinen perustelu on heikko. Vulvovaginaalisen kandidiaasin aiheuttavat Candida-hiivasienet, joilla ei ole vastaavaa terminaasikompleksia. Letermoviirin kohdetta ei siis esiinny sienissä, eikä mekanistista yhteyttä alkuperäisen ja ennustetun käyttöaiheen välillä voida osoittaa.

TxGNN-pistemäärä (0,9988) on tietämysgraafipohjainen ennuste, joka ei yksin kerro biologisesta mekanismista. Se voi johtua graafin rakenteen artefakteista, kuten yhteisistä naapurisolmuista tai yhteisvaikutuskuvioista, eikä todellisesta sienilääkevaikutuksesta. Mahdollinen yhteys vaatisi riippumattoman validoinnin, esimerkiksi Candida-herkkyysmäärityksiä laboratoriossa (in vitro).

## Kliininen tutkimusnäyttö

Ennustettuun käyttöaiheeseen liittyviä kliinisiä tutkimuksia ei ole tällä hetkellä rekisteröity.

## Kirjallisuusnäyttö

Aiheeseen liittyvää kirjallisuutta ei ole tällä hetkellä saatavilla.

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004536 | Prevymis | Letermovir | Cytomegalovirus Infections | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-letermovir-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Prevymis-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004536), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> PREVYMIS on tarkoitettu sytomegaloviruksen (CMV) uudelleenaktivoitumisen ja viruksen aiheuttaman taudin ehkäisyyn allogeenisen kantasolusiirron (HSCT) saaneille CMV-seropositiivisille aikuisille ja vähintään 15 kg painaville pediatrisille potilaille.
> PREVYMIS on tarkoitettu sytomegaloviruksen aiheuttaman taudin ehkäisyyn CMV-seronegatiivisilla aikuisilla ja vähintään 40 kg painavilla pediatrisilla potilailla, jotka ovat saaneet munuaissiirteen CMV-seropositiiviselta luovuttajalta.

Lähde: [Prevymis — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/prevymis-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004536; valmistetiedot päivitetty 12/12/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-letermovir-1 -->

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoituksia ja vasta-aiheita ei ole tämän raportin aineistossa. Niistä on tarkistettava tiedot valmisteyhteenvedosta.

**Lääkeyhteisvaikutukset:** Yhteisvaikutushaku tehtiin, ja se tuotti yhteensä 100 yhteisvaikutusta. Raportin aineistossa on näistä 20. Tärkeimmät:

- **Merkittävät (Major):** eliglustaatti, naloksegoli, sisapridi
- **Kohtalaiset (Moderate):** mm. hydrokortisoni, deksametasoni, betametasoni, budesonidi, triamsinoloni, omepratsoli, lansopratsoli, klaritromysiini, aprepitantti, pioglitatsoni, glimepiridi, klooripropamidi, asetoheksamidi, saksagliptiini, naldemediini ja nitisinoni

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odota)**

**Perustelu:**
Ennuste perustuu vain tietämysgraafimalliin (L5), eikä sille ole kliinistä tai kirjallisuusnäyttöä. Lisäksi letermoviirin kohde puuttuu Candida-sienistä, joten mekanistinen perustelu on heikko.

<!-- review:begin fi-lic-20261106-letermovir-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Lisäksi letermoviirin kohde puuttuu Candida-sienistä, joten mekanistinen perustelu on heikko. Suomessa ainoa myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-letermovir-1 -->

**Eteenpäin siirtyminen edellyttää:**
- Candida-lajien in vitro -herkkyystestejä letermoviirille
- Letermoviirin vaikutusmekanismitietojen täydentämistä (DrugBank)
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkimista Fimean sivustolta (estää turvallisuusarvioinnin jatkamisen)
- Lääkemuotojen ja antoreittien yhteensopivuuden selvittämistä paikalliseen käyttöön
- Myyntiluvan tilanteen selvittämistä Suomessa

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Suomessa ainoa myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Prevymis (EMEA/H/C/004536) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Prevymis (letermovir) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1b49df80-be4f-47e0-a0b7-123f3e69395b) |
| 2026-12-25 | Prevymis-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Prevymis — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/prevymis-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

