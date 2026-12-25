---
layout: default
title: Ponatinib
parent: Pelkkä mallin ennuste (L5)
nav_order: 351
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Ponatinib: ennustettu uusi käyttöaihe Ienkasvun fibromatoosi (fibromatosis, gingival) (näytön taso L5). Alkuperäinen käyttöaihe: Myeloinen leukemia ja lymfaattinen leukemia"
monitor_inn: "PONATINIB"
predicted_indications: ["fibromatosis, gingival", "liposarcoma"]
---

# Ponatinib
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **2** kpl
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

## Ponatinibi: Leukemiasta ienkasvun fibromatoosiin
{: .text-alpha }

## Yhteenveto

Ponatinibi on tyrosiinikinaasin estäjä, jota on alun perin käytetty myeloisen ja lymfaattisen leukemian hoitoon.
TxGNN-malli ennustaa sen voivan tehota **ienkasvun fibromatoosiin (fibromatosis, gingival)**, mutta ennusteen tueksi ei ole **yhtään kliinistä tutkimusta eikä julkaisua**.
Toissijainen ennuste, **liposarkooma**, perustuu yhteen prekliiniseen tutkimukseen.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Myeloinen leukemia ja lymfaattinen leukemia |
| Ennustettu uusi käyttöaihe | Ienkasvun fibromatoosi (fibromatosis, gingival) |
| TxGNN-ennusteen pistemäärä | 0,9904 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Ponatinib (epävirallinen käännös): ”Ponatinibi on kinaasin estäjä. Ponatinibi esti in vitro ABL:n ja T315I-mutantin ABL:n tyrosiinikinaasiaktiivisuutta IC 50 -pitoisuuksilla 0,4 nM ja 2,0 nM. Ponatinibi esti in vitro muiden kinaasien aktiivisuutta IC 50 -pitoisuuksilla 0,1 nM–20 nM, mukaan lukien VEGFR-, PDGFR-, FGFR-, EPH-reseptori- ja SRC-kinaasiperheiden jäsenet sekä KIT, RET, TIE2 ja FLT3.” Englanninkielinen alkuteksti: "Ponatinib is a kinase inhibitor. Ponatinib inhibited the in vitro tyrosine kinase activity of ABL and T315I mutant ABL with IC 50 concentrations of 0.4 nM and 2.0 nM, respectively. Ponatinib inhibited the in vitro activity of additional kinases with IC 50 concentrations between 0.1 nM and 20 nM, including members of the VEGFR, PDGFR, FGFR, EPH receptors and SRC families of kinases, and KIT, RET, TIE2, and FLT3." ([DailyMed: Iclusig (ponatinib hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=16d804b6-4957-43ee-b18c-3b36ec37c5ac), versio 2026-08-14; haettu 2026-11-19). Tunnetun tiedon perusteella ponatinibi on monikohteinen tyrosiinikinaasin estäjä (BCR-ABL, FGFR, PDGFR, VEGFR, SRC, KIT). Sen teho leukemiassa on osoitettu, ja mekanistisesti se voisi olla sovellettavissa myös muihin tiloihin, joissa nämä signaalitiet ovat aktiivisia.

Fibroottisiin ja proliferatiivisiin sairauksiin voi liittyä PDGFR- ja FGFR-signalointia, joten yhteys on teoriassa mahdollinen. Yhteys on kuitenkin spekulatiivinen, eikä mikään käytettävissä oleva aineisto tue sitä. Ienkasvun fibromatoosi on harvinainen ja enimmäkseen hyvänlaatuinen tila, joten ponatinibin sydän- ja verisuoni- sekä tromboosiriskit painaisivat todennäköisesti enemmän kuin mahdollinen hyöty.

Toiseksi sijoittuneen ennusteen, liposarkooman, osalta yksi prekliininen kinaasiprofilointitutkimus viittaa siihen, että liposarkoomassa on lääkittävissä olevia kinaasiriippuvuuksia. Mahdollisia ponatinibin kohteita olisivat FGFR ja PDGFR, mutta tämä yhteys pitäisi vahvistaa lukemalla koko artikkeli.

---

## Kliiniset tutkimukset

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia (ei ienkasvun fibromatoosille eikä liposarkoomalle).

---

## Kirjallisuusnäyttö

Ensisijaiselle ennusteelle (ienkasvun fibromatoosi) ei ole saatavilla aiheeseen liittyvää kirjallisuutta.

Toissijaiselle ennusteelle (liposarkooma) on saatavilla yksi julkaisu:

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [29132397](https://pubmed.ncbi.nlm.nih.gov/29132397/) | 2017 | Prekliininen | Journal of hematology & oncology | Kinaasiprofilointi RNAi- ja lääkeseulontamenetelmillä tunnisti liposarkoomasta lääkittävissä olevia kinaasikohteita. Tutkimus ei vahvista ponatinibin tehoa. |

---

## Markkinatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/002695 | Iclusig | ponatinib | Leukemia, Myeloid; Leukemia, Lymphoid | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-ponatinib-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Iclusig-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/002695), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Iclusig on tarkoitettu käytettäväksi monoterapiana aikuispotilaille, joilla on
> • kroonisen vaiheen, akseleraatiovaiheen tai blastivaiheen krooninen myelooinen leukemia (KML) ja jotka ovat resistenttejä dasatinibille tai nilotinibille; tai jotka eivät siedä dasatinibia tai nilotinibia eikä tämän jälkeinen imatinibihoito ole kliinisesti asianmukaista; tai joilla on T315I-mutaatio

Lähde: [Iclusig — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/iclusig-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/002695; valmistetiedot päivitetty 31/07/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-ponatinib-1 -->

## Sytotoksisuus

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Kohdennettu hoito (tyrosiinikinaasin estäjä) |
| Myelosuppressioriski | Tarkemmat tiedot puuttuvat; katso valmisteyhteenvedon varoitukset ja varotoimet |
| Oksentelua aiheuttava vaikutus | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Seurantakohteet | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Käsittelysuojaus | Katso valmisteyhteenvedon varoitukset ja varotoimet |

---

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoituksia ja vasta-aiheita ei ole saatavilla, joten niihin on tutustuttava valmisteyhteenvedosta.

**Lääkeinteraktiot**: aineiston haussa löytyi yhteensä 100 interaktiota, joista alla tärkeimmät (näytetty otos 20 interaktiosta):

- **Merkittävät (Major)**: asetyylisalisyylihappo, klaritromysiini
- **Kohtalaiset (Moderate)**: loperamidi, aprepitantti, deksametasoni, naldemedini, naltreksoni, metronidatsoli, mikonatsoli
- **Lievät (Minor)**: famotidiini, ranitidiini, simetidiini, nitsatidiini, magnesiumoksidi sekä protonipumpun estäjät (omepratsoli, lansopratsoli, pantopratsoli, rabepratsoli, deksilansopratsoli), naloksegoli

Sydän- ja verisuoni- sekä tromboosiriskeistä on huomattava, että ne ovat tässä aineistossa vain asiantuntija-arvio, eivät valmisteyhteenvedosta poimittua tietoa.

---

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu vain korkeaan TxGNN-pistemäärään (0,9904), eikä sen tueksi ole kliinisiä tutkimuksia tai kirjallisuutta (näyttötaso L5).

<!-- review:begin fi-lic-20261106-ponatinib-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ennuste perustuu vain korkeaan TxGNN-pistemäärään (0,9904), eikä sen tueksi ole kliinisiä tutkimuksia tai kirjallisuutta (näyttötaso L5). Lisäksi lääke ei ole tällä hetkellä markkinoilla Suomessa (ainoa myyntilupa peruutettu), ja turvallisuustiedot puuttuvat.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-ponatinib-1 -->

**Eteenpäin siirtymiseksi tarvitaan:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankinta ja läpikäynti (estää nykyisellään turvallisuusseulonnan)
- Yksityiskohtaiset vaikutusmekanismitiedot (MOA)
- Prekliininen validointi ponatinibilla kohdesairauden malleissa (erityisesti liposarkooma) ennen kliinistä harkintaa
- Koko artikkelin (PMID 29132397) läpikäynti ponatinibin kohteiden vahvistamiseksi
- Hyöty–riskiarvio, jossa otetaan huomioon sydän- ja verisuoni- sekä tromboosiriskit suhteessa sairauden vakavuuteen

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi lääke ei ole tällä hetkellä markkinoilla Suomessa (ainoa myyntilupa peruutettu), ja turvallisuustiedot puuttuvat” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Iclusig (EMEA/H/C/002695) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Iclusig (ponatinib hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=16d804b6-4957-43ee-b18c-3b36ec37c5ac) |
| 2026-12-25 | Iclusig-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Iclusig — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/iclusig-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

