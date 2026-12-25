---
layout: default
title: Raloxifene
parent: Pelkkä mallin ennuste (L5)
nav_order: 362
drugbank_id: DB00481
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Raloxifene: ennustettu uusi käyttöaihe Pohjukaissuolen haavauma (duodenal ulcer) (näytön taso L5). Alkuperäinen käyttöaihe: Postmenopausaalinen osteoporoosi"
monitor_inn: "Raloxifene"
predicted_indications: ["duodenal ulcer (disease)", "hypoalphalipoproteinemia", "duodenal obstruction", "duodenogastric reflux"]
---

# Raloxifene
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **4** kpl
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

## Raloksifeeni: Postmenopausaalisesta osteoporoosista pohjukaissuolen haavaumaan
{: .text-alpha }

## Yhden lauseen yhteenveto

Raloksifeeni on selektiivinen estrogeenireseptorin modulaattori (SERM), jota on käytetty postmenopausaalisen osteoporoosin hoitoon.
TxGNN-malli ennustaa sen voivan olla tehokas **pohjukaissuolen haavaumassa (duodenal ulcer)**,
mutta ennusteen tueksi ei ole tällä hetkellä **yhtään kliinistä tutkimusta eikä julkaisua**. Ennuste perustuu pelkästään malliin.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Postmenopausaalinen osteoporoosi |
| Ennustettu uusi käyttöaihe | Pohjukaissuolen haavauma (duodenal ulcer) |
| TxGNN-ennusteen pistemäärä | 0,9972 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 2/3) |
| Myyntilupien määrä | 3 (voimassa: 2) |
| Suositeltu päätös | Hold (odota) |

Muut ennustetut käyttöaiheet (kaikki näytön tasolla L5 ja suositus Hold):

| Sija | Käyttöaihe | TxGNN-pistemäärä |
|------|------|------|
| 2 | Hypoalfalipoproteinemia (matala HDL) | 0,9965 |
| 3 | Pohjukaissuolen tukos | 0,9964 |
| 4 | Duodenogastrinen refluksi | 0,9959 |

## Miksi ennuste voisi olla perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Raloxifene (epävirallinen käännös): ”Raloksifeeni on estrogeeniagonisti/-antagonisti, jota kutsutaan yleisesti selektiiviseksi estrogeenireseptorin muuntelijaksi (SERM). Raloksifeenin biologiset vaikutukset välittyvät pääosin sitoutumalla estrogeenireseptoreihin. Tämä sitoutuminen johtaa estrogeenisten reittien aktivoitumiseen joissakin kudoksissa (agonismi) ja estrogeenisten reittien salpautumiseen toisissa (antagonismi).” Englanninkielinen alkuteksti: "Raloxifene is an estrogen agonist/antagonist, commonly referred to as a selective estrogen receptor modulator (SERM). The biological actions of raloxifene are largely mediated through binding to estrogen receptors. This binding results in activation of estrogenic pathways in some tissues (agonism) and blockade of estrogenic pathways in others (antagonism)." ([DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9), versio 2026-02-11; haettu 2026-11-19). Tiedossa on, että raloksifeeni on SERM-lääke, joka sitoutuu estrogeenireseptoreihin alfa (ESR1) ja beeta (ESR2) sekä GPER-reseptoriin. Sen teho postmenopausaalisessa osteoporoosissa on osoitettu.

Pohjukaissuolen haavauman patofysiologiaan (H. pylori -infektio, mahahapon eritys, tulehduskipulääkkeiden aiheuttama vaurio) ei tämän aineiston perusteella ole osoitettavissa mekanistista yhteyttä raloksifeeniin. Korkea pistemäärä (0,9972) on pelkkä mallin tuottama ennuste, eikä alkuperäisen ja uuden käyttöaiheen välistä samankaltaisuutta ole vielä arvioitu.

Muiden ennusteiden osalta: raloksifeeni muuttaa lipidiarvoja (laskee LDL-kolesterolia ja kokonaiskolesterolia), joten vaikutus lipoproteiinien aineenvaihduntaan on biologisesti mahdollinen. Raloksifeeni kuitenkin vaikuttaa HDL-kolesteroliin yleensä vain vähän. Pohjukaissuolen tukos on pääosin rakenteellinen tai mekaaninen tila, johon SERM-lääkkeellä ei ole uskottavaa vaikutusta. Duodenogastrinen refluksi on liikkuvuus- ja pylorustoiminnan häiriö, johon raloksifeenilla ei ole tunnettua vaikutusta. Korkeat pistemäärät heijastavat todennäköisesti läheisyyttä tietämysgraafissa, ei todellista hoitopotentiaalia.

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000184 | Evista | raloxifene hydrochloride | Osteoporosis, Postmenopausal | Voimassa |
| EMEA/H/C/001075 | Raloxifene Teva | raloxifene hydrochloride | Osteoporosis, Postmenopausal | Voimassa |
| EMEA/H/C/000185 | Optruma | raloxifene hydrochloride | Osteoporosis, Postmenopausal | Peruttu |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-raloxifene-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Evista-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000184), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Evista -hoidon aihe on osteoporoosin hoito ja ehkäisy vaihdevuodet ohittaneilla naisilla. Evista -hoito vähentää merkittävästi nikamamurtumien ilmaantuvuutta, mutta ei lonkkamurtumien ilmaantuvuutta.

Lähde: [Evista — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/evista-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000184; valmistetiedot päivitetty 01/04/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-raloxifene-1 -->

## Turvallisuusnäkökohdat

Pakkausselosteen varoitus- ja vasta-aihetietoja ei ole tällä hetkellä saatavilla, joten niihin on tutustuttava valmisteyhteenvedosta.

**Tietämysgraafin (PrimeKG) vasta-aihesuhteet** (eivät perustu valmisteyhteenvetoon):
- Verisuoni- ja tromboosiriskit: tromboflebiitti, keuhkoembolia, trombofilia, antifosfolipidisyndrooma, aivoinfarkti, aivohalvaus, ohimenevä aivoverenkiertohäiriö (TIA), aivoverenkiertohäiriöt, vertebrobasilaarinen vajaatoiminta, verkkokalvon valtimotukos, sepelvaltimotauti
- Sydän ja verenpaine: korkea verenpaine, eteisvärinä
- Maksa ja sappi: maksasairaus, sappirakon sairaus
- Muut: hypertriglyseridemia, munuaisten vajaatoiminta

**Lääkevuorovaikutukset ja kohdeproteiinit** (farmakologiatiedot, 4 kpl): raloksifeeni sitoutuu GPER-reseptoriin, estrogeenireseptoreihin alfa ja beeta sekä aldehydioksidaasi 1:een (AOX1). Kliinisesti merkittäviä vuorovaikutustasoja ei ole määritetty.

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennusteen tueksi ei ole kliinisiä tutkimuksia eikä kirjallisuutta (näytön taso L5), eikä mekanistista yhteyttä pohjukaissuolen haavaumaan ole osoitettu.
- Tietämysgraafin mukaan vasta-aiheita on runsaasti.

<!-- review:begin fi-lic-20261106-raloxifene-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Suomessa kaikki myyntiluvat on peruutettu, ja tietämysgraafin mukaan vasta-aiheita on runsaasti.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-raloxifene-1 -->

**Eteneminen edellyttää seuraavaa:**
- Vaikutusmekanismitiedot (MOA), esimerkiksi DrugBankista
- Valmisteyhteenvedon varoitukset ja vasta-aiheet Fimean sivustolta
- Prekliininen tai mekanistinen näyttö raloksifeenin vaikutuksesta pohjukaissuolen haavaumaan
- Systemaattinen kirjallisuushaku ja kliinisten tutkimusten rekisterihaku
- Alkuperäisen ja uuden käyttöaiheen samankaltaisuuden sekä antoreittien yhteensopivuuden arviointi
- Selvitys siitä, onko lääkkeen saatavuus Suomessa mahdollista

<!-- review:begin fi-lic-20261106-raloxifene-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Selvitys siitä, onko lääkkeen saatavuus Suomessa mahdollista, kun voimassa olevia myyntilupia ei ole” Poistettu: ilmoitettu myyntilupien määrä tai tila ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-raloxifene-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Suomessa kaikki myyntiluvat on peruutettu, ja t” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”kun voimassa olevia myyntilupia ei ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 2 myyntilupaa (Evista (EMEA/H/C/000184), Raloxifene Teva (EMEA/H/C/001075)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9) |
| 2026-12-25 | Evista-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Evista — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/evista-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

