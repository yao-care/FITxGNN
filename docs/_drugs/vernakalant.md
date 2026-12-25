---
layout: default
title: Vernakalant
parent: Pelkkä mallin ennuste (L5)
nav_order: 467
drugbank_id: DB06217
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "Vernakalant"
predicted_indications: ["stroke disorder", "sick sinus syndrome 2, autosomal dominant", "sarcoglycanopathy", "Wildervanck syndrome", "ABri amyloidosis"]
description: "Vernakalant: ennustettu uusi käyttöaihe Aivohalvaussairaus (stroke disorder) (näytön taso L5). Alkuperäinen käyttöaihe: Atrial Fibrillation"
---

# Vernakalant
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **5** kpl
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

## Vernakalant: Aivohalvaussairaus (stroke disorder)
{: .text-alpha }

## Yhden virkkeen tiivistelmä

Vernakalantti on eteisselektiivinen rytmihäiriölääke, jota on alun perin käytetty vastikään alkaneen eteisvärinän rytmin palauttamiseen sinusrytmiin.
TxGNN-malli ennustaa sen voivan olla tehokas **aivohalvaussairauteen (stroke disorder)**, mutta ennusteen tueksi ei ole yhtään kliinistä tutkimusta, ja löydetty kirjallisuus (**7 julkaisua**) käsittelee vain eteisvärinän hoitoa, ei aivohalvauksen hoitoa tai ehkäisyä.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Atrial Fibrillation |
| Ennustettu uusi käyttöaihe | Aivohalvaussairaus (stroke disorder) |
| TxGNN-ennustepisteet | 0.9983 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Vernakalant vaikutusmekanismiksi (epävirallinen käännös): ”Kir3.1/Kir3.4-salpaaja; jänniteohjatun kaliumkanavan Kv1.5-alayksikön salpaaja; HERG-salpaaja; jänniteohjatun kaliumkanavan Kv4.3-alayksikön salpaaja”. Englanninkielinen alkuteksti: "Kir3.1/Kir3.4 blocker; Voltage-gated potassium channel subunit Kv1.5 blocker; HERG blocker; Voltage-gated potassium channel subunit Kv4.3 blocker" ([ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383), CC BY-SA 3.0; haettu 2026-12-01). Tunnetun tiedon mukaan vernakalantti on eteisselektiivinen rytmihäiriölääke, joka estää eteisvaltaisia kaliumvirtoja (kuten IKur ja IK,ACh) ja salpaa natriumkanavia taajuudesta riippuvaisesti. Sen teho eteisvärinän rytmin palauttamisessa on osoitettu.

Yhteys aivohalvaukseen on epäsuora. Eteisvärinä on merkittävä sydänperäisen aivohalvauksen syy, joten sinusrytmin palauttaminen voisi teoriassa vähentää tromboembolian riskiä. Mikään aineisto ei kuitenkaan osoita, että vernakalantti ehkäisee tai hoitaa aivohalvausta. Rytmin palauttaminen ei myöskään ole osoitettu korvaavan antikoagulaatiota.

Erittäin korkea TxGNN-pisteytys (0,9983) heijastaa todennäköisesti tietämysgraafin eteisvärinä–aivohalvaus-yhteyttä eikä itsenäistä hoitovaikutusta. Lisäksi lääkkeen oma turvallisuusprofiili edellyttää varovaisuutta potilailla, joilla on äskettäinen aivo- tai sydänvaltimotapahtuma.

---

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [27292602](https://pubmed.ncbi.nlm.nih.gov/27292602/) | 2016 | Kohorttitutkimus | Am J Emerg Med | Äskettäin alkaneen eteisvärinän lääkkeellisen rytmin palautuksen turvallisuus ja teho päivystyksessä; tromboembolian ja kuolleisuuden ilmaantuvuus 30 päivän kohdalla |
| [22166900](https://pubmed.ncbi.nlm.nih.gov/22166900/) | 2012 | Katsaus | Lancet | Eteisvärinän hoidon kehitys; uudet oraaliset antikoagulantit ja aivohalvausriskin luokittelu |
| [17371199](https://pubmed.ncbi.nlm.nih.gov/17371199/) | 2007 | Katsaus | Expert Opin Investig Drugs | Vernakalantin (RSD1235) mekanistiset ominaisuudet ja kehitys eteisvärinän akuuttiin konversioon |
| [22576674](https://pubmed.ncbi.nlm.nih.gov/22576674/) | 2012 | Katsaus | Curr Hypertens Rep | Eteisvärinän tutkimukset verenpainepotilailla; dronedaronin ja vernakalantin teho ja turvallisuus |
| [23553811](https://pubmed.ncbi.nlm.nih.gov/23553811/) | 2013 | Katsaus | Pharmacotherapy | Eteisvärinän hoidon ajankohtaiskatsaus |
| [19678722](https://pubmed.ncbi.nlm.nih.gov/19678722/) | 2009 | Katsaus | J Manag Care Pharm | Eteisvärinän lääkehoidon vakiintuneet ja uudet vaihtoehdot |
| [25024989](https://pubmed.ncbi.nlm.nih.gov/25024989/) | 2014 | Katsaus | Heart Lung Vessels | Sydän-, rintakehä- ja verisuonianestesian vuoden 2013 pääteemat, mm. eteisvärinän hoito |

Kaikki julkaisut käsittelevät eteisvärinän hoitoa; yksikään ei osoita vernakalantin vaikutusta aivohalvaukseen.

---

## Markkinatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/001215 | Brinavess | vernakalant hydrochloride | Atrial Fibrillation | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-vernakalant-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Brinavess-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/001215), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Brinavess on tarkoitettu aikuispotilaiden äskettäin alkaneen eteisvärinän nopeaan kääntämiseen sinusrytmiin.
> - Muut kuin leikkauspotilaat: eteisvärinän kesto ≤ 7 vuorokautta

Lähde: [Brinavess — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/brinavess-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/001215; valmistetiedot päivitetty 19/05/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-vernakalant-1 -->

## Turvallisuusnäkökohdat

Turvallisuustiedot on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu lähinnä eteisvärinän ja aivohalvauksen väliseen epäsuoraan yhteyteen tietämysgraafissa. Kliinisiä tutkimuksia ei ole, kirjallisuus ei tue aivohalvausvaikutusta.

<!-- review:begin fi-lic-20261106-vernakalant-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kliinisiä tutkimuksia ei ole, kirjallisuus ei tue aivohalvausvaikutusta, ja ainoa Suomen myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-vernakalant-1 -->

**Eteneminen edellyttää:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkimista (estää turvallisuusseulonnan)
- Vaikutusmekanismitietojen täydentämistä
- Tutkimusnäyttöä, joka osoittaa vernakalantin vaikutuksen aivohalvauksen ehkäisyyn tai hoitoon
- Turvallisuusarviota potilailla, joilla on äskettäinen aivo- tai sydäntapahtuma

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”ja ainoa Suomen myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Brinavess (EMEA/H/C/001215) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383) |
| 2026-12-25 | Brinavess-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Brinavess — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/brinavess-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

