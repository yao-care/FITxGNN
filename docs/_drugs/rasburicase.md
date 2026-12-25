---
layout: default
title: Rasburicase
parent: Pelkkä mallin ennuste (L5)
nav_order: 368
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Rasburicase: ennustettu uusi käyttöaihe Munuaisperäinen hypourikemia (hypouricemia, renal) (näytön taso L5). Alkuperäinen käyttöaihe: Hyperurikemia"
monitor_inn: "RASBURICASE"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "hepatic porphyria", "hepatoportal sclerosis", "primitive portal vein thrombosis", "early-onset familial noncirrhotic portal hypertension", "hepatopulmonary syndrome", "idiopathic copper-associated cirrhosis", "renal tubular acidosis", "disorder of phenylalanine metabolism"]
---

# Rasburicase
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

## Rasburikaasi: Munuaisperäinen hypourikemia
{: .text-alpha }

## Yhden lauseen yhteenveto

Rasburikaasi on rekombinantti urikaasientsyymi, jota on alun perin käytetty **hyperurikemian** hoitoon. TxGNN-malli ennustaa sen mahdolliseksi käyttöaiheeksi **munuaisperäisen hypourikemian** (pistemäärä 0,9999), mutta ennusteen tueksi ei ole **yhtään kliinistä tutkimusta eikä julkaisua**, ja mekanistinen perustelu on vastakkainen: lääke laskee virtsahappoa, joka on tässä sairaudessa jo valmiiksi matala.

## Pikayleiskatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Hyperurikemia |
| Ennustettu uusi käyttöaihe | Munuaisperäinen hypourikemia (hypouricemia, renal) |
| TxGNN-ennustepistemäärä | 0,9999 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

## Miksi ennuste on (tai ei ole) perusteltu?

Rasburikaasi on rekombinantti urikaasi, joka muuntaa virtsahapon allantoiiniksi ja laskee siten seerumin virtsahappopitoisuutta. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Rasburicase (epävirallinen käännös): ”Ihmisellä virtsahappo on puriinien katabolisen reitin viimeinen vaihe. Rasburikaasi katalysoi huonosti liukenevan virtsahapon entsymaattista hapettumista inaktiiviseksi ja paremmin liukenevaksi metaboliitiksi (allantoiiniksi).” Englanninkielinen alkuteksti: "In humans, uric acid is the final step in the catabolic pathway of purines. Rasburicase catalyzes enzymatic oxidation of poorly soluble uric acid into an inactive and more soluble metabolite (allantoin)." ([DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922), versio 2026-07-30; haettu 2026-11-19). Tunnetun entsyymitoiminnan perusteella lääkkeen vaikutus on kuitenkin selvä.

Munuaisperäisessä hypourikemiassa seerumin virtsahappo on jo matala URAT1- tai GLUT9-kuljettajan toimintaa heikentävien mutaatioiden vuoksi. Virtsahapon lisälasku olisi mekanistisesti epätarkoituksenmukaista ja voisi lisätä liikunnan aiheuttaman akuutin munuaisvaurion riskiä. Korkea TxGNN-pistemäärä johtuu todennäköisesti tietämysverkon yhteydestä virtsahappoaineenvaihduntaan, ei järkevästä hoidollisesta yhteydestä.

Muut ennusteet (sijat 2–10) ovat samankaltaisia: 
- **HGPRT-vajaus (osittainen):** virtsahapon ylituotanto antaisi teoriassa epäsuoran perustelun akuuttiin laskuun, mutta kyseessä on laskimoon annettava, immunogeeninen entsyymi lyhytaikaiseen käyttöön. Pitkäaikaishoitoon sopivat ksantiinioksidaasin estäjät, eikä lääke korjaa puriinien kierrätyksen vikaa.
- **Maksan porfyria:** mekanistista yhteyttä ei löydy. Rasburikaasi voi lisäksi aiheuttaa hemolyysiä ja methemoglobinemiaa, mikä on turvallisuusriski G6PD-puutoksessa.
- **Maksa- ja porttilaskimosairaudet** (hepatoportaaliskleroosi, primaari porttilaskimotromboosi, varhain alkava familiaalinen ei-kirroottinen portaalihypertensio, hepatopulmonaalinen oireyhtymä, idiopaattinen kupariin liittyvä kirroosi): ei mekanistista yhteyttä, ennusteet ovat todennäköisesti verkon artefakteja.
- **Munuaistubulusten asidoosi:** vain heikko yhteys virtsahapon ja munuaiskäsittelyn kautta. Lääke tuottaa sivutuotteena vetyperoksidia, mikä ei ole hyödyllistä.
- **Fenyylialaniiniaineenvaihdunnan häiriöt:** ainoa pinnallinen yhtäläisyys on entsyymihoidon luokka, ei mekanistinen yhteys.

## Kliinisen tutkimusnäytön tilanne

Aiheeseen liittyviä kliinisiä tutkimuksia ei ole tällä hetkellä rekisteröity.

## Kirjallisuusnäyttö

Aiheeseen liittyvää kirjallisuutta ei ole tällä hetkellä saatavilla.

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000331 | Fasturtec | rasburicase | Hyperuricemia | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-rasburicase-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Fasturtec-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000331), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Akuutin hyperurikemian hoito ja profylaksia akuutin munuaisvaurion ehkäisemiseksi aikuisille, lapsille ja nuorille (0–17-vuotiaille), joilla pahanlaatuiseen veritautiin liittyy suuri tuumorikuormitus ja nopean kasvainkudoksen hajoamisen tai kutistumisen vaara solunsalpaajahoidon aloituksen yhteydessä.

Lähde: [Fasturtec — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/fasturtec-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000331; valmistetiedot päivitetty 12/08/2024; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-rasburicase-1 -->

## Turvallisuusnäkökohdat

- **Lääkkeiden yhteisvaikutukset:** Tietokannasta löytyi yhteensä 13 yhteisvaikutusta.
  - **Merkittävät (Major):** prilokaiini ja nitriittihappo (nitrous acid).
  - **Kohtalaiset (Moderate):** paikallispuudutteet ja vastaavat valmisteet (tetrakaiini, lidokaiini, bentsokaiini, kokaiini, proparakaiini, oksibuprokaiini, sinkokaiini eri antoreiteillä) sekä idelalisibi.
- Myyntiluvan valmisteyhteenvedon varoituksia ja vasta-aiheita ei ole tässä aineistossa saatavilla, joten niiden osalta on tarkistettava valmisteyhteenveto. Lisäksi on huomioitava edellä mainittu hemolyysin ja methemoglobinemian riski G6PD-puutoksessa.

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold (odota)**

**Perustelu:**
- Ennusteiden tueksi ei ole kliinistä tai kirjallista näyttöä (taso L5), ja ykkösennusteen mekanismi on lääkkeen vaikutukselle vastakkainen.

<!-- review:begin fi-lic-20261106-rasburicase-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ennusteiden tueksi ei ole kliinistä tai kirjallista näyttöä (taso L5), ja ykkösennusteen mekanismi on lääkkeen vaikutukselle vastakkainen. Suomessa ainoa myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-rasburicase-1 -->

**Jatkoa varten tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (turvallisuusseulonnan estävä aukko)
- Yksityiskohtainen vaikutusmekanismitieto
- Prekliininen tai mekanistinen näyttö ennen mitään jatkokehitystä
- Mahdollisen jatkotarkastelun osalta rajoittaminen lyhytaikaiseen akuuttiin hyperurikemiaan liittyviin tilanteisiin (esim. HGPRT-vajaus), vasta kun kliinistä tukea on olemassa

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Suomessa ainoa myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Fasturtec (EMEA/H/C/000331) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922) |
| 2026-12-25 | Fasturtec-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Fasturtec — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/fasturtec-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

