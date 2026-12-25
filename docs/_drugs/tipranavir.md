---
layout: default
title: Tipranavir
parent: Pelkkä mallin ennuste (L5)
nav_order: 439
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Tipranavir: ennustettu uusi käyttöaihe Kissan hankinnainen immuunipuutosoireyhtymä (feline acquired immunode… (näytön taso L5). Alkuperäinen käyttöaihe: HIV-infektiot"
monitor_inn: "TIPRANAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia", "fibroma of prostate", "Brenner tumor", "benign reproductive system neoplasm", "benign prostate phyllodes tumor"]
---

# Tipranavir
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **8** kpl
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

## Tipranaviiri: Kissan hankinnainen immuunikatooireyhtymä
{: .text-alpha }

## Yhteenveto

Tipranaviiri on HIV-1-proteaasin estäjä, jota on käytetty HIV-infektion hoitoon. TxGNN-malli ennustaa sen mahdolliseksi hoidoksi **kissan hankinnaiseen immuunipuutosoireyhtymään** (pistemäärä 0,9999), mutta ennusteen tueksi ei ole toistaiseksi **yhtään kliinistä tutkimusta eikä julkaisua**. Ennuste perustuu pelkästään mallin tuottamaan verkostoyhteyteen.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | HIV-infektiot |
| Ennustettu uusi käyttöaihe | Kissan hankinnainen immuunipuutosoireyhtymä (feline acquired immunodeficiency syndrome) |
| TxGNN-ennustepistemäärä | 0,9999 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

Tipranaviiri estää HIV-1-viruksen proteaasientsyymiä, joka tarvitaan viruksen kypsymiseen. ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Tipranavir vaikutusmekanismiksi (epävirallinen käännös): ”Ihmisen immuunikatoviruksen tyypin 1 proteaasin estäjä”. Englanninkielinen alkuteksti: "Human immunodeficiency virus type 1 protease inhibitor" ([ChEMBL CHEMBL222559 (tipranavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL222559), CC BY-SA 3.0; haettu 2026-11-19).

Kissan immuunipuutosvirus (FIV) on lentivirus, jonka proteaasi on rakenteellisesti sukua HIV-1-proteaasille. Siksi ristiin vaikuttaminen on mahdollista. Tipranaviirin ei-peptidimäisen rakenteen on raportoitu estävän joitakin sukulaisretrovirusten proteaaseja in vitro, mutta tästä ei ole tässä aineistossa dataa. Korkea pistemäärä heijastaa todennäköisesti lääkkeen tunnettua HIV-lääkeluokkaa ja verkostoetäisyyttä, ei itsenäistä näyttöä.

<!-- review:begin fi-lic-20261106-tipranavir-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Lisäksi valmiste on peruutettu, eikä aineistossa ole dokumentoitua eläinlääkinnällistä käyttöä.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-tipranavir-1 -->

---

## Muut ennustetut käyttöaiheet

Aineistossa oli yhteensä 10 ennustetta. Kaikkien suositus on Hold, eikä yhdellekään ole kliinistä tutkimusta tai julkaisuja.

<!-- review:begin fi-lic-20261106-tipranavir-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Myyntilupa (valmistaja Boehringer Ingelheim International GmbH) on peruutettu, eikä voimassa olevia lupia ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-tipranavir-2 -->

| Sija | Käyttöaihe | Pistemäärä | Näytön taso | Huomio |
|------|------|------|------|------|
| 2 | Simiaaninen immuunipuutosvirusinfektio (SIV) | 0,9999 | L5 | Proteaasi on hyvin homologinen HIV-1:n kanssa, mutta kyseessä on HIV:n eläinmalli, ei uusi ihmisen käyttöaihe |
| 3 | Neurokehityshäiriö, johon liittyy ataksinen kävely, puheen puuttuminen ja aivokuoren valkean aineen väheneminen | 0,9999 | L5 | Uskottavaa mekanistista yhteyttä ei löydy; todennäköisesti mallin artefakti |
| 4 | Vanhentunut familiaalinen yhdistetty hyperlipidemia | 0,9993 | L5 | HIV-proteaasin estäjät aiheuttavat dyslipidemiaa haittavaikutuksena, joten hoitohyöty on epäuskottava |
| 7 | Eturauhasen fibrooma | 0,9944 | L5 | Vain ennuste, ei kliinistä näyttöä |
| 8 | Brennerin kasvain | 0,9939 | L5 | Harvinainen, tyypillisesti hyvänlaatuinen munasarjakasvain, hoito kirurginen |
| 9 | Lisääntymiselinten hyvänlaatuinen kasvain | 0,9939 | L5 | Laaja kategoria; tipranaviirin vakavat riskit (maksatoksisuus, kallonsisäinen verenvuoto) tekevät hyöty–riskisuhteesta epäedullisen |
| 10 | Eturauhasen hyvänlaatuinen phyllodes-kasvain | 0,9931 | L5 | Erittäin harvinainen; ei näyttöä |

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000631 | Aptivus | tipranavir | HIV Infections | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-tipranavir-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Aptivus-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000631), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Aptivus-valmiste yhdessä pieniannoksisen ritonaviirin kanssa on tarkoitettu HIV-1-infektion antiretroviraaliseen yhdistelmähoitoon aiemmin monia lääkehoitoja saaneille aikuisille ja vähintään 12-vuotiaille nuorille, joiden kehon pinta-ala on ≥ 1,3 m2 tai paino ≥ 36 kg ja joilla on useille proteaasinestäjille resistentti virus. Aptivus-valmistetta täytyy käyttää ainoastaan osana aktiivista antiretroviraaliyhdistelmähoitoa potilaille, joilla ei ole muita terapeuttisia vaihtoehtoja.

Lähde: [Aptivus — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/aptivus-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000631; valmistetiedot päivitetty 23/04/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-tipranavir-1 -->

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoituksia ja vasta-aiheita ei ollut saatavilla, joten niihin tulee perehtyä pakkausselosteesta ja valmisteyhteenvedosta.

**Tietämyskuvaajaan perustuvat vasta-aiheet** (TxGNN/PrimeKG-verkosto, ei valmisteyhteenvedon teksti): maksan vajaatoiminta, maksasairaus, sappirakon sairaus, hyperglykemia, diabetes, diabeettinen ketoasidoosi, krooninen C- ja B-hepatiitti, C-hepatiitti, veren hyytymishäiriöt, hypertriglyseridemia, hyperbilirubinemia (myös perinnöllinen), Gilbertin oireyhtymä, vammat, aivosyöpä ja aivokasvaimet, kallonsisäinen verenvuoto, hepatiitti sekä hemofilia (myös naiskantajien oireinen muoto).

**Lääkeyhteisvaikutukset:** Kyselyssä löytyi yhteensä 100 yhteisvaikutusta, joista tässä on esitetty 20.
- **Vakavat (Major):** asetyylisalisyylihappo, eluksadoliini.
- **Kohtalaiset (Moderate):** mm. diabeteslääkkeet (akarboosi, albiglutidi, alogliptiini, metformiini, pioglitatsoni, kanagliflotsiini, klooripropamidi, dapagliflotsiini, dulaglutidi, empagliflotsiini, linagliptiini), loperamidi, deksametasoni, kolihappo, klaritromysiini, magnesiumoksidi, eliglustaatti ja metronidatsoli (paikallinen).

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold**

**Perustelut:**
- Ennusteelle ei ole kliinistä tai kirjallisuusnäyttöä. Sen turvallisuusprofiili on vakava (mm. maksatoksisuus ja kallonsisäinen verenvuoto).
- Ennustettu kohde on eläinlääkinnällinen, eikä ihmisen uutta käyttöaihetta ole osoitettu. Useimmat muut ennusteet joko kuuluvat jo HIV-käyttöaiheeseen tai niille ei löydy uskottavaa mekanismia.

<!-- review:begin fi-lic-20261106-tipranavir-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Lisäksi valmiste on peruutettu Suomessa ja sen turvallisuusprofiili on vakava (mm. maksatoksisuus ja kallonsisäinen verenvuoto).” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-tipranavir-3 -->

**Etenemiseksi tarvitaan:**
- Vaikutusmekanismin tiedot (MOA), esimerkiksi DrugBankista
- Valmisteyhteenvedon varoitukset ja vasta-aiheet Fimean sivuilta
- Prekliiniset in vitro -tiedot tipranaviirin vaikutuksesta FIV-proteaasiin
- Arvio eläinlääkinnällisen käytön mahdollisuudesta, tarvittavista antoreiteistä ja sääntelypolusta

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi valmiste on peruutettu, eikä aineistossa ole dokumentoitua eläinlääkinnällistä käyttöä” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Myyntilupa (valmistaja Boehringer Ingelheim International GmbH) on peruutettu, eikä voimassa olevia lupia ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi valmiste on peruutettu uomessa ja s” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella (päivitetty 2026-11-20; aiempi versio tallessa lokissa) | [ChEMBL CHEMBL222559 (tipranavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL222559) |
| 2026-12-25 | Aptivus-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Aptivus — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/aptivus-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

