---
layout: default
title: Plerixafor
parent: Pelkkä mallin ennuste (L5)
nav_order: 349
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "PLERIXAFOR"
predicted_indications: ["CMM7", "pediatric leptomeningeal melanoma", "epithelioid cell uveal melanoma", "bronchitis", "vulvar melanoma (disease)", "myeloid leukemia"]
description: "Plerixafor: ennustettu uusi käyttöaihe CMM7 (näytön taso L5). Alkuperäinen käyttöaihe: Multiple Myeloma"
---

# Plerixafor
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

## Plerixafor: CMM7
{: .text-alpha }

## Yhden virkkeen yhteenveto

Pleriksafori on CXCR4-reseptorin salpaaja, jota on alun perin käytetty verta muodostavien kantasolujen mobilisointiin multippelia myeloomaa ja lymfoomaa sairastavien potilaiden kantasolusiirtoa varten.
TxGNN-malli ennustaa sen voivan olla hyödyllinen **indolentissa plasmasolumyeloomassa**, mutta tästä käyttöaiheesta ei ole yhtään kliinistä tutkimusta eikä julkaisua.
Vahvin tutkimusnäyttö koskee toista ennustettua käyttöaihetta, **myeloidileukemiaa** (24 kliinistä tutkimusta ja 20 julkaisua).

> **Huomio:** Raportin pääkohteena on ensimmäinen ennuste (indolentti plasmasolumyelooma). Myeloidileukemia käsitellään erikseen kohdassa "Muut ennustetut käyttöaiheet", koska siitä on selvästi eniten näyttöä.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Multiple Myeloma;Hematopoietic Stem Cell Transplantation;Lymphoma; Multiple Myeloma;Hematopoietic Stem Cell Transplantation |
| Ennustettu uusi käyttöaihe | CMM7 |
| TxGNN-ennustepistemäärä | 0.9934 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 2/2) |
| Myyntilupien määrä | 2 (voimassa: 2) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on järkevä?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Plerixafor (epävirallinen käännös): ”Pleriksafori on CXCR4-kemokiinireseptorin estäjä ja estää sen spesifisen ligandin, stroomasoluperäisen tekijä-1α:n (SDF-1α), sitoutumisen. SDF-1α:lla ja CXCR4:llä tiedetään olevan merkitystä ihmisen hematopoieettisten kantasolujen (HSC) kulkeutumisessa ja hakeutumisessa luuydintilaan.” Englanninkielinen alkuteksti: "Plerixafor is an inhibitor of the CXCR4 chemokine receptor and blocks binding of its cognate ligand, stromal cell-derived factor-1α (SDF-1α). SDF-1α and CXCR4 are recognized to play a role in the trafficking and homing of human hematopoietic stem cells (HSCs) to the marrow compartment." ([DailyMed: Mozobil (plerixafor) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ed08d2b-5051-46b2-aa37-1d6275bf9003), versio 2025-09-22; haettu 2026-11-19). Tunnetun tiedon perusteella pleriksafori salpaa CXCR4-reseptorin (ja sitoutuu myös ACKR3-reseptoriin) ja häiritsee siten CXCL12–CXCR4-akselia, joka pitää kantasolut luuytimessä. Tämän vuoksi lääkettä käytetään kantasolujen mobilisointiin myeloomapotilailla G-CSF:n rinnalla.

Ennusteen korkea pistemäärä kuvastaa läheisyyttä jo hyväksyttyyn myeloomakäyttöön. CXCR4/CXCL12-akseli voi olla merkityksellinen myös plasmasolubiologiassa. On kuitenkin tärkeää huomata, että nykyinen käyttö on tukihoitoa (kantasolujen keräys), kun taas indolentin sairauden hoito edellyttäisi sairautta muokkaavaa vaikutusta. Näyttöä tästä ei ole.

---

## Kliiniset tutkimukset

Indolentille plasmasolumyeloomalle ei ole rekisteröityjä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Indolentille plasmasolumyeloomalle ei ole saatavilla aiheeseen liittyvää kirjallisuutta.

---

## Muut ennustetut käyttöaiheet

Muut ennusteet ovat laskennallisia, ja niistä ei ole tutkimusnäyttöä:

| Käyttöaihe | TxGNN-pistemäärä | Näytön taso | Huomio |
|------|------|------|------|
| Myeloidileukemia | 0,9902 | L2 | Katso alla |
| CMM7 | 0,9934 | L5 | Tautientiteetti epäselvä; heikko teoreettinen yhteys melanoomaan |
| Lasten leptomeningeaalinen melanooma | 0,9930 | L5 | Pleriksaforin pääsy keskushermostoon rajallinen |
| Epiteloidisoluinen uveamelanooma | 0,9927 | L5 | Vain teoreettinen CXCR4-perustelu |
| Keuhkoputkentulehdus | 0,9922 | L5 | Ei selvää mekanistista perustetta; todennäköisesti graafin artefakti |
| Vulvan melanooma | 0,9917 | L5 | Heikko teoreettinen yhteys |

### Myeloidileukemia (näytön taso L2)

AML-solut pysyvät luuytimen suojaavassa kasvuympäristössä CXCR4/CXCL12-signaloinnin avulla. Pleriksafori salpaa tämän vuorovaikutuksen, mobilisoi leukemiasolut verenkiertoon ja voi herkistää ne solunsalpaajille (esim. sytarabiini, antrasykliinit).

**Keskeiset kliiniset tutkimukset** (valikoitu, enintään 10):

| Tutkimusnumero | Vaihe | Tila | Osallistujia | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT00512252](https://clinicaltrials.gov/study/NCT00512252) | Vaihe 1/2 | Päättynyt | 52 | Pleriksafori + MEC-solunsalpaajat uusiutuneessa tai hoitoresistentissä AML:ssa |
| [NCT00906945](https://clinicaltrials.gov/study/NCT00906945) | Vaihe 1/2 | Päättynyt | 39 | Pleriksafori + G-CSF kemoherkistäjänä uusiutuneessa tai hoitoresistentissä AML:ssa |
| [NCT00990054](https://clinicaltrials.gov/study/NCT00990054) | Vaihe 1 | Päättynyt | 36 | Annoksen korotus yhdessä sytarabiinin ja daunorubisiinin kanssa vastadiagnosoidussa AML:ssa |
| [NCT01319864](https://clinicaltrials.gov/study/NCT01319864) | Vaihe 1 | Päättynyt | 20 | Kemoherkistäjä lasten uusiutuneessa akuutissa leukemiassa ja MDS:ssä |
| [NCT02605460](https://clinicaltrials.gov/study/NCT02605460) | Vaihe 2 | Tila tuntematon | 20 | CXCR4-salpaajalla tehtävä kemoherkistys ennen kantasolusiirtoa |
| [NCT01160354](https://clinicaltrials.gov/study/NCT01160354) | Vaihe 1/2 | Keskeytetty | 22 | Pleriksafori + klofarabiini iäkkäillä AML-potilailla; tutkimus suljettiin ennenaikaisesti |
| [NCT00822770](https://clinicaltrials.gov/study/NCT00822770) | Vaihe 1/2 | Päättynyt | 47 | G-CSF + pleriksafori busulfaanin ja fludarabiinin kanssa allogeenisessa siirrossa |
| [NCT01455025](https://clinicaltrials.gov/study/NCT01455025) | Vaihe 1 | Keskeytetty | 11 | Annoksen korotus induktio- ja konsolidaatiohoidon yhteydessä; vain 11 potilasta |
| [NCT01141543](https://clinicaltrials.gov/study/NCT01141543) | Ei vaihetta | Päättynyt | 12 | Leukemiasolujen mobilisointi myeloablatiivisessa valmisteluhoidossa |
| [NCT01352650](https://clinicaltrials.gov/study/NCT01352650) | Vaihe 1 | Päättynyt | 71 | Desitabiini + pleriksafori vähintään 60-vuotiailla AML-potilailla |

**Keskeinen kirjallisuus:**

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [32877869](https://pubmed.ncbi.nlm.nih.gov/32877869/) | 2020 | Systemaattinen katsaus | Leukemia Research | Pleriksafori yhdessä solunsalpaajahoidon ja/tai kantasolusiirron kanssa akuutissa leukemiassa |
| [39261603](https://pubmed.ncbi.nlm.nih.gov/39261603/) | 2024 | Katsaus | Leukemia | CXCR4 hoitokohteena AML:ssa |
| [22308295](https://pubmed.ncbi.nlm.nih.gov/22308295/) | 2012 | Vaihe 1/2 -tutkimus | Blood | Kemoherkistys pleriksaforilla 52 potilaalla, joilla uusiutunut tai hoitoresistentti AML |
| [29392425](https://pubmed.ncbi.nlm.nih.gov/29392425/) | 2018 | Vaihe 1/2 -tutkimus | Annals of Hematology | PLERIFLAG-hoito ensimmäisessä varhaisessa relapsissa tai hoitoresistentissä AML:ssa |
| [29724902](https://pubmed.ncbi.nlm.nih.gov/29724902/) | 2018 | Vaihe 1 -tutkimus | Haematologica | Desitabiini + pleriksafori iäkkäillä, vastadiagnosoiduilla AML-potilailla |
| [32697348](https://pubmed.ncbi.nlm.nih.gov/32697348/) | 2020 | Vaihe 1 -tutkimus | American Journal of Hematology | Sorafenibi + G-CSF + pleriksafori FLT3-ITD-mutatoidussa AML:ssa |
| [30654137](https://pubmed.ncbi.nlm.nih.gov/30654137/) | 2019 | Vaihe 1 -tutkimus | Biol Blood Marrow Transplant | Leukemiasolujen mobilisointi myeloablatiivisessa valmisteluhoidossa: turvallisuus ja siedettävyys |
| [33644841](https://pubmed.ncbi.nlm.nih.gov/33644841/) | 2021 | Vaihe 1 -tutkimus | Int J Hematol | Pleriksafori TBI-pohjaisen valmisteluhoidon kanssa |
| [32079173](https://pubmed.ncbi.nlm.nih.gov/32079173/) | 2020 | Katsaus | Biology | CXCR4-salpaajat kantasolujen mobilisoijina ja hoitoherkistäjinä AML:ssa ja glioblastoomassa |
| [28916148](https://pubmed.ncbi.nlm.nih.gov/28916148/) | 2017 | Katsaus | Methods | Kemokiinireseptorikohdennettu kuvantaminen ja hoito |

Myeloidileukemian osalta ei ole esitetty vaiheen 3 satunnaistettua tutkimusta, joten hyöty tavanomaiseen solunsalpaajahoitoon verrattuna on edelleen osoittamatta.

<!-- review:begin fi-lic-20261106-plerixafor-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Molemmat myyntiluvat on peruutettu, eikä voimassa olevia valmisteita ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-plerixafor-1 -->

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/001030 | Mozobil | Plerixafor | Multiple Myeloma; Hematopoietic Stem Cell Transplantation; Lymphoma | Voimassa |
| EMEA/H/C/005943 | Plerixafor Accord | Plerixafor | Multiple Myeloma; Hematopoietic Stem Cell Transplantation | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-plerixafor-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Mozobil-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/001030), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Aikuispotilaat
> Mozobil on tarkoitettu annettavaksi yhdessä granulosyyttikasvutekijän (G-CSF) kanssa hematopoieettisten kantasolujen mobilisoimiseksi ääreisverenkiertoon verenottoa ja sen jälkeistä autologista kantasolujensiirtoa varten aikuispotilaille, joilla on lymfooma tai multippeli myelooma ja joiden kantasolut mobilisoituvat huonosti (ks. kohta 4.2).

Lähde: [Mozobil — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/mozobil-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/001030; valmistetiedot päivitetty 31/07/2024; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-plerixafor-1 -->

## Sytotoksisuus

Pleriksafori ei ole varsinainen solunsalpaaja, vaan CXCR4-salpaaja ja kantasolujen mobilisoija, joten tämä osio jätetään pois. Kun lääkettä käytetään yhdistelmänä solunsalpaajien kanssa (esim. AML:ssa), on noudatettava kyseisten solunsalpaajien käsittely- ja seurantaohjeita.

---

## Turvallisuusnäkökohdat

Tietämysgraafiin (PrimeKG) perustuvat lääke–tauti-vasta-aiheet (ei valmisteyhteenvedon teksti):
- Trombosytopenia
- Munuaisten vajaatoiminta
- Leukemia

Huomaa, että leukemia esiintyy graafin vasta-aiheissa, vaikka sitä tutkitaan mahdollisena käyttöaiheena. Tämä on selvitettävä ennen jatkoa. Pleriksafori mobilisoi myös leukemiasoluja verenkiertoon, mikä on huomioitava turvallisuusarvioinnissa.

Lääkkeen vuorovaikutukset perustuvat farmakologiaan: pleriksafori sitoutuu CXCR4- ja ACKR3-reseptoreihin. Lääkkeiden välisiä yhteisvaikutuksia ei ole kirjattu.

Muilta osin turvallisuustiedot on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelu:**
- Indolentille plasmasolumyeloomalle ennuste perustuu vain laskennalliseen malliin (L5), eikä tutkimuksia tai julkaisuja ole. Nykyinen käyttö on tukihoitoa, ei taudin hoitoa.
- Myeloidileukemiassa on useita vaiheen 1 ja 1/2 tutkimuksia (L2), joten sitä kannattaa tarkastella erillisenä tutkimuskysymyksenä, ei valmiina käyttöaiheena.

<!-- review:begin fi-lic-20261106-plerixafor-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Nykyinen käyttö on tukihoitoa, ei taudin hoitoa. Lisäksi kaikki Suomen myyntiluvat on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-plerixafor-2 -->

**Jatkoa varten tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (Fimea) sekä vaikutusmekanismin tiedot (DrugBank)
- Indolentin plasmasolumyeloomaan liittyvän kirjallisuuden ja prekliinisen näytön kartoitus
- Vaiheen 2/3 satunnaistettu tutkimus myeloidileukemiassa, jos tätä suuntaa halutaan edistää
- Selvitys graafin leukemia-vasta-aiheesta ja leukemiasolujen mobilisaation turvallisuusvaikutuksista

<!-- review:begin fi-lic-20261106-plerixafor-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Selvitys graafin leukemia-vasta-aiheesta ja leukemiasolujen mobilisaation turvallisuusvaikutuksista / Selvitys myyntilupien peruutuksen syistä ja valmisteen saatavuudesta Suomessa” Poistettu: väite oli ristiriidassa myyntilupatietojen kanssa (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-plerixafor-3 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Molemmat myyntiluvat on peruutettu, eikä voimassa olevia valmisteita ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi kaikki Suomen myyntiluvat on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Selvitys myyntilupien peruutuksen syistä ja valmisteen saatavuudesta Suomessa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Mozobil (plerixafor) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ed08d2b-5051-46b2-aa37-1d6275bf9003) |
| 2026-12-25 | Mozobil-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Mozobil — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/mozobil-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

