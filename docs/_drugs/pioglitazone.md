---
layout: default
title: Pioglitazone
parent: Pelkkä mallin ennuste (L5)
nav_order: 346
drugbank_id: DB01132
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Pioglitazone: ennustettu uusi käyttöaihe Opsismodysplasia (näytön taso L5). Alkuperäinen käyttöaihe: Tyypin 2 diabetes"
monitor_inn: "PIOGLITAZONE"
predicted_indications: ["opsismodysplasia", "focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
---

# Pioglitazone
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

## Pioglitatsoni: Tyypin 2 diabeteksesta opsismodysplasiaan
{: .text-alpha }

## Yhteenveto

Pioglitatsoni on PPAR-gamma-agonisti, jota on alun perin käytetty tyypin 2 diabeteksen hoitoon.
TxGNN-malli ennustaa sen voivan tehota **opsismodysplasiaan** (harvinainen luuston kehityshäiriö), mutta ennusteen tueksi ei ole **yhtään kliinistä tutkimusta eikä kohdennettua kirjallisuutta**. Ennuste perustuu pelkästään mallin laskemaan pisteeseen.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Tyypin 2 diabetes |
| Ennustettu uusi käyttöaihe | Opsismodysplasia |
| TxGNN-ennusteen pistemäärä | 0,9959 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 6/6) |
| Myyntilupien määrä | 6 (voimassa: 6) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste voisi olla perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Pioglitazone (epävirallinen käännös): ”ACTOS on tiatsolidiinidioni, jonka vaikutusmekanismi edellyttää insuliinin läsnäoloa. ACTOS vähentää insuliiniresistenssiä ääreiskudoksissa ja maksassa, mikä lisää insuliinista riippuvaista glukoosin hyödyntämistä ja vähentää maksan glukoosintuotantoa. […] Pioglitatsoni ei ole insuliinin eritystä lisäävä aine.” Englanninkielinen alkuteksti: "ACTOS is a thiazolidinedione that depends on the presence of insulin for its mechanism of action. ACTOS decreases insulin resistance in the periphery and in the liver resulting in increased insulin-dependent glucose disposal and decreased hepatic glucose output. […] Pioglitazone is not an insulin secretagogue." ([DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c), versio 2025-03-28; haettu 2026-11-19). Tunnetun lääkeluokan perusteella pioglitatsoni on PPAR-gamma-agonisti, joka parantaa insuliiniherkkyyttä.

Opsismodysplasia on harvinainen luuston kehityshäiriö, jonka aiheuttaa INPPL1-geenin (SHIP2) toiminnan menetys. Tämä vaikuttaa PI3K- ja insuliinisignalointiin. Tästä voidaan päätellä löyhä yhteys pioglitatsonin insuliinisignalointiin vaikuttavaan toimintaan, mutta varsinaista mekanistista tai kliinistä näyttöä yhteydestä ei ole.

Alkuperäinen käyttöaihe (tyypin 2 diabetes) ja ennustettu uusi käyttöaihe ovat taudinkuvaltaan hyvin kaukana toisistaan, joten ennusteen uskottavuus on toistaiseksi spekulatiivinen.

---

## Kliinisen tutkimuksen näyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Tällä hetkellä ei ole saatavilla aiheeseen liittyvää kirjallisuutta opsismodysplasian osalta.

---

## Muut mallin ennustamat käyttöaiheet

Aineistossa on myös muita ennusteita, joista yhdellekään ei ole kliinistä tutkimusnäyttöä. Kaikkien näytön taso on L5 ja suositus Hold.

| Sija | Sairaus | TxGNN-pistemäärä | Huomio |
|------|------|------|------|
| 2 | Paikallinen jäykkä raaja -oireyhtymä | 0,9950 | Autoimmuuni, GABA-erginen häiriö; ei suoraa yhteyttä |
| 3 | Klassinen stiff person -oireyhtymä | 0,9950 | Autoimmuuni; vain teoreettinen PPAR-gamma-immunomodulaatio |
| 4 | Tiamiinille vastaava toimintahäiriöoireyhtymä | 0,9948 | Yhteys spekulatiivinen |
| 5 | Lääkkeen aiheuttama paikallinen lipodystrofia | 0,9930 | PPAR-gamma-adipogeneesi teoreettisesti relevantti, hyöty todentamatta |
| 6 | Sentrifugaalinen lipodystrofia | 0,9926 | Harvinainen, paikallinen; ei näyttöä |
| 7 | Paineen aiheuttama paikallinen lipoatrofia | 0,9924 | Mekaaninen prosessi; ei tukevaa dataa |
| 8 | Idiopaattinen paikallinen lipodystrofia | 0,9919 | Etiologia epäselvä; ei näyttöä |
| 9 | Haiman agenesia | 0,9918 | Ks. alla |

Haiman agenesian (sija 9) osalta haetut 7 julkaisua (mm. PMID [20859539](https://pubmed.ncbi.nlm.nih.gov/20859539/), [23680744](https://pubmed.ncbi.nlm.nih.gov/23680744/)) käsittelevät tyypin 2 diabetesta ja tiatsolidiinidionien yleistä farmakologiaa, eivät haiman agenesiaa. Ne kuvaavat lääkkeen tunnettua käyttöaihetta, eivät uudelleenkäyttönäyttöä. Pioglitatsoni vaatii jäännösinsuliinintuotantoa, eikä se voi korvata puuttuvaa insuliinia; hoitostandardi on insuliini.

---

## Myyntiluvat Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000285 | Actos | pioglitazone hydrochloride | Diabetes Mellitus, Type 2 | Voimassa |
| EMEA/H/C/000655 | Competact | pioglitazone; metformin hydrochloride | Diabetes Mellitus, Type 2 | Voimassa |
| EMEA/H/C/000680 | Tandemact | pioglitazone; glimepiride | Diabetes Mellitus, Type 2 | Voimassa |
| EMEA/H/C/002178 | Incresync | alogliptin; pioglitazone | Diabetes Mellitus, Type 2 | Voimassa |
| EMEA/H/C/002277 | Pioglitazone Accord | pioglitazone hydrochloride | Diabetes Mellitus, Type 2 | Voimassa |
| EMEA/H/C/002324 | Pioglitazone Actavis | pioglitazone hydrochloride | Diabetes Mellitus, Type 2 | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

Myyntiluvat ja niiden tila ovat yllä olevassa taulukossa.

<!-- review:begin fi-lic-20261106-pioglitazone-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kaikki kuusi myyntilupaa on peruutettu; voimassa olevia lupia ei ole. Viides taulukon ulkopuolinen lupa: Incresync (EMEA/H/C/002178, Takeda Pharma A/S), myös peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-pioglitazone-1 -->

---

<!-- review:begin fi-lsmpc-20261225-pioglitazone-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Actos-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000285), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Pioglitatsonin käyttöaihe on tyypin 2 diabetes mellituksen toisen tai kolmannen linjan hoito alla kuvatun mukaisesti:
> Monoterapiana
> - kun aikuispotilaan (etenkin ylipainoisen) diabetestasapainoa ei saada hallintaan ruokavaliohoidon ja liikunnan avulla eikä metformiinia voida käyttää vasta-aiheiden tai haittavaikutusten vuoksi.

Lähde: [Actos — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/actos-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000285; valmistetiedot päivitetty 28/08/2023; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-pioglitazone-1 -->

## Turvallisuushuomioita

Lääkevalmisteyhteenvedon varoituksia ja vasta-aiheita ei ole saatavilla tässä aineistossa. Tarkista turvallisuustiedot valmisteyhteenvedosta.

**Tietämysgraafiin perustuvat mahdolliset vasta-aiheet** (ei valmisteyhteenvedon tekstiä): munuaissairaus, maksasairaus, sappirakon sairaus, sydämen vajaatoiminta, aivolisäkkeen vajaatoiminnat (mm. hypopituitarismi, kasvuhormonin puutos, Sheehanin oireyhtymä), hypogonadotrooppinen hypogonadismi (mm. Kallmannin oireyhtymä), kateenkorvan sairaus, lisämunuaiskuoren vajaatoiminta (Addisonin tauti) ja infektiosairaudet.

**Yhteisvaikutukset:** Aineistossa on 100 yhteisvaikutusta; esimerkkejä:
- Kohtalainen: abirateroni, alpelisibi, asetatsoliamidi, hydrokortisoni, hydroklooritiatsidi, formoteroli, salbutamoli, epinefriini, fenyyliefriini, pseudoefedriini, etanoli
- Lievä: nifedipiini, etinyyliestradioli, lipoehappo, paikalliset kortikosteroidit (esim. hydrokortisoni, alklometasoni, amsinonidi), aminoglutetimidi

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold**

**Perustelut:**
- Ennusteet perustuvat vain TxGNN-mallin pisteisiin; kliinistä tutkimusta tai kohdennettua kirjallisuutta ei ole, ja mekanistiset yhteydet ovat spekulatiivisia.

<!-- review:begin fi-lic-20261106-pioglitazone-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ennusteet perustuvat vain TxGNN-mallin pisteisiin; kliinistä tutkimusta tai kohdennettua kirjallisuutta ei ole, ja mekanistiset yhteydet ovat spekulatiivisia. Lisäksi Suomessa ei ole voimassa olevia myyntilupia.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-pioglitazone-2 -->

**Etenemiseksi tarvitaan:**
- Vaikutusmekanismin tiedot (MOA) esimerkiksi DrugBankista
- Valmisteyhteenvedon turvallisuustiedot Fimeasta (estää turvallisuusarvioinnin etenemisen)
- Prekliiniset tai mekanistiset tutkimukset opsismodysplasian (INPPL1/SHIP2) ja PPAR-gamma-reitin yhteydestä
- Arvio myyntiluvan uudelleenhakemisen tai tutkimuskäytön edellytyksistä
- Sydämen vajaatoimintaan ja muihin graafipohjaisiin vasta-aiheisiin liittyvä riskiarvio

<!-- review:begin fi-lic-20261106-pioglitazone-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Arvio myyntiluvan uudelleenhakemisen tai tutkimuskäytön edellytyksistä, koska kaikki luvat on peruutettu” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-pioglitazone-3 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Kaikki kuusi myyntilupaa on peruutettu; voimassa olevia lupia ei ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi Suomessa ei ole voimassa olevia myyntilupia” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”koska kaikki luvat on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Incresync (EMEA/H/C/002178): voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 5 myyntilupaa (Actos (EMEA/H/C/000285), Pioglitazone Accord (EMEA/H/C/002277), Pioglitazone Actavis (EMEA/H/C/002324), Tandemact (EMEA/H/C/000680), Competact (EMEA/H/C/000655)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c) |
| 2026-12-25 | Actos-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Actos — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/actos-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

