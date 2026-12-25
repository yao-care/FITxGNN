---
layout: default
title: Ranolazine
parent: Pelkkä mallin ennuste (L5)
nav_order: 366
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Ranolazine: ennustettu uusi käyttöaihe Nefrogeeninen antidiureesioireyhtymä (näytön taso L5). Alkuperäinen käyttöaihe: Angina pectoris (rasitusrintakipu)"
monitor_inn: "RANOLAZINE"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Ranolazine
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **1** kpl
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

## Ranolatsiini: Uusi ennustettu käyttöaihe nefrogeeninen antidiureesioireyhtymä
{: .text-alpha }

## Yhden lauseen yhteenveto

Ranolatsiini on lääke, jota on alun perin käytetty rasitusrintakivun (angina pectoris) hoitoon.
TxGNN-malli ennustaa sen voivan olla tehokas **nefrogeenisessä antidiureesin epäasianmukaisen erityksen oireyhtymässä (NSIAD)**,
mutta ennusteen tueksi ei ole tällä hetkellä **yhtään kliinistä tutkimusta eikä julkaisua**, joten näyttö perustuu pelkästään laskennalliseen ennusteeseen.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Angina pectoris (rasitusrintakipu) |
| Ennustettu uusi käyttöaihe | Nefrogeeninen antidiureesin epäasianmukaisen erityksen oireyhtymä (NSIAD) |
| TxGNN-ennustepisteet | 0,9965 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste voi olla perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Ranolazine (epävirallinen käännös): ”Ranolatsiinin angiinaa estävien vaikutusten mekanismia ei ole selvitetty. Ranolatsiinilla on iskemiaa ja angiinaa estäviä vaikutuksia, jotka eivät ole riippuvaisia sydämen syketiheyden tai verenpaineen alenemisesta. Se ei vaikuta maksimaalisessa rasituksessa syke-painetuloon, joka on sydänlihaksen työn mittari.” Englanninkielinen alkuteksti: "The mechanism of action of ranolazine's antianginal effects has not been determined. Ranolazine has anti-ischemic and antianginal effects that do not depend upon reductions in heart rate or blood pressure. It does not affect the rate-pressure product, a measure of myocardial work, at maximal exercise." ([DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e), versio 2025-01-29; haettu 2026-11-19). Yleisesti ranolatsiinin kuvataan estävän sydänlihassolun myöhäistä natriumvirtaa (late INa), ja sillä on vaikutuksia myös muihin ionikanaviin ja kuljettajaproteiineihin. Angina pectoriksessa tämä vähentää sydänlihassolun kalsiumkuormitusta ja iskemian haittoja.

NSIAD johtuu vasopressiinin V2-reseptorin (AVPR2) toiminnan lisääntymiseen johtavista mutaatioista. Reseptori on jatkuvasti aktiivinen, jolloin elimistö pidättää vettä vasopressiinista riippumatta. Käyttöaiheet ovat siis patofysiologisesti kaukana toisistaan: suoraa mekanistista yhteyttä myöhäisen natriumvirran eston ja V2-reseptori-/akvaporiini-2-reitin välillä ei ole osoitettu käytettävissä olevissa tiedoissa.

Ennuste heijastaa todennäköisesti tietämysgraafin läheisyyttä (esim. yhteisiä naapurisolmuja) eikä välttämättä todellista farmakologista yhteyttä. NSIAD on lisäksi erittäin harvinainen sairaus, jonka hoitovaihtoehdot ovat rajalliset, joten korkeaan ennusteeseen on suhtauduttava varovaisesti. Mikä tahansa yhteys olisi tällä hetkellä spekulatiivinen ja vaatisi testaamista prekliinisissä malleissa.

---

## Kliiniset tutkimukset

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Tällä hetkellä ei ole saatavilla aiheeseen liittyvää kirjallisuutta.

<!-- review:begin fi-lic-20261106-ranolazine-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Myyntilupa on tilaltaan peruutettu, eikä voimassa olevia myyntilupia ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-ranolazine-1 -->

---

## Markkinatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000805 | Ranexa (previously Latixa) | ranolazine | Angina Pectoris | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-ranolazine-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Ranexa (previously Latixa)-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000805), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Ranexa on indisoitu liitännäishoitona vakaan tilan angina pectoriksen oireenmukaiseen hoitoon aikuispotilailla, joiden tila ei ole riittävässä hallinnassa tai jotka eivät siedä angina pectoriksen ensisijaishoitoja (kuten beetasalpaajat ja/tai kalsiumantagonistit).

Lähde: [Ranexa (previously Latixa) — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/ranexa-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000805; valmistetiedot päivitetty 10/04/2024; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-ranolazine-1 -->

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoituksia ja vasta-aiheita ei ole tässä aineistossa saatavilla, joten turvallisuustiedot on tarkistettava valmisteyhteenvedosta.

- **Tietämysgraafin perusteella ilmoitetut vasta-aiheisiin liittyvät sairaudet** (eivät perustu myyntiluvan tekstiin): pitkä QT-oireyhtymä, familiaalinen pitkä QT-oireyhtymä, kääntyvien kärkien takykardia (torsades de pointes), munuaissairaus, märkävirtsaisuus (pyoureter) ja maksakirroosi.
- **Lääkeyhteisvaikutukset**: kyselyssä löytyi yhteensä 100 yhteisvaikutusta. Merkittävimmät (vaikeusaste *Major*): **aprepitantti, deksametasoni, klaritromysiini, dolasetroni ja eliglustaatti**. Kohtalaisia (*Moderate*) ovat mm. famotidiini, metformiini, loperamidi, bisakodyyli, budesonidi, kanagliflotsiini, dapagliflotsiini ja empagliflotsiini. Lieviä (*Minor*) ovat mm. bupropioni, lorkaseriini ja simetidiini.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Ainoa tuki on korkea TxGNN-pistemäärä (0,9965), joka on laskennallinen ennuste eikä kliinistä näyttöä.

<!-- review:begin fi-lic-20261106-ranolazine-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ainoa tuki on korkea TxGNN-pistemäärä (0,9965), joka on laskennallinen ennuste eikä kliinistä näyttöä. Kliinisiä tutkimuksia ja kirjallisuutta ei ole, mekanistinen yhteys on osoittamatta, eikä lääkkeellä ole voimassa olevaa myyntilupaa Suomessa.” Poistettu: ilmoitettu myyntilupien määrä tai tila ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-ranolazine-2 -->

**Etenemiseksi tarvitaan:**
- Vaikutusmekanismin (MOA) tiedot ja mekanistisen yhteyden analyysi
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (turvallisuusseulonta ei ole mahdollinen ilman niitä)
- Prekliiniset tutkimukset (esim. AVPR2/akvaporiini-2-reitin mallit) hypoteesin testaamiseksi
- Tietämysgraafin ennusteen taustalla olevien yhteyksien selvitys
- Arvio QT-aikaan, munuaisten ja maksan toimintaan liittyvistä riskeistä sekä merkittävistä yhteisvaikutuksista
- Selvitys lääkkeen saatavuudesta Suomessa

<!-- review:begin fi-lic-20261106-ranolazine-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Selvitys lääkkeen saatavuudesta Suomessa, koska myyntilupa on peruutettu” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-ranolazine-3 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Myyntilupa on tilaltaan peruutettu, eikä voimassa olevia myyntilupia ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Kliinisiä tutkimuksia ja kirjallisuutta ei ole, mekanistinen yhteys on osoittamatta, eikä lääkkeellä ole voimassa olevaa myyntilupaa Suomess” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”koska myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e) |
| 2026-12-25 | Ranexa (previously Latixa)-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Ranexa (previously Latixa) — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/ranexa-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

