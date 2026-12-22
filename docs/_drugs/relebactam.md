---
layout: default
title: Relebactam
parent: Pelkkä mallin ennuste (L5)
nav_order: 372
drugbank_id: DB12377
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Relebactam: ennustettu uusi käyttöaihe Hyperamylasemia (näytön taso L5). Alkuperäinen käyttöaihe: Gramnegatiiviset bakteeri-infektiot"
monitor_inn: "Relebactam"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia"]
---

# Relebactam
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

## Relebaktaami: Gramnegatiivisten bakteeri-infektioiden hoidosta hyperamylasemiaan
{: .text-alpha }

## Yhteenveto

Relebaktaami on beetalaktamaasin estäjä, jota on käytetty yhdessä imipeneemin ja silastatiinin kanssa gramnegatiivisten bakteeri-infektioiden hoitoon.
TxGNN-malli ennustaa sen mahdolliseksi käyttöaiheeksi **hyperamylasemian**, mutta ennusteen tueksi ei ole **yhtään kliinistä tutkimusta eikä julkaisua**. Ennuste perustuu pelkästään mallin laskentaan.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Gramnegatiiviset bakteeri-infektiot |
| Ennustettu uusi käyttöaihe | Hyperamylasemia |
| TxGNN-ennusteen pistemäärä | 0,9922 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste voisi olla perusteltu?

Tämän ennusteen perusteita ei voida tukea käytettävissä olevalla aineistolla. ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Relebactam vaikutusmekanismiksi (epävirallinen käännös): ”Beetalaktamaasi SHV-1:n estäjä; Bakteerin beetalaktamaasi TEM:n estäjä; Beetalaktamaasin estäjä; Karbapeneemiä hydrolysoivan beetalaktamaasi KPC:n estäjä”. Englanninkielinen alkuteksti: "Beta-lactamase SHV-1 inhibitor; Bacterial beta-lactamase TEM inhibitor; Beta-lactamase inhibitor; Carbapenem-hydrolyzing beta-lactamase KPC inhibitor" ([ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605), CC BY-SA 3.0; haettu 2026-11-19). Tunnetun tiedon mukaan relebaktaami on diatsabisyklooktaanityyppinen beetalaktamaasin estäjä, joka estää bakteerien A- ja C-luokan beetalaktamaaseja ja suojaa yhdistelmässä käytettävää beetalaktaamiantibioottia hajoamiselta. Sillä ei tunneta vaikutusta amylaasin säätelyyn eikä haiman tai sylkirauhasten entsyymieritykseen.

Hyperamylasemia on yleensä laboratoriolöydös tai taustalla olevan sairauden (esim. haimatulehdus, munuaisten vajaatoiminta) oire, eikä varsinainen hoidettava kohdesairaus. Erittäin korkea pistemäärä on mallin ennuste, joka johtuu todennäköisesti verkkopohjaisista assosiaatioista.

Samaa pistemäärää ei kannata tulkita sairauskohtaiseksi signaaliksi: ennuste on identtinen myös toiselle kohteelle (polyklonaalinen hyperviskositeettioireyhtymä, 0,9922), mikä viittaa mallin yhteiseen artefaktaan. Kolmas ennuste, synnynnäinen analbuminemia (0,9908), on samoin vailla mekanistista perustetta: beetalaktamaasin estäjä ei voi korjata albumiinin synteesiä koskevaa geenivirhettä.

---

## Kliininen tutkimusnäyttö

Ei tällä hetkellä rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Ei tällä hetkellä aiheeseen liittyvää kirjallisuutta.

<!-- review:begin fi-lic-20261106-relebactam-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Tämä myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-relebactam-1 -->

---

## Tiedot Suomen markkinoilta

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004808 | Recarbrio | imipenem monohydrate; cilastatin sodium; relebactam monohydrate | Gram-Negative Bacterial Infections | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

## Turvallisuusnäkökohdat

Turvallisuustiedot on tarkistettava valmisteyhteenvedosta. Lääkeyhteisvaikutuksia ei löytynyt tätä raporttia varten kootusta aineistosta.

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste on pelkkä mallin tuottama (taso L5), eikä sille ole kliinistä tai kirjallisuusnäyttöä eikä mekanistista selitystä.

<!-- review:begin fi-lic-20261106-relebactam-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ennuste on pelkkä mallin tuottama (taso L5), eikä sille ole kliinistä tai kirjallisuusnäyttöä eikä mekanistista selitystä. Lisäksi Suomessa on vain peruutettu myyntilupa.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-relebactam-2 -->

**Etenemiseksi tarvitaan:**
- Vaikutusmekanismitiedot (MOA) esim. DrugBankista
- Valmisteyhteenvedon varoitukset ja vasta-aiheet Fimean sivustolta (estää turvallisuusseulonnan jatkamisen)
- Mekanistinen perustelu ennustetulle käyttöaiheelle sekä esikliininen tai kirjallisuuteen perustuva näyttö
- Arvio siitä, onko hyperamylasemia ylipäätään sopiva hoitokohde, vai pitäisikö tarkastella taustalla olevia sairauksia

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Tämä myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi Suomessa on vain peruutettu myyntilupa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella (päivitetty 2026-11-20; aiempi versio tallessa lokissa) | [ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

