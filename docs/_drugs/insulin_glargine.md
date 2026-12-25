---
layout: default
title: Insulin Glargine
parent: Pelkkä mallin ennuste (L5)
nav_order: 232
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Insulin Glargine: ennustettu uusi käyttöaihe Autoimmuuninen munasarjatulehdus (autoimmune oophoritis) (näytön taso L5). Alkuperäinen käyttöaihe: Diabetes mellitus"
monitor_inn: "INSULIN GLARGINE"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
---

# Insulin Glargine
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

## Insuliiniglargiini: Autoimmuuninen munasarjatulehdus
{: .text-alpha }

## Yhden lauseen tiivistelmä

Insuliiniglargiini on pitkävaikutteinen insuliinianalogi, jota käytetään diabeteksen (mukaan lukien tyypin 2 diabetes) hoitoon.
TxGNN-malli ennustaa sen voivan tehota **autoimmuuniseen munasarjatulehdukseen** (autoimmune oophoritis), mutta ennustetta tukevia **kliinisiä tutkimuksia ei ole lainkaan** eikä **julkaisuja ole lainkaan**. Ennuste perustuu yksinomaan mallin laskemaan pisteeseen.

---

## Pikakatsaus

| Kohde | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Diabetes mellitus |
| Ennustettu uusi käyttöaihe | Autoimmuuninen munasarjatulehdus (autoimmune oophoritis) |
| TxGNN-ennustepisteet | 0.9988 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 6/6) |
| Myyntilupien määrä | 6 (voimassa: 6) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste voisi olla perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Insulin Glargine (epävirallinen käännös): ”Insuliinin, myös insuliiniglargiinivalmisteiden, ensisijainen vaikutus on glukoosiaineenvaihdunnan säätely. Insuliini ja sen analogit alentavat veren glukoosipitoisuutta lisäämällä perifeeristä glukoosinottoa, erityisesti luurankolihaksiin ja rasvakudokseen, sekä estämällä glukoosin tuotantoa maksassa.” Englanninkielinen alkuteksti: "The primary activity of insulin, including insulin glargine products, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810), versio 2026-10-15; haettu 2026-11-19). Tiedossa on, että insuliiniglargiini on pitkävaikutteinen insuliinianalogi ja sen teho diabeteksen hoidossa on osoitettu. Mekanistista perustetta autoimmuuniselle munasarjatulehdukselle ei kuitenkaan ole.

Mahdollinen yhteys voisi olla yhteinen autoimmuuni- ja umpierityspohja, esimerkiksi autoimmuuniset polyendokriiniset oireyhtymät, joissa esiintyy myös diabetes. Insuliiniglargiinilla ei kuitenkaan tunneta mekanismia, jolla se hoitaisi munasarjojen autoimmuniteettia. Ennuste on todennäköisesti tietämysgraafin läheisyydestä johtuva artefakti.

Muut ennustetut käyttöaiheet (sijat 2–10) ovat samalla tavalla heikosti perusteltuja:
- **Tiamiinille vastaava toimintahäiriöoireyhtymä:** insuliinia käytetään jo oireenmukaisesti oireyhtymään liittyvän diabeteksen hoitoon. Kyse ei ole taustasairauden hoidosta.
- **Klassinen jäykän ihmisen oireyhtymä ja paikallinen jäykkä raaja -oireyhtymä:** ennuste heijastaa todennäköisesti yhteistä anti-GAD-autoimmuniteettia tyypin 1 diabeteksen kanssa. Insuliini ei vaikuta neurologiseen patologiaan.
- **Opsismodysplasia:** SHIP2/PI3K-signalointi tarjoaa spekulatiivisen yhteyden, mutta vaikutuksen suunta on epäselvä.
- **Haiman agenesia:** insuliinikorvaushoito on fysiologisesti perusteltua diabeteksen hoitoon, mutta se on tavanomaista tukihoitoa eikä uusi käyttöaihe.
- **Lipodystrofiat (lääkeaiheuttama paikallinen, sentrifugaalinen, paineen aiheuttama, idiopaattinen):** insuliinipistokset voivat itse aiheuttaa paikallista lipodystrofiaa, joten ennuste on todennäköisesti sekoittunut haittavaikutusyhteyteen.

---

## Kliiniset tutkimukset

Ensisijaiseen ennustettuun käyttöaiheeseen ei ole tällä hetkellä rekisteröityjä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Ensisijaiseen ennustettuun käyttöaiheeseen (autoimmuuninen munasarjatulehdus) ei ole saatavilla aiheeseen liittyvää kirjallisuutta.

Vertailun vuoksi: sijalla 6 olevalle haiman agenesialle haettu kirjallisuus on yleistä eikä käsittele insuliiniglargiinia haiman agenesiassa:

<!-- review:begin fi-lic-20261106-insulin_glargine-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kaikki viisi myyntilupaa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-insulin_glargine-1 -->

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [12150359](https://pubmed.ncbi.nlm.nih.gov/12150359/) | 2002 | Katsaus | J Am Pharm Assoc | Insuliinihoidon yleistyminen tyypin 2 diabeteksessa ja hoidon aloittamisen käytännöt |
| [19322513](https://pubmed.ncbi.nlm.nih.gov/19322513/) | 2009 | Katsaus | Acta Diabetol | Umpirauhassairauksiin liittyvä sekundaarinen diabetes ja uudet hoitomuodot |
| [32871938](https://pubmed.ncbi.nlm.nih.gov/32871938/) | 2020 | Tapausselostus | Medicine | MODY5:n hoito GLP-1-reseptoriagonistilla |
| [25818213](https://pubmed.ncbi.nlm.nih.gov/25818213/) | 2015 | Kohorttitutkimus (eläinlääketieteellinen, kissat) | J Vet Intern Med | Haiman entsyymit ja ultraäänilöydökset diabeettisilla kissoilla |

---

## Markkinatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000284 | Lantus | insulin glargine | Diabetes Mellitus | Voimassa |
| EMEA/H/C/000309 | Toujeo (previously Optisulin) | insulin glargine | Diabetes Mellitus | Voimassa |
| EMEA/H/C/002835 | Abasaglar (previously Abasria) | insulin glargine | Diabetes Mellitus | Voimassa |
| EMEA/H/C/004243 | Suliqua | insulin glargine; lixisenatide | Diabetes Mellitus, Type 2 | Voimassa |
| EMEA/H/C/004280 | Semglee | insulin glargine | Diabetes Mellitus | Voimassa |
| EMEA/H/C/006136 | Ondibta | insulin glargine | Diabetes Mellitus | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-insulin_glargine-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Abasaglar (previously Abasria)-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/002835), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Aikuisten, nuorten sekä vähintään 2-vuotiaiden lasten diabetes mellituksen hoitoon.

Lähde: [Abasaglar (previously Abasria) — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/abasaglar-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/002835; valmistetiedot päivitetty 13/07/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-insulin_glargine-1 -->

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoitus- ja vasta-aihetietoja ei ollut saatavilla tämän raportin aineistossa. Katso turvallisuustiedot valmisteyhteenvedosta.

**Lääkeyhteisvaikutukset:** Aineiston mukaan yhteisvaikutuksia on yhteensä 100. Tarkastelluista osa on merkitykseltään kohtalaisia, osa vähäisiä. Esimerkkejä:
- **Kohtalaiset:** fenyyliefriini, asebutololi, asetatsoliamidi, formoteroli, pseudoefedriini, doksisykliini, adrenaliini, etinyyliestradioli, hydrokortisoni, albiglutidi, salbutamoli, etanoli, hydroklooritiatsidi, alogliptiini, metformiini, pioglitatsoni, estradioli, alpelisibi
- **Vähäiset:** paikallisesti käytettävä hydrokortisoni, paikallisesti käytettävä alklometasoni

Monet näistä vaikuttavat verensokeritasoon, joten verensokeria on seurattava tarkasti.

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennustetta tukevaa kliinistä tai kirjallista näyttöä ei ole (taso L5). Korkea TxGNN-pistemäärä on pelkkä mallin ennuste, ja mekanistinen perusta puuttuu. Ennuste on todennäköisesti tietämysgraafin läheisyydestä johtuva artefakti.

<!-- review:begin fi-lic-20261106-insulin_glargine-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Korkea TxGNN-pistemäärä on pelkkä mallin ennuste, ja mekanistinen perusta puuttuu. Ennuste on todennäköisesti tietämysgraafin läheisyydestä johtuva artefakti. / Lisäksi kaikki Suomen myyntiluvat on peruutettu, eikä turvallisuustietoja ole saatavilla.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-insulin_glargine-2 -->

**Eteenpäin siirtymiseksi tarvitaan:**
- Valmisteyhteenvedon varoitus- ja vasta-aihetiedot (estävä tietoaukko)
- Tiedot vaikutusmekanismista
- Kirjallisuushaku ja prekliiniset tutkimukset autoimmuunisesta munasarjatulehduksesta
- Selvitys siitä, mitkä ennusteista ovat uusia käyttöaiheita ja mitkä pelkkää diabeteksen oireenmukaista hoitoa

<!-- review:begin fi-lic-20261106-insulin_glargine-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Selvitys siitä, mitkä ennusteista ovat uusia käyttöaiheita ja mitkä pelkkää diabeteksen oireenmukaista hoitoa / Markkinatilanteen selvitys (kaikki myyntiluvat peruutettu)” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-insulin_glargine-3 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Kaikki viisi myyntilupaa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi kaikki Suomen myyntiluvat on peruutettu, eikä turvallisuustietoja ole saatavilla” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Markkinatilanteen selvitys (kaikki myyntiluvat peruutettu)” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810) |
| 2026-12-25 | Abasaglar (previously Abasria)-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Abasaglar (previously Abasria) — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/abasaglar-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

