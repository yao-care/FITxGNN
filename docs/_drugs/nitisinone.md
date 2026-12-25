---
layout: default
title: Nitisinone
parent: Pelkkä mallin ennuste (L5)
nav_order: 306
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Nitisinone: ennustettu uusi käyttöaihe Munuaisten tubulusasidoosi (renal tubular acidosis) (näytön taso L5). Alkuperäinen käyttöaihe: Tyrosinemiat"
monitor_inn: "NITISINONE"
predicted_indications: ["renal tubular acidosis", "galactosemia", "serpinopathy with toxic serpin polymerization", "C1 inhibitor deficiency", "glycogen storage disease", "adult polyglucosan body disease", "glycogen storage disease due to glucose-6-phosphatase deficiency", "Griscelli syndrome", "granulomatous disease, chronic, X-linked", "ermine phenotype"]
---

# Nitisinone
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

## Nitisinoni: Tyrosinemiasta munuaisten tubulusasidoosiin
{: .text-alpha }

## Yhden lauseen yhteenveto

Nitisinoni on lääke, jota on alun perin käytetty tyrosinemioiden hoitoon. TxGNN-malli ennustaa sen voivan olla tehokas **munuaisten tubulusasidoosiin (renal tubular acidosis)**. Ennusteen tueksi ei ole tällä hetkellä **yhtään kliinistä tutkimusta eikä julkaisua**, joten ennuste perustuu pelkästään malliin.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Tyrosinemiat |
| Ennustettu uusi käyttöaihe | Munuaisten tubulusasidoosi (renal tubular acidosis) |
| TxGNN-ennustepistemäärä | 0,9996 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 2/2) |
| Myyntilupien määrä | 2 (voimassa: 2) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste voisi olla perusteltu?

Nitisinoni estää tyrosiinin hajotuksessa toimivaa 4-hydroksifenyylipyruvaattidioksigenaasi (HPPD) -entsyymiä. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Nitisinone (epävirallinen käännös): ”Nitisinoni on 4-hydroksifenyylipyruvaattidioksigenaasin kilpaileva estäjä; 4-hydroksifenyylipyruvaattidioksigenaasi on entsyymi, joka sijaitsee tyrosiinin kataboliareitillä fumaryyliasetoasetaattihydrolaasin (FAH) yläpuolella. Estämällä tyrosiinin normaalia kataboliaa HT-1-potilailla nitisinoni estää katabolisten välituotteiden maleyyliasetoasetaatin ja fumaryyliasetoasetaatin kertymisen.” Englanninkielinen alkuteksti: "Nitisinone is a competitive inhibitor of 4-hydroxyphenyl-pyruvate dioxygenase, an enzyme upstream of fumarylacetoacetate hydrolase (FAH) in the tyrosine catabolic pathway. By inhibiting the normal catabolism of tyrosine in patients with HT-1, nitisinone prevents the accumulation of the catabolic intermediates maleylacetoacetate and fumarylacetoacetate." ([DailyMed: Nityr (nitisinone) prescribing information, Cycle Pharmaceuticals Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00fd1905-27e4-420e-8dc5-a69e4ddc1526), versio 2026-10-21; haettu 2026-11-19).

Munuaisten tubulusten toimintahäiriö (Fanconin tyyppinen) esiintyy perinnöllisessä tyrosinemia tyypin 1 taudissa, jota nitisinoni hoitaa. TxGNN-signaali voi heijastaa tätä päällekkäisyyttä. Tämä ei yksinään tue käyttöä primaarisessa munuaisten tubulusasidoosissa, eikä suoraa mekanistista yhteyttä ole osoitettu.

### Muut mallin ennustamat käyttöaiheet

Seuraavissa ennusteissa näyttö on yhtä heikkoa tai heikompaa:

| Sija | Sairaus | Pistemäärä | Näytön taso | Huomio |
|------|------|------|------|------|
| 2 | Galaktosemia | 0,9995 | L5 | Vain katsausartikkeleita, joissa sairaudet mainitaan samassa yhteydessä (maksavaikutukset); ei yhteistä kohdetta |
| 3 | Serpinopatia (toksinen serpiinipolymerisaatio) | 0,9990 | L5 | Vain mallin ennuste |
| 4 | C1-estäjän puutos | 0,9990 | L5 | Vain mallin ennuste |
| 5 | Glykogeenin varastosairaus | 0,9989 | L5 | Vain yksi lasten maksasairauksia käsittelevä katsaus |
| 6–10 | Aikuisten polyglukosaanikehotauti, GSD tyyppi I, Griscellin oireyhtymä, X-kromosomaalinen krooninen granulomatoottinen tauti, ermine-fenotyyppi | 99,86–0,9988 | L5 | Vain mallin ennuste, ei näyttöä |

---

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Ensisijaiselle ennusteelle (munuaisten tubulusasidoosi) ei ole saatavilla kirjallisuutta. Toiseksi sijoittuneelle ennusteelle (galaktosemia) on löytynyt seuraavat katsaukset, jotka antavat vain epäsuoraa näyttöä:

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [31843253](https://pubmed.ncbi.nlm.nih.gov/31843253/) | 2020 | Katsaus | Digestive and Liver Disease | Lasten maksasairauksiin liittyvät silmämuutokset; kaihi on tärkeä galaktosemian diagnostinen löydös |
| [29502917](https://pubmed.ncbi.nlm.nih.gov/29502917/) | 2018 | Katsaus | Pediatric Clinics of North America | Galaktoosin, fruktoosin ja tyrosiinin aineenvaihduntahäiriöt, joihin liittyy maksasairaus |
| [21999649](https://pubmed.ncbi.nlm.nih.gov/21999649/) | 2011 | Katsaus | Paediatric Drugs | Lasten kroonisten maksasairauksien lääkehoito, mukaan lukien parannettavissa olevat aineenvaihduntasairaudet |

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000555 | Orfadin | nitisinone | Tyrosinemias | Voimassa |
| EMEA/H/C/004582 | Nityr | nitisinone | Tyrosinemias | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-nitisinone-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Nityr-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004582), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Perinnöllisen tyypin 1 tyrosinemia (HT-1)
> Nityr on tarkoitettu diagnosoidun perinnöllisen tyypin 1 tyrosinemian (HT-1) hoitoon aikuisilla ja pediatrisilla potilailla, yhdessä tyrosiinin ja fenyylialaniinin ruokavaliorajoituksen kanssa.

Lähde: [Nityr — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/nityr-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004582; valmistetiedot päivitetty 05/06/2023; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-nitisinone-1 -->

## Turvallisuushuomioita

- **Lääkeaineyhteisvaikutukset:** Tietokannasta löytyi yhteensä 100 yhteisvaikutusta, joista pääosa on luokiteltu keskivaikeiksi (Moderate). Esimerkkejä: abirateroni, isotretinoiini, nifedipiini, ibuprofeeni, aldesleukiini, pioglitatsoni, amiodaroni, amlodipiini, deksametasoni, bikalutamidi. Armodafiniili on luokiteltu lieväksi (Minor).
- **Tietämysgraafin mukaiset vasta-aiheet** (TxGNN/PrimeKG-graafin lääke–sairaus-yhteydet, ei valmisteyhteenvedon teksti): munuaissairaus, märkärakko virtsanjohtimessa (pyoureter), trombosytopenia, leukopenia, hypofosfatemia ja tyrosinemia.

Valmisteyhteenvedon varoitukset ja vasta-aiheet tulee tarkistaa pakkausselosteesta ja valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu pelkästään malliin (L5), eikä kliinisiä tutkimuksia tai suoraa kirjallisuutta ole. Mekanistinen yhteys on epäsuora ja voi johtua siitä, että munuaistubulusten toimintahäiriö kuuluu tyrosinemia tyypin 1 kuvaan. Tietämysgraafi liittää munuaissairauden vasta-aiheeksi.

<!-- review:begin fi-lic-20261106-nitisinone-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Lisäksi Suomessa ei ole voimassa olevia myyntilupia ja tietämysgraafi liittää munuaissairauden vasta-aiheeksi.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-nitisinone-1 -->

**Jatkoon etenemiseksi tarvitaan:**
- Tarkka vaikutusmekanismitieto (MOA) esimerkiksi DrugBankista
- Valmisteyhteenvedon varoitukset ja vasta-aiheet Fimean sivustolta (turvallisuusseulonnan edellytys)
- Prekliiniset tai kliiniset tutkimukset, jotka osoittavat nitisinonin vaikutuksen primaarisessa munuaisten tubulusasidoosissa
- Arvio siitä, ovatko ennusteet erotettavissa tyrosinemia tyypin 1 aiheuttamasta tubulopatiasta
- Selvitys valmisteen saatavuudesta Suomessa

<!-- review:begin fi-lic-20261106-nitisinone-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Selvitys valmisteen saatavuudesta Suomessa, koska kaikki myyntiluvat on peruutettu” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-nitisinone-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi Suomessa ei ole voimassa olevia myyntilupia ja t” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”koska kaikki myyntiluvat on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 2 myyntilupaa (Nityr (EMEA/H/C/004582), Orfadin (EMEA/H/C/000555)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Nityr (nitisinone) prescribing information, Cycle Pharmaceuticals Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00fd1905-27e4-420e-8dc5-a69e4ddc1526) |
| 2026-12-25 | Nityr-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Nityr — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/nityr-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

