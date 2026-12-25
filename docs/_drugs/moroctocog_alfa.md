---
layout: default
title: Moroctocog Alfa
parent: Pelkkä mallin ennuste (L5)
nav_order: 295
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "MOROCTOCOG ALFA"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "acquired coagulation factor deficiency", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency"]
description: "Moroctocog Alfa: ennustettu uusi käyttöaihe Primary release disorder of platelets (näytön taso L5). Alkuperäinen käyttöaihe: Hemophilia A"
---

# Moroctocog Alfa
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

## Moroctocog Alfa: Primary release disorder of platelets
{: .text-alpha }

## Yhden lauseen yhteenveto

Moroktokogi alfa on rekombinantti, B-domeenista vapautettu hyytymistekijä VIII -valmiste, jota on alun perin käytetty **hemofilia A:n** hoitoon.
TxGNN-malli ennustaa sen voivan tehota **primaariin verihiutaleiden vapautumishäiriöön**, mutta ennusteen tueksi ei ole yhtään kliinistä tutkimusta eikä julkaisua, joten näyttö perustuu pelkkään mallin ennusteeseen (**taso L5**).

## Pikakatsaus

| Kohde | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Hemophilia A |
| Ennustettu uusi käyttöaihe | Primary release disorder of platelets |
| TxGNN-ennustepisteet | 0.9997 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odotetaan) |

## Miksi ennuste voisi olla perusteltu?

ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Moroctocog Alfa vaikutusmekanismiksi (epävirallinen käännös): ”Hyytymistekijä VIII:n eksogeeninen proteiini”. Englanninkielinen alkuteksti: "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL2109137 (moroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109137), CC BY-SA 3.0; haettu 2026-11-19). Tiedetyn perusteella moroktokogi alfa korvaa puuttuvan hyytymistekijä VIII:n hemofilia A:ssa, ja sen teho tässä käyttöaiheessa on osoitettu. Mekanistisesti sen soveltuvuus uuteen käyttöaiheeseen on kuitenkin epäselvää.

Verihiutaleiden vapautumishäiriö johtuu verihiutaleiden omasta eritysvauriosta, ei tekijä VIII:n puutteesta. Tekijä VIII:n korvaamiselle ei siksi ole selvää biologista perustetta. Korkea ennustepiste (0,9997) heijastaa todennäköisesti verenvuotosairauksien läheisyyttä tietämysgraafissa, ei todellista biologista yhteyttä.

### Muut ennustetut käyttöaiheet

Mallin muut ennusteet ovat samalla tasolla (kaikki L5, ei tutkimus- tai kirjallisuusnäyttöä, suositus Hold):

| Sija | Sairaus | Pisteet | Mekanistinen arvio |
|------|------|------|------|
| 2 | Pseudo-von Willebrandin tauti | 0.9997 | Löyhä epäsuora yhteys (VWF kantaa tekijä VIII:aa), mutta perusvika on verihiutaleissa (GPIbα) |
| 3 | Glanzmannin trombasteenia | 0.9997 | Vika integriini αIIbβ3:ssa; tekijä VIII ei korjaa sitä. Tavanomaisesti hoidetaan verihiutalesiirrolla ja rekombinantilla tekijä VIIa:lla |
| 4 | Hankinnainen hyytymistekijän puutos | 0.9988 | Biologisesti uskottavin, mutta hankinnaisessa hemofiliassa vasta-aineet neutraloivat tekijä VIII:n, joten korvaushoito on usein tehotonta ja ohitushoidot ovat ensisijaisia |
| 5 | Scottin oireyhtymä | 0.9986 | Heikko epäsuora yhteys; puuttuvaa kalvopintaa (TMEM16F/ANO6) ei voi korvata tekijä VIII:lla |
| 6 | Kollageenireseptorivirheestä johtuva verenvuotoalttius | 0.9973 | Vika verihiutaleiden reseptorisignaloinnissa; ennuste heijastaa verkostolähiyttä |
| 7 | Synnynnäisestä trombosytopeniasta johtuva verenvuotohäiriö | 0.9972 | Syy on verihiutaleiden vähäisyys; tarvitaan verihiutalesiirto tai trombopoieettinen hoito |
| 8 | "Flood factor deficiency" | 0.9911 | Ei tunnistettu vakiintunut sairausnimike, mahdollinen ontologiavirhe; tunnistus on varmistettava |

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole aiheeseen liittyviä rekisteröityjä kliinisiä tutkimuksia.

## Kirjallisuusnäyttö

Tällä hetkellä ei ole aiheeseen liittyvää kirjallisuutta.

<!-- review:begin fi-lic-20261106-moroctocog_alfa-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Tämä myyntilupa on peruutettu, joten valmiste ei ole tällä hetkellä myynnissä Suomessa.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-moroctocog_alfa-1 -->

## Tiedot Suomen markkinoilta

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000232 | ReFacto AF | moroctocog alfa | Hemophilia A | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-moroctocog_alfa-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti ReFacto AF-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000232), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Verenvuotojen hoitoon ja ennaltaehkäisyyn potilailla, joilla on hemofilia A (synnynnäinen tekijä VIII:n puutos).
> ReFacto AF sopii aikuisten ja kaikenikäisten lasten, myös vastasyntyneiden hoitoon.

Lähde: [ReFacto AF — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/refacto-af-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000232; valmistetiedot päivitetty 01/12/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-moroctocog_alfa-1 -->

## Turvallisuusnäkökohdat

Turvallisuustietoja ei ole saatavilla tämän raportin aineistossa. Lääkkeiden yhteisvaikutuksia ei löytynyt. Tarkista turvallisuustiedot valmisteyhteenvedosta.

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold**

**Perustelut:**
- Ennuste perustuu pelkästään mallin pisteytykseen: tutkimus- tai kirjallisuusnäyttöä ei ole, mekanistinen yhteys on heikko tai puuttuu.

<!-- review:begin fi-lic-20261106-moroctocog_alfa-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ennuste perustuu pelkästään mallin pisteytykseen: tutkimus- tai kirjallisuusnäyttöä ei ole, mekanistinen yhteys on heikko tai puuttuu, ja ainoa Suomen myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-moroctocog_alfa-2 -->

**Jatkamiseksi tarvitaan:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden haku Fimean sivustolta (estävä tietoaukko turvallisuusseulonnalle)
- Vaikutusmekanismin tiedot DrugBankista
- Hankinnaisen hyytymistekijän puutoksen (sija 4) mekanistinen ja kliininen arviointi, koska se on biologisesti uskottavin kohde
- Sairausnimikkeen "flood factor deficiency" tunnistaminen ennen arviointia
- Kirjallisuus- ja tutkimushaku ennustetuille käyttöaiheille

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Tämä myyntilupa on peruutettu, joten valmiste ei ole tällä hetkellä myynnissä Suomessa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”ja ainoa Suomen myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella (päivitetty 2026-11-20; aiempi versio tallessa lokissa) | [ChEMBL CHEMBL2109137 (moroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109137) |
| 2026-12-25 | ReFacto AF-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [ReFacto AF — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/refacto-af-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

