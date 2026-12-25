---
layout: default
title: Vonicog Alfa
parent: Pelkkä mallin ennuste (L5)
nav_order: 473
evidence_level: L5
indication_count: 8
monitor_inn: "VONICOG ALFA"
predicted_indications: ["primary release disorder of platelets", "Glanzmann thrombasthenia", "hemophilia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency"]
last_modified_at: 2026-12-25
description: "Vonicog Alfa: ennustettu uusi käyttöaihe Primaarinen verihiutaleiden vapautumishäiriö (primary release disorder of platelets) (näytön taso L5). Alkuperäinen käyttöaihe: von Willebrand Diseases"
---

# Vonicog Alfa
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **8** kpl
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

## Vonicog Alfa: Primaarinen verihiutaleiden vapautumishäiriö (primary release disorder of platelets)
{: .text-alpha }

## Yhteenveto

Vonicog alfa on yhdistelmä-DNA-tekniikalla valmistettu von Willebrand -tekijä (rVWF), jota käytetään von Willebrandin taudin hoitoon.
TxGNN-malli ennustaa sen mahdolliseksi käyttöaiheeksi **primaarisen verihiutaleiden vapautumishäiriön**, mutta ennustetta tukevia **kliinisiä tutkimuksia on 0** ja **julkaisuja on 0**. Ennuste perustuu pelkästään malliin.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | von Willebrand Diseases |
| Ennustettu uusi käyttöaihe | Primaarinen verihiutaleiden vapautumishäiriö (primary release disorder of platelets) |
| TxGNN-ennustepisteet | 0,9998 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odotetaan) |

## Miksi ennuste on (tai ei ole) perusteltu?

ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Vonicog Alfa vaikutusmekanismiksi (epävirallinen käännös): ”von Willebrandin tekijä, eksogeeninen proteiini”. Englanninkielinen alkuteksti: "von Willebrand factor exogenous protein" ([ChEMBL CHEMBL2107873 (vonicog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107873), CC BY-SA 3.0; haettu 2026-11-19). Tunnetun tiedon perusteella vonicog alfa on rekombinantti von Willebrand -tekijä, joka välittää verihiutaleiden tarttumista ja kasautumista verisuonivauriokohdassa ja toimii tekijä VIII:n kantajana.

Verihiutaleiden vapautumishäiriössä verihiutaleiden omien rakeiden sisällön vapautuminen on sisäisesti häiriintynyt. Ulkoisesti annettu VWF ei oletettavasti korjaa tätä vikaa, joten mekanistinen yhteys on heikko. Ennuste perustuu vain mallin laskemaan pisteeseen, eikä sitä tue yksikään tutkimus.

## Muut mallin ennustamat käyttöaiheet

Seuraavista ei löytynyt kliinisiä tutkimuksia. Taulukko kuvaa tässä aineistossa arvioidun mekanistisen perustelun.

| Sija | Sairaus | TxGNN-pisteet | Näytön taso | Mekanistinen arvio |
|---|---|---|---|---|
| 2 | Glanzmannin trombasteenia | 0.9998 | L5 | Vika verihiutaleiden integriini αIIbβ3:ssa (fibrinogeenireseptori); VWF vaikuttaa tätä vaihetta aiemmin, joten lisä-VWF ei oletettavasti palauta aggregaatiota |
| 3 | Hemofilia | 0.9995 | L5 | VWF kantaa tekijä VIII:aa, joten biologinen yhteys on uskottava, mutta hemofiliassa puuttuvan tekijän korvaus on vakiohoito; haetut julkaisut koskevat von Willebrandin tautia, eivät hemofiliaa |
| 4 | Scottin oireyhtymä | 0.9995 | L5 | Fosfatidyyliseriinin esiintuonnin häiriö (TMEM16F/ANO6), joka on riippumaton VWF:stä |
| 5 | Hankinnainen hyytymistekijän puutos | 0.9994 | L5 | Heterogeeninen ryhmä; yhteys vain, jos VWF- tai tekijä VIII -pitoisuudet ovat mukana |
| 6 | Kollageenireseptorivirheestä johtuva vuototaipumus | 0.9992 | L5 | Verihiutaleen reseptori puuttuu, joten lisä-VWF tuskin korvaa sitä |
| 7 | Synnynnäisen trombosytopenian aiheuttama vuotohäiriö | 0.9992 | L5 | Vuoto johtuu verihiutaleviasta; esim. Bernard–Soulierin oireyhtymässä VWF:n reseptori on viallinen |
| 8 | "Flood factor deficiency" | 0.9990 | L5 | Epäselvä tai epästandardi nimi; mekanismia ei voi määrittää, ja merkintä tulisi tarkistaa ontologiasta |

Hemofiliasta on haettu neljä julkaisua, mutta ne koskevat rVWF:n käyttöä von Willebrandin taudissa (ehkäisyhoito, farmakokinetiikka, laboratoriomääritykset ja leikkauksenaikaiset näkökohdat). Ne eivät tutki vonicog alfaa hemofiliassa, joten ne eivät kelpaa suoraksi näytöksi. Siksi hemofilian näytön taso on tässä raportissa L5.

## Kliininen tutkimusnäyttö

Ennustetusta käyttöaiheesta (primaarinen verihiutaleiden vapautumishäiriö) ei ole tällä hetkellä rekisteröityjä kliinisiä tutkimuksia.

## Kirjallisuusnäyttö

Ennustetusta käyttöaiheesta ei ole tällä hetkellä saatavilla aiheeseen liittyvää kirjallisuutta.

## Markkinatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004454 | Veyvondi | vonicog alfa | von Willebrand Diseases | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

Myyntilupa on keskitetty EU-lupa; sen ajantasainen tila on yllä olevassa taulukossa.

<!-- review:begin fi-lic-20261201s-vonicog_alfa-1 -->

> **Tarkistuskorjaus (2026-12-01)**: Alun perin tässä luki: ”Myyntilupa on keskitetty EU-lupa (valmistaja Baxalta Innovations GmbH), ja se on voimassa.” Kiinteät myyntilupien määrät ja tilat poistettiin (tarkistus 2026-12-01), koska ne muuttuvat EMA:n viikoittain päivittyvien tietojen mukana; ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Kansallisia myyntilupia (Fimea) ei ole näissä tiedoissa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261201s-vonicog_alfa-1 -->

<!-- review:begin fi-lsmpc-20261225-vonicog_alfa-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Veyvondi-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004454), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Verenvuotojen tai kirurgisiin toimenpiteisiin liittyvien verenvuotojen ehkäisy ja hoito von Willebrandin tautia (VWD) sairastavilla aikuisilla (vähintään 18-vuotiailla), kun desmopressiinihoito (DDAVP) ei yksinään ole tehonnut tai on vasta-aiheista.
> Verenvuotojen hoito von Willebrandin tautia (VWD) sairastavilla lapsilla (alle 18-vuotiailla), kun desmopressiinihoito (DDAVP) ei yksinään ole tehonnut tai on vasta-aiheista.

Lähde: [Veyvondi — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/veyvondi-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004454; valmistetiedot päivitetty 15/07/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-vonicog_alfa-1 -->

## Turvallisuushuomiot

Turvallisuustiedot on tarkistettava valmisteyhteenvedosta. Lääkeinteraktioita ei löytynyt tässä raportissa käytetystä aineistosta.

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odotetaan)**

**Perustelut:**
- Ennuste perustuu vain malliin: sen tueksi ei ole kliinisiä tutkimuksia eikä julkaisuja, ja mekanistinen yhteys on heikko, koska ulkoinen VWF ei korjaa verihiutaleiden sisäistä vapautumisvikaa.

**Jatkaminen edellyttäisi:**
- Yksityiskohtaisia vaikutusmekanismitietoja
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden tarkistusta
- Prekliinistä tai mekanistista näyttöä siitä, että rVWF vaikuttaa verihiutaleiden vapautumishäiriöön
- Ensisijaisen ennusteen lisäksi hemofilian ja Glanzmannin trombasteenian osalta suoria tutkimuksia vonicog alfalla

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella (päivitetty 2026-11-20; aiempi versio tallessa lokissa) | [ChEMBL CHEMBL2107873 (vonicog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107873) |
| 2026-12-01 | „Myyntilupa on keskitetty EU-lupa (valmistaja Baxalta Innovations GmbH), ja se on voimassa.“ → „Myyntilupa on keskitetty EU-lupa; sen ajantasainen tila on yllä olevassa taulukossa.“ | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Veyvondi-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Veyvondi — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/veyvondi-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

