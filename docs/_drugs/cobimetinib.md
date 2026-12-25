---
layout: default
title: Cobimetinib
parent: Pelkkä mallin ennuste (L5)
nav_order: 118
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Cobimetinib: ennustettu uusi käyttöaihe Amyotrofinen lateraaliskleroosi (ALS) (näytön taso L5). Alkuperäinen käyttöaihe: Melanooma"
monitor_inn: "cobimetinib"
predicted_indications: ["amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "axial spondylometaphyseal dysplasia", "Mills syndrome", "lower motor neuron syndrome with late-adult onset", "trichomegaly-retina pigmentary degeneration-dwarfism syndrome", "lethal arthrogryposis-anterior horn cell disease syndrome", "amyotrohpic lateral sclerosis type 22", "monomelic amyotrophy"]
---

# Cobimetinib
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **9** kpl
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

## Kobimetinibi: amyotrofinen lateraaliskleroosi (ALS)
{: .text-alpha }

## Yhden lauseen yhteenveto

Kobimetinibi on MEK1/2-estäjä, jota on alun perin käytetty melanooman hoitoon. TxGNN-malli ennustaa sen voivan tehota **amyotrofiseen lateraaliskleroosiin (ALS)**, mutta tätä suuntaa tukevia kliinisiä tutkimuksia on **0** ja julkaisuja **0**. Ennuste perustuu pelkästään laskennalliseen malliin.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Melanooma |
| Ennustettu uusi käyttöaihe | Amyotrofinen lateraaliskleroosi (ALS) |
| TxGNN-ennusteen pistemäärä | 0,9973 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

Kobimetinibi on MEK1/2-estäjä, joka vaikuttaa MAPK/ERK-signaalireitillä. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Cobimetinib (epävirallinen käännös): ”Kobimetinibi on mitogeeniaktivoidun proteiinikinaasin (MAPK)/solunulkoisen signaalin säätelemän kinaasi 1:n (MEK1) ja MEK2:n reversiibeli estäjä. MEK-proteiinit ovat solunulkoisen signaalin säätelemän kinaasin (ERK) signaalireitin ylävirran säätelijöitä; tämä reitti edistää solujen proliferaatiota.” Englanninkielinen alkuteksti: "Cobimetinib is a reversible inhibitor of mitogen-activated protein kinase (MAPK)/extracellular signal regulated kinase 1 (MEK1) and MEK2. MEK proteins are upstream regulators of the extracellular signal-related kinase (ERK) pathway, which promotes cellular proliferation." ([DailyMed: Cotellic (cobimetinib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c387579e-cee0-4334-bd1e-73f93ac1bde6), versio 2026-07-29; haettu 2026-11-19). Tiedossa olevan perusteella kobimetinibin teho melanoomassa liittyy tämän signaalireitin estoon.

ERK-signaloinnin häiriöiden ja neuroinflammaation on esitetty liittyvän ALS:n biologiaan, joten reittitason perustelu on uskottava. Yhteys on kuitenkin toistaiseksi spekulatiivinen. Melanooma on syöpä ja ALS hermorappeumasairaus, joten alkuperäisen ja uuden käyttöaiheen samankaltaisuutta ei ole arvioitu.

Ennuste nojaa yksinomaan TxGNN-mallin (syväoppiminen) pistemäärään (0,9973). Lisäksi aivoihin pääsy on avoin kysymys: kobimetinibin kulkeutumista keskushermostoon ei käsitellä käytettävissä olevassa aineistossa, ja se on keskeinen huoli ALS:ssä.

### Muut ennustetut käyttöaiheet

Seuraavilla yhdeksällä ennusteella ei ole kliinistä eikä kirjallisuusnäyttöä (kaikki taso L5, päätös Hold):

| Sija | Sairaus | Pistemäärä | Huomio |
|---|---|---|---|
| 2 | Kahdenpuolinen parasagittaalinen parieto-oksipitaalinen polymikrogyria | 0,9966 | Kehityksellinen aivokuoren rakennepoikkeama; MEK-eston vaikutus epätodennäköinen |
| 3 | Aksiaalinen spondylometafyseaalinen dysplasia | 0,9961 | Spekulatiivinen yhteys MAPK/ERK-reitin kautta |
| 4 | Millsin oireyhtymä | 0,9959 | ALS:n kaltainen motoneuronisairaus; perustelu spekulatiivinen |
| 5 | ALS, alttius | 0,9957 | Päällekkäinen ALS-solmun kanssa; ei itsenäinen hoidettava käyttöaihe |
| 6 | Alemman motoneuronin oireyhtymä (myöhäinen aikuisuus) | 0,9957 | Pistemäärä tulee TxGNN-mallista (syväoppiminen) ja voi heijastaa mallin oppimia samankaltaisuuksia liittyvien sairauksien välillä, ei biologista näyttöä |
| 7 | Trikomegalia–verkkokalvon pigmenttirappeuma–kääpiökasvuoireyhtymä | 0,9956 | Ei tunnistettavaa mekanistista yhteyttä |
| 8 | Letaali artrogrypoosi–etusarvisolusairausoireyhtymä | 0,9955 | Hyvin heikko perustelu |
| 9 | ALS tyyppi 22 | 0,9954 | Sama ALS-klusteri |
| 10 | Monomeelinen amyotrofia | 0,9951 | Yleensä itsestään rajoittuva; hyöty-riskisuhde epäedullinen |

---

## Myyntiluvat Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/003960 | Cotellic | cobimetinib hemifumarate | Melanoma | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-cobimetinib-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Cotellic-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/003960), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Cotellic on tarkoitettu käytettäväksi yhdistelmänä vemurafenibin kanssa leikkaukseen soveltumattoman tai etäpesäkkeisen melanooman hoitoon aikuisille potilaille, joiden kasvaimessa on BRAF V600 mutaatio (ks. kohdat 4.4 ja 5.1).

Lähde: [Cotellic — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/cotellic-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/003960; valmistetiedot päivitetty 24/06/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-cobimetinib-1 -->

## Sytotoksisuus

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Kohdennettu hoito (MEK-estäjä) |
| Luuytimen suppressio | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Oksentelua aiheuttava vaikutus | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Seurantakohteet | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Käsittelysuojaus | Katso valmisteyhteenvedon varoitukset ja varotoimet |

---

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoitus- ja vasta-aihetietoja ei ollut saatavilla tätä raporttia varten. Katso turvallisuustiedot valmisteyhteenvedosta.

**Lääkeyhteisvaikutukset:** Haku tehtiin onnistuneesti ja löytyi yhteensä 266 yhteisvaikutusta. Merkittäviksi (Major) luokiteltuja ovat muun muassa:

- aprepitantti
- deksametasoni
- klaritromysiini
- kobisistaatti
- samarium (153Sm) leksidronaami

Kohtalaisiksi (Moderate) luokiteltuja ovat muun muassa simetidiini, klotrimatsoli, mikonatsoli, naltreksoni, tikagrelori, kiniini ja ivakaftori.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelu:**
- Ennuste perustuu yksinomaan TxGNN-malliin (taso L5): aineistossa ei ole yhtään kliinistä tutkimusta tai julkaisua. Aivoihin pääsy on selvittämättä.

<!-- review:begin fi-lic-20261106-cobimetinib-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Lisäksi lääkkeen myyntilupa Suomessa on peruutettu ja aivoihin pääsy on selvittämättä.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-cobimetinib-1 -->

**Jatkoa varten tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (Fimea), jotka estävät turvallisuusseulonnan jatkamisen
- Vaikutusmekanismin (MOA) tiedot DrugBankista
- Prekliiniset tiedot MEK-eston vaikutuksesta ALS-malleissa
- Selvitys kobimetinibin veri-aivoesteen läpäisystä
- Kirjallisuus- ja tutkimusrekisterihaku ALS:n ja MEK-estäjien yhteydestä
- Arvio lääkkeen saatavuudesta Suomessa

<!-- review:begin fi-lic-20261106-cobimetinib-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Arvio lääkkeen saatavuudesta Suomessa, koska myyntilupa on peruutettu” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-cobimetinib-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi lääkkeen myyntilupa Suomessa on peruutettu ja a” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”koska myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Cotellic (EMEA/H/C/003960) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Cotellic (cobimetinib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c387579e-cee0-4334-bd1e-73f93ac1bde6) |
| 2026-12-25 | Cotellic-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Cotellic — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/cotellic-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

