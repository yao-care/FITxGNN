---
layout: default
title: Venetoclax
parent: Pelkkä mallin ennuste (L5)
nav_order: 466
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "VENETOCLAX"
predicted_indications: ["Hodgkins lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Ewing sarcoma", "follicular lymphoma", "metastatic neoplasm", "malignant spiradenoma"]
description: "Venetoclax: ennustettu uusi käyttöaihe Hodgkins lymphoma (näytön taso L5). Alkuperäinen käyttöaihe: Leukemia, Lymphocytic, Chronic, B-Cell"
---

# Venetoclax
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

## Venetoclax: Hodgkins lymphoma
{: .text-alpha }

## Yhden lauseen yhteenveto

Venetoklaksi on suun kautta otettava BCL-2-estäjä, jonka alkuperäinen käyttöaihe on krooninen B-solulymfaattinen leukemia (KLL).
Tämän suunnan tukena on tähän raporttiin koottujen tietojen mukaan **34 kliinistä tutkimusta** ja **20 julkaisua**.
Tietoaineiston ykkösennuste (KLL/SLL:n alatyyppi) on käytännössä jo hyväksytty käyttöaihe, joten myeloinen leukemia on ensimmäinen todellinen uudelleenkäyttökohde.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Leukemia, Lymphocytic, Chronic, B-Cell |
| Ennustettu uusi käyttöaihe | Hodgkins lymphoma |
| TxGNN-ennusteen pistemäärä | 0.9951 |
| Näytön taso | L5 (myeloinen leukemia) |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Etene suojatoimin (myeloinen leukemia) |

**Huomio:** Raportti keskittyy myeloiseen leukemiaan, koska se on ensimmäinen ennuste, jolla on aito uudelleenkäyttöpotentiaali ja vahva näyttö. Tietoaineiston ykkös- ja kakkossijan ennusteet ovat KLL/SLL:n molekulaarisia alatyyppejä, jotka kuuluvat jo hyväksytyn käyttöaiheen piiriin.

---

## Miksi ennuste on järkevä?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Venetoclax (epävirallinen käännös): ”Venetoklaksi on selektiivinen ja suun kautta biologisesti hyötyosuuksinen pienimolekyylinen BCL-2:n estäjä; BCL-2 on antiapoptoottinen proteiini. BCL-2:n yli-ilmentymistä on osoitettu KLL- ja AML-soluissa, joissa se välittää kasvainsolujen eloonjäämistä, ja siihen on liittynyt resistenssi solunsalpaajille.” Englanninkielinen alkuteksti: "Venetoclax is a selective and orally bioavailable small-molecule inhibitor of BCL-2, an anti-apoptotic protein. Overexpression of BCL-2 has been demonstrated in CLL and AML cells where it mediates tumor cell survival and has been associated with resistance to chemotherapeutics." ([DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018), versio 2026-05-20; haettu 2026-11-19). Tunnetun tiedon perusteella venetoklaksi on selektiivinen BCL-2-estäjä, joka palauttaa syöpäsolujen apoptoosin. Sen teho KLL:ssä on osoitettu, ja mekanistisesti se voi soveltua myös myeloiseen leukemiaan.

Akuutin myeloisen leukemian (AML) solut ovat usein riippuvaisia BCL-2:sta. Venetoklaksin ja hypometyloivien lääkkeiden yhdistelmä on vakiintunutta kliinistä käytäntöä, ja siitä on runsaasti vaiheen 2/3 tutkimusnäyttöä. Tietoaineisto ei sisällä ratkaisevien tutkimusten tuloksia suoraan, ja venetoklaksi on jo hyväksytty AML:ään monissa maissa, joten kyse on pitkälti vakiintuneesta käytöstä eikä uudesta uudelleenkäytöstä.

Muita ennusteita:
- **Follikulaarinen lymfooma**: t(14;18)-translokaatio aiheuttaa BCL-2:n yliekspression, mikä antaa vahvan mekanistisen perustelun. Näyttö on vaiheen 1/2 tutkimuksia (L2).
- **BCR-ABL1-positiivinen krooninen myelooinen leukemia**: BCL-2-riippuvuus tukee yhdistelmää tyrosiinikinaasi-inhibiittoreiden kanssa, erityisesti blastivaiheessa (L2).
- **Hodgkinin lymfooma**: mekanistinen yhteys on heikko, koska klassisessa Hodgkinin lymfoomassa korostuu MCL-1/BCL-xL-riippuvuus. Tutkimukset ovat lähinnä B-solulymfoomien tutkimuksia.
- **Ewingin sarkooma, pahanlaatuinen spiradenooma**: näyttö on esikliinistä tai puuttuu kokonaan (L5).

---

## Kliininen tutkimusnäyttö (myeloinen leukemia)

| Tutkimusnumero | Vaihe | Tila | Osallistujat | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT06852222](https://clinicaltrials.gov/study/NCT06852222) | Vaihe 3 | Rekrytoi | 600 | Bleksimeniibi + venetoklaksi + atsasitidiini vs. lumelääke + VEN+AZA, uusi NPM1/KMT2A-AML, ei intensiivihoitoon sopivat |
| [NCT04708054](https://clinicaltrials.gov/study/NCT04708054) | Vaihe 2/3 | Rekrytoi | 324 | Venetoklaksi lisättynä fraktioituun busulfaanihoito-ohjelmaan, korkean riskin AML/MDS |
| [NCT05177731](https://clinicaltrials.gov/study/NCT05177731) | Vaihe 3 | Aktiivinen, ei rekrytoi | 188 | Venetoklaksi + desitabiini vs. tavanomainen "7+3"-induktio nuorilla aikuisilla |
| [NCT07132684](https://clinicaltrials.gov/study/NCT07132684) | Vaihe 3 | Rekrytoi | 240 | VA vs. D/IA-induktio iäkkäillä, intensiivihoitoon sopivilla AML-potilailla |
| [NCT07514936](https://clinicaltrials.gov/study/NCT07514936) | Vaihe 3 | Rekrytoi | 120 | Venetoklaksi-atsasitidiini + kidamidi ja CAG vs. 3+7 iäkkäillä |
| [NCT02250937](https://clinicaltrials.gov/study/NCT02250937) | Vaihe 2 | Aktiivinen, ei rekrytoi | 116 | Venetoklaksi + busulfaani/kladribiini/fludarabiini-valmistelu allogeeniseen siirtoon |
| [NCT03471260](https://clinicaltrials.gov/study/NCT03471260) | Vaihe 1/2 | Rekrytoi | 96 | Ivosidenibi + venetoklaksi ± atsasitidiini IDH1-mutatoituneessa sairaudessa |
| [NCT06696183](https://clinicaltrials.gov/study/NCT06696183) | Vaihe 2 | Rekrytoi | 60 | Gilteritinibi + venetoklaksi + atsasitidiini FLT3-mutatoituneessa AML:ssä |
| [NCT07228273](https://clinicaltrials.gov/study/NCT07228273) | Vaihe 2 | Rekrytoi | 102 | Venetoklaksi + FLAG-IDA vs. tavanomainen hoito uudessa AML:ssä |
| [NCT03844815](https://clinicaltrials.gov/study/NCT03844815) | Vaihe 1 | Aktiivinen, ei rekrytoi | 26 | Venetoklaksi + 10 päivän desitabiinihoito-ohjelma AML:ssä |

Lisäksi tietoaineistossa on useita muita myeloiseen leukemiaan liittyviä vaiheen 1/2 yhdistelmätutkimuksia.

---

## Kirjallisuusnäyttö (myeloinen leukemia)

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [29339097](https://pubmed.ncbi.nlm.nih.gov/29339097/) | 2018 | Vaiheen 1b tutkimus | Lancet Oncology | Venetoklaksi + desitabiini/atsasitidiini iäkkäillä aiemmin hoitamattomilla AML-potilailla: turvallisuus ja alustava teho |
| [40913104](https://pubmed.ncbi.nlm.nih.gov/40913104/) | 2025 | Vaiheen 3 aineiston alaryhmäanalyysi | Leukemia | VEN+AZA vs. AZA yksin ikä- ja riskiryhmittäin (VIALE-A) |
| [35046058](https://pubmed.ncbi.nlm.nih.gov/35046058/) | 2022 | Kohorttianalyysi | Clin Cancer Res | VEN+AZA IDH1/2-mutatoituneessa AML:ssä |
| [42035228](https://pubmed.ncbi.nlm.nih.gov/42035228/) | 2026 | Vaiheen 2 tutkimus | Am J Hematol | Kladribiini + pieniannoksinen sytarabiini + VEN vuorotellen VEN+AZA:n kanssa, 190 potilasta |
| [40266036](https://pubmed.ncbi.nlm.nih.gov/40266036/) | 2025 | Kliininen tutkimus | Pediatr Blood Cancer | Venetoklaksi yksin tai solunsalpaajien kanssa lasten ja nuorten uusiutuneessa/refraktaarisessa AML:ssä |
| [39303729](https://pubmed.ncbi.nlm.nih.gov/39303729/) | 2024 | Vaiheen 2 tutkimus | Lancet Haematology | Desitabiini + venetoklaksi + ponatinibi Ph-positiivisessa myeloisessa sairaudessa |
| [37925935](https://pubmed.ncbi.nlm.nih.gov/37925935/) | 2023 | Katsaus | Biomed Pharmacother | Venetoklaksi aikuisten AML:ssä |
| [38866760](https://pubmed.ncbi.nlm.nih.gov/38866760/) | 2024 | Katsaus | Cell Death Dis | Venetoklaksihoidon resistenssimekanismit AML:ssä |
| [31203996](https://pubmed.ncbi.nlm.nih.gov/31203996/) | 2019 | Katsaus | Best Pract Res Clin Haematol | Venetoklaksipohjaiset hoidot AML:ssä |
| [28161120](https://pubmed.ncbi.nlm.nih.gov/28161120/) | 2017 | Kohortti | Clin Ther | Venetoklaksin ja posakonatsolin yhteisvaikutuksen hallinta, annoksen säätö |

---

## Tiedot Suomen markkinoilta

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004106 | Venclyxto | venetoclax | Leukemia, Lymphocytic, Chronic, B-Cell | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

## Solunsalpaajaominaisuudet

| Kohta | Sisältö |
|------|------|
| Solunsalpaajaluokitus | Kohdennettu hoito (BCL-2-estäjä, BH3-mimeetti) |
| Luuydinlama-riski | Korkea: neutropenia ja myelosuppressio ovat yleisiä erityisesti AML-yhdistelmähoidoissa |
| Oksettavuusluokitus | Pieni–keskisuuri (lääkeluokan perusteella) |
| Seurantakohteet | Verenkuva erittelylaskennalla, maksa- ja munuaisarvot, elektrolyytit, kasvainhajoamisoireyhtymän (TLS) laboratorioindikaattorit |
| Käsittelysuojaus | Noudatettava syöpälääkkeiden käsittelyohjeita; tarkemmat tiedot valmisteyhteenvedosta |

Valmisteyhteenvedon varoitukset ja varotoimet on tarkistettava. Kirjallisuudessa korostuvat kasvainhajoamisoireyhtymä ja myelosuppressio.

---

<!-- review:begin fi-lsmpc-20261225-venetoclax-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Venclyxto-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004106), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Venclyxto on tarkoitettu käytettäväksi kroonisen lymfaattisen leukemian (KLL) hoitoon aikuispotilailla, jotka eivät ole saaneet aiempaa hoitoa:
> • yhdessä akalabrutinibin kanssa joko yhdistettynä obinututsumabiin tai ilman obinututsumabia
> • yhdessä obinututsumabin kanssa (ks. kohta 5.1)
> • yhdessä ibrutinibin kanssa.

Lähde: [Venclyxto — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/venclyxto-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004106; valmistetiedot päivitetty 10/07/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-venetoclax-1 -->

## Turvallisuushuomiot

- **Lääkeinteraktiot**: Yhteisvaikutuskyselyssä löytyi 100 yhteisvaikutusta. Merkittäviksi (Major) luokiteltuja ovat mm. aprepitantti, deksametasoni, klaritromysiini, eliglustaatti, rolapitantti, fidaksomisiini, kobisistaatti, deferipaperoni ja samarium (153Sm) leksidronaami. Kohtalaisia (Moderate) ovat mm. alvimopaani, loperamidi, simetidiini, mikonatsoli, rifaksimiini ja klotrimatsoli.
- **CYP3A-/atsolivuorovaikutukset**: Kirjallisuuden mukaan vahva CYP3A-estäjä posakonatsoli vaikuttaa venetoklaksin farmakokinetiikkaan, ja annosta on säädettävä (PMID 28161120).
- **Kirjallisuudessa nostetut riskit**: kasvainhajoamisoireyhtymä ja myelosuppressio.

Valmisteyhteenvedon varoitukset ja vasta-aiheet on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat askeleet

**Päätös: Etene suojatoimin (myeloinen leukemia)**

**Perustelu:**
- Myeloisen leukemian tueksi on useita vaiheen 2 ja 3 tutkimuksia (mm. NCT06852222, NCT04708054, NCT05177731) ja laaja kirjallisuus. Näyttö on kuitenkin pääosin yhdistelmähoidoista, ja venetoklaksi on jo hyväksytty AML:ään monissa maissa, joten kyse on vakiintuneesta käytöstä eikä uudesta uudelleenkäytöstä.
- Muiden ennusteiden osalta suositus on: follikulaarinen lymfooma ja CML tutkimuskysymyksinä (L2, ei vaiheen 3 näyttöä), Hodgkinin lymfooma ja metastaattinen kasvain tutkimuskysymyksinä (L3, heikko tai heterogeeninen yhteys), KLL/SLL:n alatyypit sekä Ewingin sarkooma ja pahanlaatuinen spiradenooma odotustilassa (Hold).

**Jatkoa varten tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (Fimean sivustolta); tämä estää turvallisuusseulonnan jatkamisen
- Yksityiskohtaiset vaikutusmekanismitiedot (DrugBank)
- Ratkaisevien AML-tutkimusten (esim. VIALE-A) tulosten tarkistus
- CYP3A-/atsolivuorovaikutusten hallintasuunnitelma, kasvainhajoamisoireyhtymän ja myelosuppression seurantasuunnitelma sekä resistenssimekanismien (MCL-1, TP53, monosyyttinen fenotyyppi) arviointi

<!-- review:begin fi-lic-20261106-venetoclax-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Yksityiskohtaiset vaikutusmekanismitiedot (DrugBank) / Suomen myyntiluvan tilan selvitys: nykyinen myyntilupa on peruutettu, joten saatavuus ja hyväksytyt käyttöaiheet on varmistettava” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-venetoclax-1 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Suomen myyntiluvan tilan selvitys: nykyinen myyntilupa on peruutettu, joten saatavuus ja hyväksytyt käyttöaiheet on varmistettava” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018) |
| 2026-12-25 | Venclyxto-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Venclyxto — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/venclyxto-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

