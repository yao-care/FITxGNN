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
description: "Lefamulin Acetate: ennustettu uusi käyttöaihe Diffuusi ihon leishmaniaasi (leishmaniasis, diffuse cutaneous) (näytön taso L5). Alkuperäinen käyttöaihe: Pneumonia, Bacterial"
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

## Lefamulin Acetate: Diffuusi ihon leishmaniaasi (leishmaniasis, diffuse cutaneous)
{: .text-alpha }

## Yhden lauseen yhteenveto

Lefamuliini on pleuromutiliiniryhmän antibiootti, joka estää bakteerien proteiinisynteesiä. TxGNN-malli ennustaa sen mahdolliseksi lääkkeeksi indikaatioon **diffuusi ihon leishmaniaasi (leishmaniasis, diffuse cutaneous)**. Ennusteen tueksi ei tässä raportissa käytetyssä aineistossa ole yhtään kliinistä tutkimusta eikä julkaisua, joten näyttö perustuu pelkästään mallin ennusteeseen.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Pneumonia, Bacterial;Community-Acquired Infections |
| Ennustettu uusi käyttöaihe | Diffuusi ihon leishmaniaasi (leishmaniasis, diffuse cutaneous) |
| TxGNN-ennustepistemäärä | 0.9924 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

## Miksi ennuste voisi olla perusteltu?

Lefamuliini on pleuromutiliiniantibiootti. Se sitoutuu bakteeriribosomin 50S-alayksikön peptidyylitransferaasikeskukseen ja estää näin proteiinisynteesiä. ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Lefamulin Acetate vaikutusmekanismiksi (epävirallinen käännös): ”Bakteerin 70S-ribosomin estäjä”. Englanninkielinen alkuteksti: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309), CC BY-SA 3.0; haettu 2026-12-22).

Leishmania on alkueläinloinen (eukaryootti), joten suora antibakteerinen vaikutus ei ole ilmeinen sopivuus. Spekulatiivinen yhteys voisi liittyä loisen mitokondrioiden tai kinetoplastin ribosomeihin, mutta tästä ei ole tukevaa dataa. Korkea pistemäärä on pelkkä laskennallinen ennuste, jota mikään tutkimus tai julkaisu ei tue.

Samalla mallin ennusteissa on myös muita kohteita (polyklonaalinen hyperviskositeettioireyhtymä ja hyperamylasemia), joille mekanistinen yhteys on vielä heikompi. Tämä viittaa siihen, että mallin signaali ei yksinään riitä perustelemaan käyttöä.

## Kliininen tutkimusnäyttö

Tästä käyttöaiheesta ei ole tällä hetkellä rekisteröityjä kliinisiä tutkimuksia.

## Kirjallisuusnäyttö

Aiheesta ei ole tällä hetkellä saatavilla kirjallisuutta.

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/005048 | Xenleta | lefamulin acetate | Pneumonia, Bacterial; Community-Acquired Infections | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

## Turvallisuushuomioita

Turvallisuustiedot on tarkistettava valmisteyhteenvedosta. Lääkkeiden yhteisvaikutuksista ei löytynyt tietoja tässä käytetystä aineistosta.

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold (odota)**

**Perustelut:**
Ennuste perustuu yksinomaan TxGNN-mallin pistemäärään (0,9924) ilman kliinisiä tutkimuksia, julkaisuja tai selkeää mekanistista yhteyttä. Lefamuliinin antibakteerinen vaikutustapa ei sovi suoraan alkueläinloiseen.

**Etenemiseksi tarvitaan:**
- Lefamuliinin vaikutusmekanismin tarkka kuvaus ja arvio mahdollisesta vaikutuksesta Leishmania-loiseen
- In vitro- ja prekliiniset kokeet lefamuliinin tehosta Leishmania-lajeja vastaan
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden läpikäynti
- Reittien ja lääkemuodon soveltuvuuden arviointi ihoinfektiolle

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera); mallin ennusteita, näytön tasoja ja johtopäätöksiä ei kirjoitettu uudelleen.

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-12-21 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309) |
| 2026-12-21 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309) |
| 2026-12-22 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309) |
| 2026-12-22 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

