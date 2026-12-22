---
layout: default
title: Avatrombopag Maleate
parent: Pelkkä mallin ennuste (L5)
nav_order: 62
evidence_level: L5
indication_count: 9
drugbank_id: DB11995
monitor_inn: "Avatrombopag"
predicted_indications: ["marcothrombocytopenia with mitral valve insufficiency", "hereditary thrombocytopenia with normal platelets", "transient neonatal thrombocytopenia", "dense granule disease", "amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "lower motor neuron syndrome with late-adult onset", "Mills syndrome", "monomelic amyotrophy"]
last_modified_at: 2026-12-22
description: "Avatrombopag Maleate: ennustettu uusi käyttöaihe Marcothrombocytopenia with mitral valve insufficiency (näytön taso L5). Alkuperäinen käyttöaihe: Thrombocytopenia"
---

# Avatrombopag Maleate
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **9** kpl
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

## Avatrombopag Maleate: Marcothrombocytopenia with mitral valve insufficiency
{: .text-alpha }

## Yhden lauseen yhteenveto

Avatrombopag maleate on trombopoetiini-reseptoriagonisti (TPO-RA), jota käytetään aikuisten verihiutaleperääntymän hoitoon.
TxGNN-malli ei palauttanut tämän lääkkeen ennustettuja uusia indikaatioita nykyisessä Evidence Pack -kokoelmassa, ja kriittiset tietomuodot, kuten vaikutusmekanismi ja turvallisuustiedot, eivät täyttyneet onnistuneesti.
Tätä arviota ei voida saattaa loppuun, kunnes tietoputken puutteet korjataan.

---

## Pikayleiskatsaus

| Aihe | Sisältö |
|------|---------|
| Alkuperäinen indikaatio | Thrombocytopenia |
| Ennustettu uusi indikaatio | Marcothrombocytopenia with mitral valve insufficiency |
| TxGNN-ennusteen pistemäärä | 1.0000 |
| Todistusten taso | Ei arvioitavissa |
| Suomen markkinatilanne | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Lupapäätösten lukumäärä | 0 |
| Suositeltu päätös | **Odota** |

---

## Miksi tämä ennuste on perusteltu?

TxGNN ei palauttanut avatrombopag maleatille ennustettuja indikaatioita tässä Evidence Pack -kokoelmassa. Ilman kohde-indikaatiota mekanistista silta-analyysia ei voida suorittaa.

Vaikutusmekanismin tiedot merkittiin tietojen puutteiksi (vakavuus: Korkea) eikä niitä täytetty huolimatta onnistuneesti kirjatusta DrugBank-kyselystä. Tämä estää arvioinnin, voiko lääkkeen farmakologia uskottavasti laajentua uudelle sairausalueelle.

Julkisesti saatavilla olevien tietojen perusteella avatrombopag maleate kuuluu TPO-reseptoriagonistiluokkaan ja stimuloi verihiutaletuotantoa — mutta ilman TxGNN:n ehdokaslähtöä ei ole lääkkeen uusiokäyttöhypoteesia, jota voitaisiin arvioida tässä vaiheessa.

---

## Suomen markkinatiedot

Avatrombopag maleatia ei tällä hetkellä markkinoida Suomessa. Fimean hyväksyntöjä ei ole rekisteröity (0 lupapäätöstä).

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004722 | Doptelet | avatrombopag maleate | Thrombocytopenia | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

## Turvallisuusnäkökohdat

Katso turvallisuustiedot pakkausselosteesta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Odota**

**Perustelu:**
Evidence Pack -kokoelma on kriittisesti epätäydellinen — TxGNN ei palauttanut ennustettuja indikaatioita, vaikutusmekanismi puuttuu ja turvallisuustiedot (varoitukset, vasta-aiheet, lääkeinteraktiot) ei haettu. Arviointiin ei ole lääkkeen uusiokäyttöhypoteesia.

**Jatkamiseksi tarvitaan seuraavaa:**

- **Suorita TxGNN-ennustusputki uudelleen** avatrombopag maleatille ja varmista, että ehdokasindikaatiot kirjoitetaan kohteeseen `predicted_indications`
- **Hae vaikutusmekanismi (MOA) DrugBankista** — onnistunut kysely kirjattiin (result_count: 1), mutta tiedot ei välitetty Evidence Pack -kokoelmaan; tutkittava jäsentämisvaihetta
- **Varmista alkuperäinen hyväksytty indikaatio** Fimean / EMA:n sääntelytiedostoista lääkkeen uusiokäytön peruslinjan määrittämiseksi
- **Kun yllä mainitut asiat on ratkaistu**, luo Evidence Pack uudelleen (v5+) ja lähetä uudelleen täydelliseen arviointiin

<!-- review:begin fi-lic-20261106-avatrombopag_maleate-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”**Hae vaikutusmekanismi (MOA) DrugBankista** — onnistunut kysely kirjattiin (result_count: 1), mutta tiedot ei välitetty Evidence Pack -kokoelmaan; tutkittava jäsentämisvaihetta / **Jäsennä pakkausseloste** — TFDA pakkausseloste -kysely palautti myös 1 tuloksen (result_count: 1), mutta varoitukset ja vasta-aiheet jäivät tyhjiksi; tarkista PDF-poimimislogiikka” Poistettu: Taiwanin mallipohjasta (TFDA) jäänyt teksti, joka ei koske tätä sivua. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-avatrombopag_maleate-1 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen.

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”**Jäsennä pakkausseloste** — TFDA pakkausseloste -kysely palautti myös 1 tuloksen (result_count: 1), mutta varoitukset ja vasta-aiheet jäivä” | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

