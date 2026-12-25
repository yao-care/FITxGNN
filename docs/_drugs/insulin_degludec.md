---
layout: default
title: Insulin Degludec
parent: Pelkkä mallin ennuste (L5)
nav_order: 230
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "INSULIN DEGLUDEC"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome"]
description: "Insulin Degludec: ennustettu uusi käyttöaihe Autoimmune oophoritis (näytön taso L5). Alkuperäinen käyttöaihe: Diabetes Mellitus"
---

# Insulin Degludec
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

## Insulin Degludec: Autoimmune oophoritis
{: .text-alpha }

## Yhteenveto

Insulindegludek on pitkävaikutteinen perusinsuliinianalogi, jota on alun perin käytetty diabeteksen (diabetes mellitus) hoitoon. TxGNN-malli ennustaa sen sopivan **tyypin 1 diabeteksen** hoitoon. Ennusteen tukena on tällä hetkellä **40 kliinistä tutkimusta** ja **20 julkaisua**. Käyttöaihe on kuitenkin hyvin lähellä alkuperäistä käyttöaihetta, joten kyse on pikemminkin nykyisen käytön vahvistumisesta kuin aidosta lääkkeen uudelleenkäytöstä.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Diabetes Mellitus; Diabetes Mellitus, Type 2 |
| Ennustettu uusi käyttöaihe | Autoimmune oophoritis |
| TxGNN-ennustepistemäärä | 0.9923 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 3/3) |
| Myyntilupien määrä | 3 (voimassa: 3) |
| Suositeltu päätös | Proceed with Guardrails (eteneminen suojatoimin) |

---

## Miksi ennuste on perusteltu?

Insulindegludek on pitkävaikutteinen perusinsuliinianalogi, joka aktivoi insuliinireseptorin ja korvaa elimistön puutteellisen oman insuliinin. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Insulin Degludec (epävirallinen käännös): ”Insuliinin, mukaan lukien TRESIBA, ensisijainen vaikutus on glukoosiaineenvaihdunnan säätely. Insuliini ja sen analogit alentavat veren glukoosipitoisuutta stimuloimalla glukoosin perifeeristä soluunottoa erityisesti luustolihaksiin ja rasvakudokseen sekä estämällä maksan glukoosintuotantoa.” Englanninkielinen alkuteksti: "The primary activity of insulin, including TRESIBA, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17), versio 2024-02-22; haettu 2026-11-19).

Tyypin 1 diabetes on alkuperäisen käyttöaiheen (diabetes mellitus) alatyyppi, jossa elimistö ei tuota insuliinia riittävästi. Insuliinikorvaushoito on siksi suoraan perusteltua, ja korkea ennustepistemäärä on tämän mukainen. Käyttö on merkinnän mukaista tai hyvin lähellä sitä.

Huomioitavaa: muut aineiston ennusteet (autoimmuuni munasarjatulehdus, opsismodysplasia, tiamiinille vastaava oireyhtymä, jäykän ihmisen oireyhtymä ja sen paikallinen muoto) perustuvat vain mallin ennusteeseen. Niistä ei löytynyt kliinisiä tutkimuksia eikä julkaisuja (näytön taso L5, päätös Hold), eikä niille ole suoraa insuliinin hoidollista perustetta.

---

## Kliininen tutkimusnäyttö

Tyypin 1 diabetekseen liittyviä tutkimuksia löytyi 40. Alla on 10 olennaisinta, joissa degludek on tutkimuslääke tai vertailuhoito.

| Tutkimusnumero | Vaihe | Tila | Osallistujia | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT02034513](https://clinicaltrials.gov/study/NCT02034513) | Vaihe 3 | Valmistunut | 501 | SWITCH 1: degludekin ja glargiinin turvallisuus ja teho tyypin 1 diabeteksessa, ateriainsuliinina aspart (ristikkäisasetelma) |
| [NCT00978627](https://clinicaltrials.gov/study/NCT00978627) | Vaihe 3 | Valmistunut | 548 | Degludek/aspart (IDegAsp) vs. detemir + aspart tyypin 1 diabeteksessa, jatkovaihe pitkäaikaisturvallisuudelle |
| [NCT01835431](https://clinicaltrials.gov/study/NCT01835431) | Vaihe 3 | Valmistunut | 362 | Degludek/aspart vs. detemir lapsilla ja nuorilla, joilla on tyypin 1 diabetes |
| [NCT02500706](https://clinicaltrials.gov/study/NCT02500706) | Vaihe 3 | Valmistunut | 1108 | Nopeavaikutteinen aspart vs. NovoRapid yhdessä degludekin kanssa aikuisilla |
| [NCT02670915](https://clinicaltrials.gov/study/NCT02670915) | Vaihe 3 | Valmistunut | 834 | Nopeavaikutteinen aspart vs. NovoRapid yhdessä degludekin kanssa lapsilla ja nuorilla |
| [NCT05463744](https://clinicaltrials.gov/study/NCT05463744) | Vaihe 3 | Valmistunut | 692 | Viikoittainen efsitora alfa vs. degludek tyypin 1 diabeteksessa (degludek vertailuhoitona) |
| [NCT01569841](https://clinicaltrials.gov/study/NCT01569841) | Vaihe 3 | Valmistunut | 24 | Degludekin ja glargiinin vertailu jatkuvalla glukoosiseurannalla |
| [NCT00612040](https://clinicaltrials.gov/study/NCT00612040) | Vaihe 2 | Valmistunut | 178 | Kaksi degludekin formulaatiota vs. glargiini perus-/ateriainsuliinihoidossa, 16 viikkoa |
| [NCT04075513](https://clinicaltrials.gov/study/NCT04075513) | Vaihe 4 | Valmistunut | 343 | Glargiini 300 U/ml vs. degludek 100 U/ml: glukoosipitoisuus tavoitealueella ja vaihtelu |
| [NCT03838783](https://clinicaltrials.gov/study/NCT03838783) | Vaihe 4 | Tuntematon | 30 | Degludek ja jatkuva ihonalainen insuliini-infuusio liikuntaa harrastavilla potilailla |

Aineistossa on lisäksi useita vaiheen 1 farmakodynamiikkatutkimuksia ja kaksi laajaa seurantatutkimusta (NCT02392117, n=1262; NCT05434559, n=475).

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|---------|-----|------|------|---------|
| [37863084](https://pubmed.ncbi.nlm.nih.gov/37863084/) | 2023 | RCT | Lancet | ONWARDS 6: viikoittainen icodec vs. päivittäinen degludek tyypin 1 diabeteksessa |
| [36623517](https://pubmed.ncbi.nlm.nih.gov/36623517/) | 2023 | RCT | Lancet Diabetes Endocrinol | EXPECT: degludek vs. detemir raskaana olevilla tyypin 1 diabetesta sairastavilla naisilla |
| [39270686](https://pubmed.ncbi.nlm.nih.gov/39270686/) | 2024 | RCT | Lancet | QWINT-5: viikoittainen efsitora vs. degludek aikuisilla, ei-huonommuus |
| [36763996](https://pubmed.ncbi.nlm.nih.gov/36763996/) | 2022 | Järjestelmällinen katsaus ja meta-analyysi | Clin Ther | Degludekin teho ja siedettävyys verrattuna muihin pitkävaikutteisiin analogeihin |
| [33662147](https://pubmed.ncbi.nlm.nih.gov/33662147/) | 2021 | Cochrane-katsaus | Cochrane Database Syst Rev | (Ultra)pitkävaikutteiset insuliinianalogit tyypin 1 diabeteksessa |
| [40627908](https://pubmed.ncbi.nlm.nih.gov/40627908/) | 2025 | Järjestelmällinen katsaus ja meta-analyysi | J Diabetes Complications | Degludek vs. efsitora tyypin 1 ja 2 diabeteksessa |
| [29477399](https://pubmed.ncbi.nlm.nih.gov/29477399/) | 2018 | Järjestelmällinen katsaus ja verkosto-meta-analyysi | Value Health | Perusinsuliinihoitojen suhteellinen teho ja turvallisuus aikuisilla |
| [40903851](https://pubmed.ncbi.nlm.nih.gov/40903851/) | 2025 | Kliininen tutkimus (RCT) | Diabetes Obes Metab | Varhainen degludek ja suonensisäinen insuliini diabeettisen ketoasidoosin hoidossa |
| [35147781](https://pubmed.ncbi.nlm.nih.gov/35147781/) | 2022 | Rekisteri-/käytännön aineisto | Acta Diabetol | Raskauden lopputulokset degludekia käyttävillä tyypin 1 diabetesta sairastavilla naisilla |
| [23620200](https://pubmed.ncbi.nlm.nih.gov/23620200/) | 2013 | Katsaus | Drugs | Degludekin ja degludek/aspartin käyttö diabeteksen hoidossa |

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/002498 | Tresiba | insulin degludec | Diabetes Mellitus | Voimassa |
| EMEA/H/C/002499 | Ryzodeg | insulin aspart; insulin degludec | Diabetes Mellitus | Voimassa |
| EMEA/H/C/002647 | Xultophy | insulin degludec; liraglutide | Diabetes Mellitus, Type 2 | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-insulin_degludec-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Tresiba-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/002498), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Aikuisten, nuorten ja 1-vuotiaiden ja sitä vanhempien lasten diabetes mellituksen hoito.

Lähde: [Tresiba — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/tresiba-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/002498; valmistetiedot päivitetty 27/06/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-insulin_degludec-1 -->

## Turvallisuusnäkökohdat

- **Lääkkeiden yhteisvaikutukset:** Yhteisvaikutuksia löytyi yhteensä 100. Esimerkkejä keskivaikeista yhteisvaikutuksista: beetasalpaajat (asebutololi), sympatomimeetit (fenyylefriini, pseudoefedriini, adrenaliini, salbutamoli, formoteroli), metformiini, pioglitatsoni, alogliptiini, albiglutidi, alpelisibi, hydrokortisoni, hydroklooritiatsidi, estradioli, levonorgestreeli, noretisteroni, doksisykliini ja etanoli. Lieviä yhteisvaikutuksia on mm. paikallisesti käytettävillä kortikosteroideilla (hydrokortisoni, alklometasoni). Yhteisvaikutukset liittyvät pääosin verensokeriin vaikuttaviin lääkkeisiin ja hypoglykemian riskiin tai oireiden peittymiseen.

<!-- review:begin fi-lic-20261106-insulin_degludec-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kaikki kolme myyntilupaa on peruutettu, joten voimassa olevaa myyntilupaa ei ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-insulin_degludec-1 -->

Varoituksia ja vasta-aiheita koskevia valmisteyhteenvetotietoja ei ollut käytettävissä. Tarkista ne valmisteyhteenvedosta.

---

## Johtopäätös ja jatkotoimet

**Päätös: Proceed with Guardrails (eteneminen suojatoimin)**

**Perustelut:**
- Tyypin 1 diabeteksen näyttö on vahva: useita valmistuneita vaiheen 3 satunnaistettuja tutkimuksia ja useita RCT-julkaisuja sekä järjestelmällisiä katsauksia. Käyttöaihe on kuitenkin käytännössä merkinnän mukainen, joten kyse ei ole varsinaisesta uudelleenkäytöstä.
- Muut ennustetut käyttöaiheet (rank 2–6) jäävät tasolle Hold, koska niistä ei ole kliinistä näyttöä.

<!-- review:begin fi-lic-20261106-insulin_degludec-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Käyttöaihe on kuitenkin käytännössä merkinnän mukainen, joten kyse ei ole varsinaisesta uudelleenkäytöstä. Kaikki Suomen myyntiluvat on peruutettu, mikä rajoittaa saatavuutta.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-insulin_degludec-2 -->

**Etenemiseksi tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (turvallisuusseulonta ei ole mahdollinen ilman niitä)
- Vaikutusmekanismin tarkka kuvaus
- Hypoglykemian seurantasuunnitelma ja yhteisvaikutusten hallinta erityisesti samanaikaisessa beetasalpaaja- ja sympatomimeettihoidossa

<!-- review:begin fi-lic-20261106-insulin_degludec-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Vaikutusmekanismin tarkka kuvaus / Selvitys valmisteen nykyisestä saatavuudesta ja myyntiluvan tilasta Suomessa (peruutettujen lupien syy ja mahdolliset korvaavat valmisteet)” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-insulin_degludec-3 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Kaikki kolme myyntilupaa on peruutettu, joten voimassa olevaa myyntilupaa ei ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Kaikki Suomen myyntiluvat on peruutettu, mikä rajoittaa saatavuutta” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Selvitys valmisteen nykyisestä saatavuudesta ja myyntiluvan tilasta Suomessa (peruutettujen lupien syy ja mahdolliset korvaavat valmisteet)” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 3 myyntilupaa (Tresiba (EMEA/H/C/002498), Ryzodeg (EMEA/H/C/002499), Xultophy (EMEA/H/C/002647)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17) |
| 2026-12-25 | Tresiba-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Tresiba — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/tresiba-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

