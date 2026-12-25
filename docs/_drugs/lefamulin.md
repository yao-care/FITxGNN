---
layout: default
title: Lefamulin
parent: Pelkkä mallin ennuste (L5)
nav_order: 255
drugbank_id: DB12825
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "Lefamulin"
predicted_indications: ["leishmaniasis, diffuse cutaneous", "polyclonal hyperviscosity syndrome", "hyperamylasemia"]
description: "Lefamulin: ennustettu uusi käyttöaihe Leishmaniasis, diffuse cutaneous (näytön taso L5). Alkuperäinen käyttöaihe: Pneumonia, Bacterial"
---

# Lefamulin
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

## Lefamulin: Leishmaniasis, diffuse cutaneous
{: .text-alpha }

## Yhden lauseen yhteenveto

Lefamuliini on pleuromutiliiniryhmän antibiootti, jota on käytetty bakteeriperäisen yhteisöhankitun keuhkokuumeen hoitoon.
TxGNN-malli ennustaa sen voivan tehota **diffuusiin iholeishmaniaasiin**, mutta ennusteen tueksi ei ole yhtään kliinistä tutkimusta eikä julkaisua.
Ennuste perustuu siis pelkästään mallilaskentaan (todistetaso **L5**).

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Pneumonia, Bacterial;Community-Acquired Infections |
| Ennustettu uusi käyttöaihe | Leishmaniasis, diffuse cutaneous |
| TxGNN-ennustepistemäärä | 0.9924 |
| Todistetaso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu – tai ei?

Lefamuliini estää bakteerien proteiinisynteesiä sitoutumalla 50S-ribosomialayksikön peptidyylitransferaasikeskukseen. ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Lefamulin vaikutusmekanismiksi (epävirallinen käännös): ”Bakteerin 70S-ribosomin estäjä”. Englanninkielinen alkuteksti: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309), CC BY-SA 3.0; haettu 2026-12-01).

Leishmania on aitotumallinen alkueläin, joten bakteeriribosomiin kohdistuva vaikutus ei suoraan sovi siihen. Mahdollinen teho edellyttäisi vaikutusta loisen mitokondrio- tai muiden soluelinten ribosomeihin. Tämä on spekulatiivista, eikä käytettävissä oleva aineisto tue sitä. Korkea TxGNN-pistemäärä (0,9924) on tietämysgraafiin perustuva ennuste, ei biologinen todiste.

Alkuperäisen ja uuden käyttöaiheen välinen samankaltaisuusarvio on vielä kesken. Molemmat ovat infektioita, mutta taudinaiheuttajat ja hoitokohteet eroavat selvästi.

---

## Kliininen näyttö

Tähän käyttöaiheeseen ei ole tällä hetkellä rekisteröityjä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Aiheesta ei ole tällä hetkellä saatavilla asiaan liittyvää kirjallisuutta.

---

## Tiedot Suomen markkinoilta

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/005048 | Xenleta | lefamulin acetate | Pneumonia, Bacterial; Community-Acquired Infections | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-lefamulin-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Xenleta-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/005048), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Xenleta on tarkoitettu aikuispotilaiden sairaalan ulkopuolella hankitun keuhkokuumeen hoitoon, kun alkuvaiheen hoidoksi yleensä suositeltavien bakteerilääkkeiden käyttämistä pidetään epätarkoituksenmukaisena tai kun ne eivät ole tehonneet (ks. kohta 5.1).
> Käytössä on syytä ottaa huomioon bakteerilääkkeiden asianmukaisesta käytöstä annetut viralliset ohjeet.

Lähde: [Xenleta — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/xenleta-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/005048; valmistetiedot päivitetty 27/05/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-lefamulin-1 -->

## Turvallisuushuomiot

**Lääkkeiden yhteisvaikutukset:** Yhteisvaikutushaku tuotti yhteensä 100 yhteisvaikutusta. Merkittäviksi (Major) luokiteltuja ovat:
- deksametasoni
- klaritromysiini
- dolasetroni

Lisäksi keskivaikeiksi (Moderate) luokiteltuja yhteisvaikutuksia on mm. seuraavien kanssa: famotidiini, rabepratsoli, omepratsoli, hydrokortisoni, pioglitatsoni, loperamidi, aprepitantti, triamsinoloni, betametasoni, budesonidi, simetidiini, saksagliptiini ja dronabinoli.

Muiden turvallisuustietojen osalta tutustu valmisteyhteenvetoon.

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu pelkästään tietämysgraafimalliin, eikä sen tueksi ole kliinisiä tutkimuksia tai julkaisuja. Mekanistinen yhteys on epäuskottava, koska lääkkeen bakteeriribosomikohde ei vastaa eukaryoottista loista.

<!-- review:begin fi-lic-20261106-lefamulin-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Mekanistinen yhteys on epäuskottava, koska lääkkeen bakteeriribosomikohde ei vastaa eukaryoottista loista. / Lääkkeellä on Suomessa vain peruutettu myyntilupa.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-lefamulin-1 -->

**Jatkoon etenemiseksi tarvitaan:**
- Valmisteyhteenvedon varoitus- ja vasta-aihetiedot (Fimea), jotka estävät nykyisellään turvallisuusseulonnan.
- Lääkkeen vaikutusmekanismitiedot (esim. DrugBankista).
- Prekliiniset in vitro -kokeet lefamuliinin vaikutuksesta Leishmania-loisiin.
- Reittien yhteensopivuuden arviointi (ihoon kohdistuva hoito vs. nykyinen lääkemuoto).

---

*Huomio muista ennustetuista käyttöaiheista:* Polyklonaalinen hyperviskositeettisyndrooma ja hyperamylasemia (molemmat pistemäärä 0,9910) sijoittuivat myös tasolle L5 ja suositus on Hold. Uskottavaa mekanistista yhteyttä ei ole havaittu. Hyperamylasemia on laboratoriolöydös, joten sitä tulisi tarkastella pikemmin haittavaikutus- tai seurantakysymyksenä kuin uutena käyttöaiheena.

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lääkkeellä on Suomessa vain peruutettu myyntilupa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Xenleta (EMEA/H/C/005048) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309) |
| 2026-12-25 | Xenleta-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Xenleta — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/xenleta-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

