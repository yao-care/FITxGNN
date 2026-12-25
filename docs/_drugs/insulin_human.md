---
layout: default
title: Insulin Human
parent: Pelkkä mallin ennuste (L5)
nav_order: 234
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "INSULIN HUMAN"
predicted_indications: ["autoimmune oophoritis", "classic stiff person syndrome", "focal stiff limb syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "pancreatic agenesis", "idiopathic localized lipodystrophy"]
description: "Insulin Human: ennustettu uusi käyttöaihe Autoimmune oophoritis (näytön taso L5). Alkuperäinen käyttöaihe: Diabetes Mellitus"
---

# Insulin Human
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

## Insulin Human: Autoimmune oophoritis
{: .text-alpha }

## Yhteenveto

Ihmisinsuliinia on käytetty diabeteksen (Diabetes Mellitus) hoitoon.
TxGNN-malli ennustaa sen voivan olla tehokas **autoimmuuniooforiitin** hoidossa (pistemäärä 0,9984),
mutta ennusteen tueksi ei ole **yhtään kliinistä tutkimusta eikä julkaisua**. Ennuste on pelkkä tietämysgraafipohjainen laskennallinen päätelmä.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Diabetes Mellitus |
| Ennustettu uusi käyttöaihe | Autoimmune oophoritis |
| TxGNN-ennustepistemäärä | 0.9984 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 5/5) |
| Myyntilupien määrä | 5 (voimassa: 5) |
| Suositeltu päätös | Hold (pidätetään) |

---

## Miksi ennuste voisi olla perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Insulin Human (epävirallinen käännös): ”Glukoosiaineenvaihdunnan säätely on insuliinien, mukaan lukien HUMULIN R U-500, ensisijainen vaikutus. Insuliinit alentavat veren glukoosipitoisuutta stimuloimalla glukoosin perifeeristä soluunottoa luustolihaksiin ja rasvakudokseen sekä estämällä maksan glukoosintuotantoa.” Englanninkielinen alkuteksti: "Regulation of glucose metabolism is the primary activity of insulins, including HUMULIN R U-500. Insulins lower blood glucose by stimulating peripheral glucose uptake by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Humulin R U-500 Kwikpen (insulin human) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60e8dd0-1d48-4dc9-87fd-e14675255e8c), versio 2026-07-01; haettu 2026-11-19). Tiedetään, että ihmisinsuliini on diabeteksen hoidossa vakiintunut hormonikorvaushoito.

Mahdollinen yhteys on insuliinisignalointi munasarjan granuloosa- ja teekasoluissa. Autoimmuuniooforiitti esiintyy usein autoimmuunien polyendokriinisten oireyhtymien yhteydessä, joihin kuuluu myös tyypin 1 diabetes. Tämä voi selittää korkean graafiassosiaation.

Todennäköisempää on kuitenkin, että kyse on **liitännäissairauksista johtuvasta artefaktasta**, ei hoidollisesta perusteesta: insuliini ei hoitaisi taustalla olevaa autoimmuuniprosessia.

### Muut ennustetut käyttöaiheet

Tiedoissa on yhteensä 10 ennustetta, ja kaikilla on näytön taso L5 (yhdellä L4) ja suositus Hold. Yksikään ei ole läpäissyt seulontavaihetta S0.

| Sija | Sairaus | Pistemäärä | Taso | Arvio |
|------|------|------|------|------|
| 1 | Autoimmuuniooforiitti | 0,9984 | L5 | Todennäköisesti liitännäissairausartefakta |
| 2 | Klassinen jäykän ihmisen oireyhtymä | 0,9981 | L5 | Anti-GAD65-autoimmuniteetti ja diabetes; ei hoidollista perustetta |
| 3 | Paikallinen jäykän raajan oireyhtymä | 0,9981 | L5 | Sama kuin edellä |
| 4 | Tiamiinille vastaava toimintahäiriöoireyhtymä | 0,9980 | L5 | Insuliini hoitaa vain diabeteskomponenttia; ei uutta käyttöaihetta |
| 5 | Opsismodysplasia | 0,9979 | L5 | INPPL1 (SHIP2) säätelee insuliinisignalointia; spekulatiivinen |
| 6 | Lääkkeen aiheuttama paikallinen lipodystrofia | 0,9972 | L5 | Insuliini on tunnettu aiheuttaja; todennäköisesti virheellinen positiivinen |
| 7 | Sentrifugaalinen lipodystrofia | 0,9970 | L5 | Löyhä teoreettinen yhteys |
| 8 | Paineen aiheuttama paikallinen lipoatrofia | 0,9970 | L5 | Todennäköisesti lipodystrofialuokan artefakta |
| 9 | Haiman agenesia | 0,9970 | L4 | Insuliinikorvaus on perusteltua, mutta kattuu jo nykyisellä diabetesindikaatiolla |
| 10 | Idiopaattinen paikallinen lipodystrofia | 0,9968 | L5 | Ei tuettua hoidollista perustetta |

---

## Kliiniset tutkimukset

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Tällä hetkellä ei ole saatavilla aiheeseen liittyvää kirjallisuutta.

<!-- review:begin fi-lic-20261106-insulin_human-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kaikki viisi myyntilupaa on peruutettu, eikä voimassa olevia lupia ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-insulin_human-1 -->

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000201 | Insuman | Insulin human | Diabetes Mellitus | Voimassa |
| EMEA/H/C/000427 | Actraphane | Insulin human | Diabetes Mellitus | Voimassa |
| EMEA/H/C/000428 | Mixtard | Insulin human | Diabetes Mellitus | Voimassa |
| EMEA/H/C/000441 | Insulatard | Insulin human | Diabetes Mellitus | Voimassa |
| EMEA/H/C/000442 | Protaphane | Insulin human | Diabetes Mellitus | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-insulin_human-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Actraphane-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000427), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Actraphane on tarkoitettu diabetes mellituksen hoitoon.

Lähde: [Actraphane — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/actraphane-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000427; valmistetiedot päivitetty 02/02/2024; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-insulin_human-1 -->

## Turvallisuusnäkökohdat

**Lääkeyhteisvaikutukset:** Yhteisvaikutushaussa löytyi yhteensä 100 yhteisvaikutusta. Alla on luettelo 20 ensimmäisestä, jotka sisältyvät tähän raporttiin koottuihin tietoihin. Valtaosa on tasoa kohtalainen (Moderate), kaksi on lievää (Minor).

- **Sympatomimeetit:** fenyyliefriini, pseudoefedriini, adrenaliini, salbutamoli
- **Beetasalpaaja:** asebutololi
- **Muut diabeteslääkkeet:** albiglutidi, alogliptiini, metformiini, pioglitatsoni
- **Hormonit:** etinyyliestradioli, estradiol, hydrokortisoni
- **Muut:** asetatsoliamidi, doksisykliini, etanoli, hydroklooritiatsidi, alpelisibi, benatsepriili
- **Lievät (Minor):** paikallisesti käytettävä hydrokortisoni, paikallisesti käytettävä alklometasoni

Muiden turvallisuustietojen osalta katso valmisteyhteenveto.

Lisäksi ennusteisiin liittyy periaatteellinen turvallisuushuomio: insuliini aiheuttaa itse paikallista lipodystrofiaa (lipohypertrofiaa ja lipoatrofiaa) pistoskohdissa, joten sen käyttö lipodystrofioiden hoitoon olisi periaatteessa ongelmallista.

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold (pidätetään)**

**Perustelut:**
- Ennusteiden tueksi ei ole kliinisiä tutkimuksia eikä julkaisuja, ja korkeat TxGNN-pistemäärät selittyvät todennäköisesti liitännäissairauksilla tai insuliinin haittavaikutuksilla, ei hoidollisella mekanismilla.

<!-- review:begin fi-lic-20261106-insulin_human-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ennusteiden tueksi ei ole kliinisiä tutkimuksia eikä julkaisuja, ja korkeat TxGNN-pistemäärät selittyvät todennäköisesti liitännäissairauksilla tai insuliinin haittavaikutuksilla, ei hoidollisella mekanismilla. / Suomessa ei ole voimassa olevaa myyntilupaa, ja vaikutusmekanismia sekä valmisteyhteenvedon varoituksia ja vasta-aiheita koskevat tiedot puuttuvat (puute on merkitty estäväksi turvallisuusseulonnan kannalta).” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-insulin_human-2 -->

**Jatkoon etenemiseksi tarvitaan:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankinta Fimean sivustolta
- Vaikutusmekanismitietojen täydentäminen DrugBankista
- Systemaattinen kirjallisuushaku ennustetuista sairauksista, ensisijaisesti autoimmuuniooforiitista
- Ennusteiden erottelu todellisiin uudelleenkäyttömahdollisuuksiin ja liitännäissairaus- tai haittavaikutusartefakteihin
- Reittiyhteensopivuuden ja annosmuotojen selvitys (tiedot puuttuvat)

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Kaikki viisi myyntilupaa on peruutettu, eikä voimassa olevia lupia ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Suomessa ei ole voimassa olevaa myyntilupaa, ja vaikutusmekanismia sekä valmisteyhteenvedon varoituksia ja vasta-aiheita koskevat tiedot puu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Humulin R U-500 Kwikpen (insulin human) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60e8dd0-1d48-4dc9-87fd-e14675255e8c) |
| 2026-12-25 | Actraphane-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Actraphane — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/actraphane-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

