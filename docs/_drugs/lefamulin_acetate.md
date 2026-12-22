---
layout: default
title: Lefamulin Acetate
parent: Pelkkä mallin ennuste (L5)
nav_order: 298
evidence_level: L5
indication_count: 3
drugbank_id: DB12825
monitor_inn: "Lefamulin"
predicted_indications: ["leishmaniasis, diffuse cutaneous", "polyclonal hyperviscosity syndrome", "hyperamylasemia"]
last_modified_at: 2026-12-22
description: "Lefamulin Acetate: ennustettu uusi käyttöaihe Leishmaniasis, diffuse cutaneous (näytön taso L5). Alkuperäinen käyttöaihe: Pneumonia, Bacterial"
---

# Lefamulin Acetate
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **3** kpl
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

## Lefamulin Acetate: Leishmaniasis, diffuse cutaneous
{: .text-alpha }

## Yhden lauseen yhteenveto

Lefamulin asetaatti on lääke, jolla ei ole löytynyt aktiivista Taiwanin markkinavaltuutusta tässä aineistossa.
TxGNN-malli ei palauttanut **yhtään ennustettua uutta indikaatiota** tälle yhdisteelle nykyisessä putkilinjan ajossa,
ja kriittinen tieto, mukaan lukien alkuperäinen indikaatio, toimintamekanismi ja turvallisuusprofiili, puuttuvat kokonaan — mikä tekee täydellisen uudelleenosittamisen arvioinnin mahdottomaksi tässä vaiheessa.

---

## Nopea yleiskatsaus

| Kohde | Sisältö |
|-------|---------|
| Alkuperäinen indikaatio | Pneumonia, Bacterial;Community-Acquired Infections |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Ennustettu uusi indikaatio | Leishmaniasis, diffuse cutaneous |
| TxGNN-ennustepisteet | 0.9924 |
| Näyttötaso | L5 — Vain mallin ennuste (ennusteita ei luotu) |
| Taiwanin markkinatila | ✗ Ei markkinoilla |
| Hyväksyntöjen lukumäärä | 0 |
| Suositeltu päätös | **Odota** |

---

## Miksi tämä ennuste on järkevä?

Lefamulin asetaatille ei palautettu TxGNN-ennusteita tässä putkilinjan ajossa. Ilman ennustettua indikaatiota mekanistisen perustelun analyysiä ei voida rakentaa.

ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Lefamulin Acetate vaikutusmekanismiksi (epävirallinen käännös): ”Bakteerin 70S-ribosomin estäjä”. Englanninkielinen alkuteksti: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309), CC BY-SA 3.0; haettu 2026-12-21). Ilman tietoa siitä, miten tämä lääke toimii molekyylitasolla, ei ole mahdollista luoda uskottavaa biologista yhteyttä minkään alkuperäisen ja uuden indikaation välille.

Tämän osan avaamiseksi seuraavat tiedot on haettava ensin: DrugBank MOA -merkintä, alkuperäisen hyväksytyn indikaation teksti (TFDA:n pakkausselosteesta tai maailmanlaajuisista sääntelykannoista) ja TxGNN-putkilinjan uudelleenjuoksu sen jälkeen, kun lääkkeen graafin solmukuvaus on vahvistettu oikeaksi.

---

## Kliinisen tutkimuksen näyttö

Tällä hetkellä ei ole rekisteröityjä asiaan liittyviä kliinisiä tutkimuksia (ei ennustettua indikaatiota saatavilla kyselyä varten).

---

## Kirjallisuuden näyttö

Tällä hetkellä kirjallisuutta ei ole saatavilla (ei ennustettua indikaatiota saatavilla kyselyä varten).

---

## Taiwanin markkinatiedot

Hyväksyntöjä ei löytynyt. Lefamulin asetaatilla on **0** aktiivista lisenssiä Taiwanin TFDA-tietokannassa (2026-04-20).

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/005048 | Xenleta | lefamulin acetate | Pneumonia, Bacterial; Community-Acquired Infections | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

## Turvallisuusnäkökulmat

Katso turvallisuustiedot pakkausselosteesta. Kaikki turvallisuuskentät (tärkeimmät varoitukset, vasta-aiheet, lääkkeiden väliset vuorovaikutukset) eivät palauttaneet käyttökelpoista tietoa tässä putkilinjan ajossa.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Odota**

**Perustelut:**
Nykyinen Evidence Pack ei sisällä TxGNN-ennustettuja indikaatioita, ei alkuperäisen indikaation tekstiä, ei MOA:ta ja ei turvallisuustietoja — yhtään arvioideltavissa olevaa perustaa uudelleenosittamisen suositukselle ei ole tässä vaiheessa.

**Jatkamiseksi tarvitaan seuraava:**

- **[Blocking — DG001]** Nouda TFDA:n pakkausseloste (仿單) hyväksytyn indikaation tekstin, tärkeimpien varoitusten ja vasta-aiheisten poimimiseksi; TFDA:n virallisella verkkosivustolla on vahvistettu tulos (kysely 4 onnistui, 1 tulos — PDF on jäsennettävä)
- **[High — DG002]** Kysy DrugBank API:sta saadaksesi toimintamekanismin; kysely 3 onnistui 1 tuloksella — nämä tiedot on poimittava ja täydennettävä
- **[Pipeline]** Vahvista, että Lefamulin asetaatilla on kelvollinen solmun mappaus TxGNN-tietokaaviosssa; tyhjä `predicted_indications`-taulukko ehdottaa, että yhdiste ei ehkä ole kartoitettu tai pisteytetty — vahvista solmun tunnus ja käynnistä ennuste uudelleen
- **[Regulatory]** Tarkista kansainvälinen sääntelystatus (FDA, EMA) alkuperäisen indikaation määrittämiseksi, jos TFDA-tiedot pysyvät harvakseltaan

Kun yllä olevat puutteet on ratkaistu, luodaan Evidence Pack uudelleen ja arvioidaan uudelleen.

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera); mallin ennusteita, näytön tasoja ja johtopäätöksiä ei kirjoitettu uudelleen.

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-12-21 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309) |
| 2026-12-21 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

