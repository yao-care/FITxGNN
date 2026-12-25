---
layout: default
title: Romiplostim
parent: Pelkkä mallin ennuste (L5)
nav_order: 386
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Romiplostim: ennustettu uusi käyttöaihe Ensisijainen verihiutaleiden vapautumishäiriö (näytön taso L5). Alkuperäinen käyttöaihe: Idiopaattinen trombosytopeeninen purppura (ITP)"
monitor_inn: "ROMIPLOSTIM"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "fetal and neonatal alloimmune thrombocytopenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "platelet-type bleeding disorder", "autosomal dominant macrothrombocytopenia", "Ehlers-Danlos syndrome, fibronectinemic type"]
---

# Romiplostim
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **10** kpl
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

## Romiplostiimi: Primaarinen verihiutaleiden vapautumishäiriö
{: .text-alpha }

## Yhteenveto

Romiplostiimi on trombopoietiinireseptorin (MPL) agonisti, jota on alun perin käytetty idiopaattisen trombosytopeenisen purppuran (ITP) hoitoon.
TxGNN-malli ennustaa sen mahdollisesti tehoavan **ensisijaiseen verihiutaleiden vapautumishäiriöön** (pistemäärä 0,9999), mutta ennusteelle ei löydy suoraa tukea: **kliinisiä tutkimuksia ei ole** ja **ainoa julkaisu** käsittelee immuunitrombosytopeniaa, ei tätä sairautta.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Idiopaattinen trombosytopeeninen purppura (ITP) |
| Ennustettu uusi käyttöaihe | Ensisijainen verihiutaleiden vapautumishäiriö |
| TxGNN-ennusteen pistemäärä | 0,9999 |
| Näytön taso | L5 (vain mallin ennuste) |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

## Miksi ennuste on (tai ei ole) perusteltu?

Romiplostiimi on trombopoietiinireseptorin (MPL) agonisti, joka lisää verihiutaleiden tuotantoa megakaryopoieesin kautta. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Romiplostim (epävirallinen käännös): ”Nplate lisää verihiutaleiden tuotantoa sitoutumalla TPO-reseptoriin ja aktivoimalla sen, mikä on endogeenisen TPO:n kaltainen mekanismi.” Englanninkielinen alkuteksti: "Nplate increases platelet production through binding and activation of the TPO receptor, a mechanism analogous to endogenous TPO." ([DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037), versio 2026-06-23; haettu 2026-11-19).

Verihiutaleiden vapautumishäiriö on laadullinen (toiminnallinen) vika rakeiden eritykseen. Verihiutaleiden määrän lisääminen ei todennäköisesti korjaa taustalla olevaa toimintahäiriötä. Ainoa löydetty julkaisu (PMID 25682608) koskee immuunitrombosytopeniaa, jossa autovasta-aineet estävät proplatelettien muodostumista, ei tätä häiriötä.

Erittäin korkea TxGNN-pistemäärä näyttää heijastavan verkostossa olevaa läheisyyttä alkuperäiseen ITP-käyttöaiheeseen eikä sairauskohtaista näyttöä. Ennustetta tulee siksi pitää hypoteesina, ei perusteltuna löydöksenä.

## Kliininen tutkimusnäyttö

Ei tällä hetkellä rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset löydökset |
|------|-----|------|------|---------|
| [25682608](https://pubmed.ncbi.nlm.nih.gov/25682608/) | 2015 | Perustutkimus (mekanistinen) | Haematologica | ITP-potilaiden verihiutalevasta-aineet estävät megakaryosyyttien proplatelettien muodostumista ja heikentävät verihiutaleiden tuotantoa in vitro. Ei koske vapautumishäiriötä suoraan. |

## Muut ennustetut käyttöaiheet

Aineistossa oli yhteensä 10 ennustetta. Kaikki muut paitsi yksi ovat L5-tasoa ilman kliinistä tai kirjallista näyttöä.

| Sija | Sairaus | TxGNN-pistemäärä | Näytön taso | Suositus | Huomio |
|---|------|------|------|------|------|
| 2 | Pseudo-von Willebrandin tauti | 0,9999 | L5 | Hold | Reseptorivika (GPIbα); verihiutaleiden lisääminen ei korjaa sitä |
| 3 | Glanzmannin trombasteenia | 0,9999 | L5 | Hold | Laadullinen vika, verihiutalemäärä normaali |
| 4 | Sikiön ja vastasyntyneen alloimmuunitrombosytopenia (FNAIT) | 0,9999 | L5 | Tutkimuskysymys | Vain epäsuoraa kirjallisuutta (ITP, raskaus, vastasyntyneet) |
| 5 | Scottin oireyhtymä | 0,9997 | L5 | Hold | Fosfatidyyliseriinin altistumisen vika; määrän lisääminen ei auta |
| 6 | Perinnöllisestä trombosytopeniasta johtuva verenvuotohäiriö | 0,9995 | L5 | Hold | Mekanistisesti uskottava, mutta testaamaton; vaste vaihtelee geenityypin mukaan |
| 7 | Kollageenireseptorivikaan liittyvä verenvuotoalttius | 0,9995 | L5 | Hold | Laadullinen toimintahäiriö |
| 8 | Verihiutaletyyppinen verenvuotohäiriö | 0,9993 | L5 | Hold | Laaja ryhmä; epäspesifinen ennuste |
| 9 | Autosomaalisesti dominantti makrotrombosytopenia | 0,9988 | L5 | Hold | Osalla potilaista oireeton, hoitoa ei tarvita |
| 10 | Ehlers-Danlosin oireyhtymä, fibronektineeminen tyyppi | 0,9985 | L5 | Hold | Sidekudossairaus; todennäköisesti verkoston artefakti |

Näistä lupaavin jatkotutkimuksen kohde on FNAIT. Romiplostiimi voisi periaatteessa nostaa verihiutalemäärää, mutta se ei pysäytä alloimmuuniprosessia. Istukan läpäisy sekä sikiön ja vastasyntyneen turvallisuus ovat ratkaisematta, eikä yksikään löydetty julkaisu testaa romiplostiimia FNAIT:ssa.

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000942 | Nplate | romiplostim | Purpura, Thrombocytopenic, Idiopathic | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-romiplostim-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Nplate-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000942), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Aikuiset:
> Nplate on tarkoitettu primaarin immunotrombosytopenian (ITP) hoitoon aikuispotilaille, kun muut hoidot (esim. kortikosteroidit, immunoglobuliinit) eivät tehoa (ks. kohdat 4.2 ja 5.1).

Lähde: [Nplate — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/nplate-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000942; valmistetiedot päivitetty 15/10/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-romiplostim-1 -->

## Turvallisuusnäkökohdat

**Lääkeyhteisvaikutukset:**
- **Karfitsomibi**: merkittävä (Major) yhteisvaikutus (DDInter-tietokanta).
- Lääkkeen kohde on trombopoietiinireseptori (MPL).

Muita turvallisuustietoja (varoitukset, vasta-aiheet) ei ole saatavilla; ne tulee tarkistaa valmisteyhteenvedosta.

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odota)**

**Perustelut:**
- Ensisijaiselle ennusteelle (verihiutaleiden vapautumishäiriö) ei ole kliinistä eikä kohdennettua kirjallista näyttöä, ja mekanistisesti verihiutalemäärän lisääminen ei korjaisi laadullista vikaa. Korkea pistemäärä näyttää johtuvan läheisyydestä ITP:hen.

<!-- review:begin fi-lic-20261106-romiplostim-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Korkea pistemäärä näyttää johtuvan läheisyydestä ITP:hen. / Myyntilupa Suomessa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-romiplostim-1 -->

**Eteenpäin siirtyminen edellyttää:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkimista (estävä tietoaukko)
- Vaikutusmekanismin yksityiskohtaisia tietoja
- Perinnöllisten trombosytopenioiden (rivi 6 ja 9) ja FNAIT:n tarkempaa kirjallisuuskartoitusta sekä FNAIT:n osalta istukan läpäisyn ja sikiön turvallisuuden arviointia

<!-- review:begin fi-lic-20261106-romiplostim-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Perinnöllisten trombosytopenioiden (rivi 6 ja 9) ja FNAIT:n tarkempaa kirjallisuuskartoitusta sekä FNAIT:n osalta istukan läpäisyn ja sikiön turvallisuuden arviointia / Myyntiluvan peruutuksen syyn ja nykyisen saatavuuden selvittämistä Suomessa” Poistettu: väite oli ristiriidassa myyntilupatietojen kanssa (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-romiplostim-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Myyntilupa Suomessa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Myyntiluvan peruutuksen syyn ja nykyisen saatavuuden selvittämistä Suomessa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Nplate (EMEA/H/C/000942) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037) |
| 2026-12-25 | Nplate-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Nplate — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/nplate-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

