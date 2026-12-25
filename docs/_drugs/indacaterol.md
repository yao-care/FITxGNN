---
layout: default
title: Indacaterol
parent: Pelkkä mallin ennuste (L5)
nav_order: 228
evidence_level: L5
indication_count: 10
drugbank_id: DB05039
last_modified_at: 2026-12-25
monitor_inn: "INDACATEROL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
description: "Indacaterol: ennustettu uusi käyttöaihe Nephrogenic syndrome of inappropriate antidiuresis (näytön taso L5). Alkuperäinen käyttöaihe: Pulmonary Disease, Chronic Obstructive"
---

# Indacaterol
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

## Indacaterol: Nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## Yhden lauseen yhteenveto

Indakaterolli on ultrapitkävaikutteinen beeta-2-agonisti, jota on alun perin käytetty keuhkoahtaumataudin (COPD) ja astman hoitoon.
TxGNN-malli ennustaa sen sopivan **keuhkoputkisairauden** (bronchial disease) hoitoon, ja ennusteen tukena on **22 kliinistä tutkimusta** ja **20 julkaisua**.
Tutkimukset kuitenkin koskevat pääosin jo hyväksyttyjä käyttöaiheita, joten kyse on enemmänkin tunnetun käytön vahvistumisesta kuin aidosta uudelleenkäytöstä.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Pulmonary Disease, Chronic Obstructive; Asthma |
| Ennustettu uusi käyttöaihe | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN-ennustepistemäärä | 0.9954 |
| Näytön taso | L5 (muodollisesti; ks. huomautus alla) |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 8/10) |
| Myyntilupien määrä | 10 (voimassa: 8) |
| Suositeltu päätös | Hold (odotetaan) |

*Huomautus:* L1-taso perustuu siihen, että valmistetta koskevia valmistuneita vaiheen 3 satunnaistettuja tutkimuksia on useita. Tutkimukset kuitenkin tutkivat jo hyväksyttyjä käyttöaiheita (astma, COPD), joten taso kuvaa näyttöä tunnetusta käytöstä, ei uudesta käyttöaiheesta.

---

## Miksi ennuste on perusteltu?

Indakaterolli on ultrapitkävaikutteinen beeta-2-agonisti. Se rentouttaa keuhkoputkien sileää lihasta cAMP-välitteisen signaloinnin kautta, ja sen vaikutus kestää yli 24 tuntia, joten annostelu kerran vuorokaudessa riittää. ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Indacaterol vaikutusmekanismiksi (epävirallinen käännös): ”Beeta-2-adrenergisen reseptorin agonisti”. Englanninkielinen alkuteksti: "Beta-2 adrenergic receptor agonist" ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; haettu 2026-12-01).

Keuhkoputkisairaus kattaa sairauksia, joihin liittyy hengitysteiden ahtautuminen, ja lääkkeen hyväksytyt käyttöaiheet (COPD ja astma) ovat juuri tällaisia. Mekanistinen yhteys on siis suora. Tästä syystä ennuste on uskottava, mutta se ei tuo uutta terapeuttista käyttöaihetta, vaan kuvaa pitkälti jo tunnettua käyttöä.

Muut ennusteet (esim. nefrogeeninen antidiureesin epäasianmukaisen erityksen oireyhtymä, päänsärky, myosiitti, anafylaksia) perustuvat vain graafipohjaiseen ennusteeseen ilman kliinistä näyttöä eikä niille löytynyt uskottavaa mekanistista yhteyttä. Tämä raportti keskittyy ensisijaiseen, näyttöä sisältävään ennusteeseen.

---

## Kliininen tutkimusnäyttö

| Tutkimusnumero | Vaihe | Tila | Osallistujat | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT02554786](https://clinicaltrials.gov/study/NCT02554786) | Vaihe 3 | Valmistunut | 2216 | QMF149 (indakaterolli/mometasoni) vs. mometasoni huonosti hallitussa astmassa, 52 viikkoa |
| [NCT00529529](https://clinicaltrials.gov/study/NCT00529529) | Vaihe 3 | Valmistunut | 805 | Indakaterolin turvallisuus vs. salmeteroli kohtalaisessa tai vaikeassa astmassa, 26 viikkoa |
| [NCT01079130](https://clinicaltrials.gov/study/NCT01079130) | Vaihe 3 | Valmistunut | 511 | Indakaterolin keuhkoputkia laajentava teho vs. lumelääke ja salmeteroli, 14 vuorokautta |
| [NCT00545272](https://clinicaltrials.gov/study/NCT00545272) | Vaihe 2 | Valmistunut | 392 | Nelinäisen annostuksen annos–vastetutkimus, lumelääke- ja formoteroliverrokki |
| [NCT01609478](https://clinicaltrials.gov/study/NCT01609478) | Vaihe 2 | Valmistunut | 335 | Indakaterolasetaatti (75 ja 150 µg) pysyvässä astmassa, 12 viikkoa |
| [NCT01156844](https://clinicaltrials.gov/study/NCT01156844) | Vaihe 2 | Valmistunut | 191 | Kolmen annostelumallin keuhkoputkia laajentava teho pysyvässä astmassa |
| [NCT02059434](https://clinicaltrials.gov/study/NCT02059434) | Vaihe 1 | Valmistunut | 55 | Inhalaatiovalmisteen turvallisuus, siedettävyys ja keuhkoputkia laajentava vaikutus astmassa ja COPD:ssa |
| [NCT04259164](https://clinicaltrials.gov/study/NCT04259164) | Vaihe 3 | Valmistunut | 28 | Glykopyrronium lisättynä indakaterolin ja mometasonin yhdistelmään, allergeenin aiheuttama astmareaktio |
| [NCT02892019](https://clinicaltrials.gov/study/NCT02892019) | Vaihe 2 | Valmistunut | 79 | Indakaterolasetaatti 6–11-vuotiailla astmaa sairastavilla lapsilla |
| [NCT04206761](https://clinicaltrials.gov/study/NCT04206761) | Vaihe 3 | Peruttu | 0 | Kolmoisyhdistelmä (QVM149) ksenon-MRI:llä; tutkimus peruttiin, ei näyttöä |

Lähes kaikki tutkimukset on tehty astmapotilailla, eli jo hyväksytyssä käyttöaiheessa. Suoraan "keuhkoputkisairauteen" yleisenä uutena käyttöaiheena kohdistuvaa tutkimusta ei ole.

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [32653074](https://pubmed.ncbi.nlm.nih.gov/32653074/) | 2020 | RCT | The Lancet Respiratory Medicine | IRIDIUM: kerran vuorokaudessa annettava mometasoni–indakaterolli–glykopyrronium verrattuna ICS-LABA-yhdistelmiin huonosti hallitussa astmassa |
| [34783265](https://pubmed.ncbi.nlm.nih.gov/34783265/) | 2022 | RCT | Expert Review of Respiratory Medicine | Indakaterolin, glykopyrroniumin ja mometasonin kiinteä yhdistelmä kohtalaisessa tai vaikeassa astmassa |
| [33871819](https://pubmed.ncbi.nlm.nih.gov/33871819/) | 2021 | Katsaus | Drugs | Indakaterolin, glykopyrroniumin ja mometasonin yhdistelmä (Enerzair Breezhaler) astman ylläpitohoidossa |
| [31425937](https://pubmed.ncbi.nlm.nih.gov/31425937/) | 2019 | Katsaus | Respiratory Medicine | Ultra-LABA-lääkkeet astman hoidossa; käyttö vain yhdessä inhaloitavan kortikosteroidin kanssa |
| [23348973](https://pubmed.ncbi.nlm.nih.gov/23348973/) | 2013 | Katsaus | Am J Respir Crit Care Med | Beeta-2-agonistit keuhkosairauksissa, vaikutus hengitysteiden sileään lihakseen |
| [22611179](https://pubmed.ncbi.nlm.nih.gov/22611179/) | 2012 | Katsaus | Pharmacological Reviews | Bronkodilataattoreiden farmakologia ja hoidollinen käyttö |
| [19609496](https://pubmed.ncbi.nlm.nih.gov/19609496/) | 2009 | Katsaus | Advances in Therapy | Indakaterolin tehokkuus COPD:ssa ja astmassa: nopea ja pitkäkestoinen keuhkoputkien laajeneminen |
| [22499359](https://pubmed.ncbi.nlm.nih.gov/22499359/) | 2012 | Katsaus | Pharmacotherapy | Indakaterolin ominaisuudet ultrapitkävaikutteisena beeta-2-agonistina |
| [40887869](https://pubmed.ncbi.nlm.nih.gov/40887869/) | 2025 | Molekyylifarmakologinen vertailu | Pharmacol Res Perspect | Lyhyt-, pitkä- ja ultrapitkävaikutteisten beeta-2-agonistien molekyylifarmakologisten ominaisuuksien vertailu |
| [25176969](https://pubmed.ncbi.nlm.nih.gov/25176969/) | 2014 | Katsaus | Eur Respir Rev | Indakaterolin ja indakaterolin/glykopyrroniumin yhdistelmän hyödyt COPD:ssa |

Huomautus: kaksi lähdettä (PMID 32653074 ja 34783265) on luokiteltu RCT-tyyppisiksi aineistossa; jälkimmäinen on todellisuudessa katsaustyyppinen artikkeli.

<!-- review:begin fi-lic-20261106-indacaterol-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kaikki 10 myyntilupaa on peruutettu, eikä voimassa olevia lupia ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-indacaterol-1 -->

---

## Myyntiluvat Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/001114 | Onbrez Breezhaler | indacaterol maleate | Pulmonary Disease, Chronic Obstructive | Voimassa |
| EMEA/H/C/002679 | Ultibro Breezhaler | indacaterol; glycopyrronium bromide | Pulmonary Disease, Chronic Obstructive | Voimassa |
| EMEA/H/C/003755 | Xoterna Breezhaler | indacaterol; glycopyrronium bromide | Pulmonary Disease, Chronic Obstructive | Voimassa |
| EMEA/H/C/003875 | Ulunar Breezhaler | glycopyrronium bromide; indacaterol maleate | Pulmonary Disease, Chronic Obstructive | Voimassa |
| EMEA/H/C/005061 | Enerzair Breezhaler | indacaterol; glycopyrronium bromide; mometasone | Asthma | Voimassa |
| EMEA/H/C/005067 | Atectura Breezhaler | indacaterol acetate; mometasone furoate | Asthma | Voimassa |
| EMEA/H/C/005516 | Bemrist Breezhaler | indacaterol; mometasone furoate | Asthma | Voimassa |
| EMEA/H/C/005518 | Zimbus Breezhaler | glycopyrronium bromide; Indacaterol (acetate); mometasone furoate | Asthma | Voimassa |
| EMEA/H/C/001210 | Oslif Breezhaler | indacaterol maleate | Pulmonary Disease, Chronic Obstructive | Peruttu |
| EMEA/H/C/001211 | Hirobriz Breezhaler | indacaterol maleate | Pulmonary Disease, Chronic Obstructive | Peruttu |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-indacaterol-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Onbrez Breezhaler-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/001114), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Onbrez Breezhaler on tarkoitettu käytettäväksi hengitystieobstruktion bronkodilatoivaan ylläpito- hoitoon keuhkoahtaumatautia (COPD) sairastavilla aikuispotilailla.

Lähde: [Onbrez Breezhaler — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/onbrez-breezhaler-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/001114; valmistetiedot päivitetty 18/11/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-indacaterol-1 -->

## Turvallisuushuomiot

Pakkausselosteen varoitus- ja vasta-aihetietoja ei ollut saatavilla tämän raportin aineistossa. Tietämysgraafiin perustuvat (ei valmisteyhteenvetoon perustuvat) mahdolliset vasta-aiheisiin liittyvät sairaudet:

- **Sydän- ja verisuonisairaudet:** verenpainetauti, pitkä QT -oireyhtymä (myös suvuittain esiintyvä), äkillinen sydänpysähdys, sydämen johtumishäiriöt, sepelvaltimotauti
- **Aineenvaihdunta- ja hormonaaliset sairaudet:** hyperglykemia, diabetes, diabeettinen ketoasidoosi, kaliumin puutos, kilpirauhasen liikatoiminta (myös Basedowin tauti)
- **Neurologiset sairaudet:** epilepsia

**Lääkeyhteisvaikutukset:** tietokannassa on yhteensä 100 yhteisvaikutusta. Keskeisiä ovat:
- Keskivaikeat: diabeteslääkkeet (asarboosi, metformiini, pioglitatsoni, alogliptiini, kanagliflotsiini, dapagliflotsiini, saksagliptiini, klooripropamidi, albiglutidi), epinefriini, famotidiini, isometepteeni ja klaritromysiini
- Lievät: kortikosteroidit (hydrokortisoni, triamsinoloni, deksametasoni, beklometasoni, betametasoni, budesonidi) ja aprepitantti

Täydelliset turvallisuustiedot on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odotetaan)**

**Perustelut:**
- Näyttö koskee pääosin jo hyväksyttyjä käyttöaiheita (astma, COPD), joten se ei osoita uutta uudelleenkäyttöä.
- Muiden ennustettujen käyttöaiheiden (esim. päänsärky, myosiitti, anafylaksia) tukena ei ole kliinistä näyttöä eikä uskottavaa mekanismia.

<!-- review:begin fi-lic-20261106-indacaterol-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Näyttö koskee pääosin jo hyväksyttyjä käyttöaiheita (astma, COPD), joten se ei osoita uutta uudelleenkäyttöä. Lisäksi kaikki Suomen myyntiluvat on peruutettu, joten kaupallinen ja sääntelyllinen tilanne on epäselvä.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-indacaterol-2 -->

**Eteenpäin siirtyminen edellyttää:**
- Fimean pakkausselosteen varoitusten ja vasta-aiheiden hankkimista ja läpikäyntiä (estää tällä hetkellä turvallisuusarvioinnin etenemisen)
- Vaikutusmekanismitietojen täydentämistä (esim. DrugBankista)
- Myyntilupien peruuttamisen syiden sekä markkinatilanteen sääntely- ja kaupallisen arvioinnin selvittämistä
- Tarkennusta siitä, mitä "keuhkoputkisairaus" tarkoittaa suhteessa nykyisiin käyttöaiheisiin, ja onko olemassa aidosti uusi potilasryhmä
- Sydän- ja verisuoni- sekä aineenvaihduntariskien arviointia, koska tietämysgraafi liittää lääkkeeseen useita näihin liittyviä vasta-aiheita

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Kaikki 10 myyntilupaa on peruutettu, eikä voimassa olevia lupia ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi kaikki Suomen myyntiluvat on peruutettu, joten kaupallinen ja sääntelyllinen tilanne on epäselvä” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |
| 2026-12-25 | Onbrez Breezhaler-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Onbrez Breezhaler — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/onbrez-breezhaler-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

