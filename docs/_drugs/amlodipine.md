---
layout: default
title: Amlodipine
parent: Pelkkä mallin ennuste (L5)
nav_order: 31
drugbank_id: DB00381
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Amlodipine: ennustettu uusi käyttöaihe Aivorunkoinfarkti (näytön taso L5). Alkuperäinen käyttöaihe: Verenpainetauti (hypertensio)"
monitor_inn: "AMLODIPINE"
predicted_indications: ["brain stem infarction", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "cerebral artery occlusion", "Braddock syndrome", "MRI defined brain infarct", "ABri amyloidosis", "intracerebral hemorrhage"]
---

# Amlodipine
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

## Amlodipiini: Verenpainetaudista aivorunkoinfarktiin
{: .text-alpha }

## Yhden virkkeen yhteenveto

Amlodipiini on kalsiumkanavan salpaaja, jota on käytetty verenpainetaudin hoitoon. TxGNN-malli ennustaa sen voivan tehota **aivorunkoinfarktiin**. Tälle indikaatiolle ei kuitenkaan löytynyt yhtään kliinistä tutkimusta eikä julkaisua, joten ennuste perustuu pelkkään mallipäättelyyn (**0 kliinistä tutkimusta** ja **0 julkaisua**).

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen indikaatio | Verenpainetauti (hypertensio) |
| Ennustettu uusi indikaatio | Aivorunkoinfarkti |
| TxGNN-ennusteen pistemäärä | 0,9994 |
| Näytön taso | L5 (vain mallin ennuste) |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 8/8) |
| Myyntilupien määrä | 8 (voimassa: 8) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Amlodipine (epävirallinen käännös): ”Amlodipiini on dihydropyridiiniryhmän kalsiumantagonisti (kalsiumioniantagonisti tai hitaiden kanavien salpaaja), joka estää kalsiumionien transmembraanista sisäänvirtausta verisuonten sileään lihakseen ja sydänlihakseen. Kokeelliset tiedot viittaavat siihen, että amlodipiini sitoutuu sekä dihydropyridiini- että ei-dihydropyridiinisitoutumiskohtiin.” Englanninkielinen alkuteksti: "Amlodipine is a dihydropyridine calcium antagonist (calcium ion antagonist or slow-channel blocker) that inhibits the transmembrane influx of calcium ions into vascular smooth muscle and cardiac muscle. Experimental data suggest that amlodipine binds to both dihydropyridine and nondihydropyridine binding sites." ([DailyMed: Sdamlo (amlodipine) prescribing information, Pangea Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=886a7f97-60a4-4206-a6c7-5206069ed487), versio 2026-09-28; haettu 2026-11-19). Tunnetun tiedon perusteella amlodipiini on dihydropyridiinityyppinen kalsiumkanavan salpaaja. Sen teho verenpainetaudissa on osoitettu, ja mekanistisesti se voi soveltua aivoinfarktin uusiutumisen ehkäisyyn.

Verenpaineen lasku voi pienentää uusien aivoverenkiertohäiriöiden riskiä, ja tämä on ennusteen looginen yhteys alkuperäiseen indikaatioon. Tälle nimenomaiselle sairaudelle ei kuitenkaan löytynyt tutkimuksia tai kirjallisuutta. Ennuste on siksi hypoteesi eikä todennettu havainto. Sairauksien samankaltaisuutta alkuperäiseen indikaatioon ei ole vielä arvioitu.

---

## Kliininen tutkimusnäyttö

Tällä hetkellä aivorunkoinfarktiin liittyviä kliinisiä tutkimuksia ei ole rekisteröity.

---

## Kirjallisuusnäyttö

Tällä hetkellä aiheeseen liittyvää kirjallisuutta ei ole saatavilla.

---

## Muut ennusteet, joille löytyi näyttöä

Aivorunkoinfarkti on mallin korkeimmin pisteyttämä ennuste, mutta kokonaisuuden kannalta on hyödyllistä tuntea myös muut ennusteet, joille löytyi näyttöä.

| Ennustettu indikaatio | Näytön taso | Keskeinen näyttö | Päätös |
|------|------|------|------|
| Aivoverenvuoto (intracerebral hemorrhage) | L1 | Vaiheen 3 TRIDENT-tutkimus ([NCT02699645](https://clinicaltrials.gov/study/NCT02699645), 1 671 osallistujaa, valmistunut). Tutkimuksessa verrattiin kolmen pieniannoksisen verenpainelääkkeen kiinteää yhdistelmävalmistetta (sisältää amlodipiinia) tavanomaiseen hoitoon. Tulokset on julkaistu 2026 ([PMID 42019018](https://pubmed.ncbi.nlm.nih.gov/42019018/), NEJM). Lisäksi meneillään on rekrytoiva tutkimus [NCT07458880](https://clinicaltrials.gov/study/NCT07458880). | Proceed with Guardrails |
| Aivovaltimon tukos | L3 | Prekliinistä näyttöä infarktikoon pienenemisestä ja neuroprotektiosta. TRIDENT-osatutkimukset keskeytettiin hyvin pienillä osallistujamäärillä. | Research Question |
| Keuhkoverenpainetauti (keuhkosairaus tai hypoksia) | L4 | Pääosin prekliinistä tai epäsuoraa näyttöä. Vasodilataattorit voivat heikentää ventilaation ja perfuusion suhdetta hypoksisessa keuhkossa. | Hold |
| Maligni renovaskulaarinen hypertensio | L4 | Vain kaksi lapsipotilaiden tapausselostetta. Kyseessä on pikemminkin nykyisen verenpaineindikaation laajennus kuin uusi käyttöaihe. | Hold |

Muut ennusteet (mm. pahanlaatuinen hypertensiivinen munuaissairaus, Braddockin oireyhtymä, MRI:llä todettu aivoinfarkti, ABri-amyloidoosi sekä monitekijäisen mekanismin keuhkoverenpainetauti) perustuvat vain mallin ennusteeseen ilman tutkimusnäyttöä.

---

## Suomen markkinatiedot

Myyntiluvat ja niiden tila ovat alla olevassa taulukossa. Lääkemuotoa ei ole ilmoitettu. Luvat ovat EU:n keskitettyjä myyntilupia (EMEA), ja tuotteet ovat amlodipiinin yhdistelmävalmisteita.

<!-- review:begin fi-lic-20261201s-amlodipine-1 -->

> **Tarkistuskorjaus (2026-12-01)**: Alun perin tässä luki: ”Kaikki 8 myyntilupaa 8:sta on voimassa, ja valmiste on markkinoilla.” Kiinteät myyntilupien määrät ja tilat poistettiin (tarkistus 2026-12-01), koska ne muuttuvat EMA:n viikoittain päivittyvien tietojen mukana; ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Kansallisia myyntilupia (Fimea) ei ole näissä tiedoissa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261201s-amlodipine-1 -->

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000716 | Exforge | valsartan; amlodipine (as amlodipine besilate) | Hypertension | Voimassa |
| EMEA/H/C/000774 | Copalia | valsartan; amlodipine (as amlodipine besilate) | Hypertension | Voimassa |
| EMEA/H/C/000776 | Dafiro | amlodipine; valsartan | Hypertension | Voimassa |
| EMEA/H/C/001068 | Exforge HCT | valsartan; hydrochlorothiazide; amlodipine besilate | Hypertension | Voimassa |
| EMEA/H/C/001159 | Copalia HCT | amlodipine; valsartan; hydrochlorothiazide | Hypertension | Voimassa |
| EMEA/H/C/001160 | Dafiro HCT | valsartan; hydrochlorothiazide; amlodipine besilate | Hypertension | Voimassa |
| EMEA/H/C/001224 | Twynsta | telmisartan; amlodipine | Hypertension | Voimassa |
| EMEA/H/C/004037 | Amlodipine / Valsartan Mylan | amlodipine besilate; valsartan | Hypertension | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoituksia ja vasta-aiheita ei ollut tähän raporttiin koottujen tietojen joukossa. Niiden tarkistaminen valmisteyhteenvedosta on tarpeen ennen jatkoa.

- **Tietämysgraafiin perustuvat mahdolliset vasta-aiheet** (TxGNN/PrimeKG, ei lääkevalmisteen virallista tekstiä): maksan vajaatoiminta ja maksasairaudet, munuaissairaus, haimatulehdus, sappirakkosairaus, kilpirauhasen vajaatoiminta ja myksedeema, angioedeema (myös perinnöllinen ja ACE:n/RAAS:n salpaajan aiheuttama), systeeminen lupus erythematosus, lihassairaudet (myopatia), familiaalinen jaksoittainen halvaus, kaliumin puutos, diabetes ja diabeettinen ketoasidoosi, neutropenia ja agranulosytoosi, hypotensio, lisäkilpirauhasen liikatoiminta sekä osteitis fibrosa.
- **Lääkeyhteisvaikutukset:** tietoja on yhteensä 100 yhteisvaikutuksesta. Esimerkkejä keskivaikeiksi (Moderate) luokitelluista: hydrokortisoni, deksametasoni, betametasoni, budesonidi, aprepitantti, asetyylisalisyylihappo, bupropioni, klaritromysiini, klotrimatsoli, kanagliflotsiini, dapagliflotsiini sekä useat kalsiumvalmisteet.
- **Kirjallisuudessa havaitut turvallisuussignaalit:** tapausselostuksia amlodipiinin yliannostuksesta (ei-kardiogeeninen keuhkopöhö, alveolaarinen verenvuoto) sekä angioedeemasta. Lisäksi yksi tapaus, jossa amlodipiini voi estää hypoksista keuhkoverisuonten supistumista ja heikentää hapetusta yhdenkeuhkoventilaation aikana.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Aivorunkoinfarktille ei löytynyt kliinisiä tutkimuksia eikä kirjallisuutta, joten ennuste on pelkkä mallin tuottama hypoteesi (L5).
- Sukulaisindikaatio, aivoverenvuodon uusiutumisen ehkäisy, on huomattavasti vahvemmin tuettu (L1, TRIDENT). Siinä hyöty tulee kuitenkin kolmen lääkkeen kiinteästä yhdistelmästä, eikä sitä voi kohdistaa pelkästään amlodipiinille.

<!-- review:begin fi-lic-20261106-amlodipine-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Aivorunkoinfarktille ei löytynyt kliinisiä tutkimuksia eikä kirjallisuutta, joten ennuste on pelkkä mallin tuottama hypoteesi (L5). Lisäksi kaikki Suomen myyntiluvat on peruttu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-amlodipine-1 -->

**Jatkoon tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (tämä on estävä tietopuute turvallisuusseulonnalle)
- Tarkat vaikutusmekanismitiedot
- Systemaattinen kirjallisuushaku aivorunkoinfarktista ja amlodipiinista
- TRIDENT-tutkimuksen vuoden 2026 tulosten tarkistus alkuperäisjulkaisusta (vaikutuksen suuruus ja turvallisuus), jos aivoverenvuodon ehkäisyn suuntaa tutkitaan
- Arvio siitä, onko Suomessa saatavilla voimassa olevaa amlodipiinivalmistetta, ja sairauksien samankaltaisuuden sekä antoreitin soveltuvuuden arviointi

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi kaikki Suomen myyntiluvat on peruttu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Sdamlo (amlodipine) prescribing information, Pangea Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=886a7f97-60a4-4206-a6c7-5206069ed487) |
| 2026-12-01 | „Kaikki 8 myyntilupaa 8:sta on voimassa, ja valmiste on markkinoilla.“ → „Myyntiluvat ja niiden tila ovat alla olevassa taulukossa.“ | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

