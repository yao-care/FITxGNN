---
layout: default
title: Levetiracetam
parent: Pelkkä mallin ennuste (L5)
nav_order: 261
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "LEVETIRACETAM"
predicted_indications: ["beta-ketothiolase deficiency"]
description: "Levetiracetam: ennustettu uusi käyttöaihe Beta-ketothiolase deficiency (näytön taso L5). Alkuperäinen käyttöaihe: Epilepsy"
---

# Levetiracetam
{: .fs-9 }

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

## Levetiracetam: Beta-ketothiolase deficiency
{: .text-alpha }

## Yhteenveto

Levetirasetaami on epilepsialääke, jota on käytetty epilepsian hoitoon. TxGNN-malli ennustaa sen voivan olla tehokas **status epilepticuksen** hoidossa. Tälle suunnalle löytyy tämän raportin aineistosta **16 kliinistä tutkimusta** ja **20 julkaisua**, joihin kuuluu useita vaiheen 3 satunnaistettuja tutkimuksia. Huomionarvoista on, että status epilepticus on epilepsian läheinen käyttöaihe, joten kyse on pikemminkin vakiintuneesta käytöstä kuin aidosta uudelleenkäytöstä.

Huomautus: ensimmäinen TxGNN-ennuste (sija 1) on "visuaalinen epilepsia" (näköärsykkeen laukaisema epilepsia), mutta sen näyttö on vain mallipohjaista ja epäsuoraa (taso L4, suositus Hold). Tämä raportti keskittyy status epilepticukseen, koska se on parhaiten tuettu ehdokas. Muut ennusteet on käsitelty lyhyesti lopussa.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Epilepsy |
| Ennustettu uusi käyttöaihe | Beta-ketothiolase deficiency |
| TxGNN-ennustepisteet | 0.9990 |
| Näytön taso | L5 (status epilepticus) |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 9/9) |
| Myyntilupien määrä | 9 (voimassa: 9) |
| Suositeltu päätös | Proceed with Guardrails (status epilepticus) |

---

## Miksi ennuste on perusteltu?

Levetirasetaami sitoutuu synaptisen vesikkelin proteiiniin SV2A ja moduloi välittäjäaineiden vapautumista. Tämä vähentää hermosolujen yli-ärtyvyyttä ja kohtauksen leviämistä. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Levetiracetam (epävirallinen käännös): ”Levetirasetaamin epilepsialääkevaikutuksen tarkkaa mekanismia (tarkkoja mekanismeja) ei tunneta. Levetirasetaamille on kuvattu rotan aivokudoksessa saturoituva ja stereoselektiivinen neuronaalinen sitoutumiskohta. Kokeellisten tietojen mukaan tämä sitoutumiskohta on synaptisen vesikkelin proteiini SV2A, jonka arvellaan osallistuvan vesikkelien eksosytoosin säätelyyn.” Englanninkielinen alkuteksti: "The precise mechanism(s) by which levetiracetam exerts its antiepileptic effect is unknown. A saturable and stereoselective neuronal binding site in rat brain tissue has been described for levetiracetam. Experimental data indicate that this binding site is the synaptic vesicle protein SV2A, thought to be involved in the regulation of vesicle exocytosis." ([DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e), versio 2026-11-11; haettu 2026-11-19).

Epilepsia ja status epilepticus ovat saman sairausryhmän ilmenemismuotoja: status epilepticus on pitkittynyt tai toistuva kohtaus, jota ei saada katkaistua. Bentsodiatsepiinien jälkeen annettavana toisen linjan lääkkeenä levetirasetaamin mekanismi sopii hyvin tähän tilanteeseen. Suuret vaiheen 3 tutkimukset vertaavat sitä suoraan fosfenytoiiniin ja valproaattiin.

Tärkeä varauma: koska status epilepticus on kliinisesti hyvin lähellä alkuperäistä käyttöaihetta, kyse on pikemminkin käyttöaiheen laajennuksesta kuin täysin uudesta uudelleenkäytöstä.

---

## Kliininen tutkimusnäyttö

| Tutkimusnumero | Vaihe | Tila | Osallistujat | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT01960075](https://clinicaltrials.gov/study/NCT01960075) | Vaihe 3 | Päättynyt | 478 | Satunnaistettu, sokkoutettu vertailu: fosfenytoiini, valproaatti ja levetirasetaami bentsodiatsepiinille reagoimattomassa status epilepticuksessa |
| [NCT01150331](https://clinicaltrials.gov/study/NCT01150331) | Vaihe 3 | Päättynyt | 203 | Laskimonsisäinen levetirasetaami + klonatsepaami vs. pelkkä klonatsepaami sairaalan ulkopuolisessa hoidossa |
| [NCT02920060](https://clinicaltrials.gov/study/NCT02920060) | Vaihe 2 | Päättynyt | 80 | Levetirasetaami vs. natriumvalproaatti lasten refraktaarisessa konvulsiivisessa status epilepticuksessa |
| [NCT04926844](https://clinicaltrials.gov/study/NCT04926844) | Vaihe 2 | Päättynyt | 144 | Levetirasetaamin ja midatsolaamin yhdistelmä lasten yleistyneessä konvulsiivisessa status epilepticuksessa |
| [NCT06403150](https://clinicaltrials.gov/study/NCT06403150) | Vaihe 4 | Päättynyt | 62 | Avoin vertailu: levetirasetaami vs. fosfenytoiini |
| [NCT07052136](https://clinicaltrials.gov/study/NCT07052136) | Ei määritelty | Päättynyt | 138 | Levetirasetaami vs. valproiinihappo lasten status epilepticuksessa |
| [NCT07046611](https://clinicaltrials.gov/study/NCT07046611) | Vaihe 2/3 | Rekrytoi | 124 | Ketamiini + levetirasetaami vs. pelkkä levetirasetaami lasten status epilepticuksessa |
| [NCT06907173](https://clinicaltrials.gov/study/NCT06907173) | Vaihe 3 | Rekrytoi | 770 | Ketamiinin lisähoito levetirasetaamin rinnalla vakiintuneessa status epilepticuksessa |
| [NCT07098728](https://clinicaltrials.gov/study/NCT07098728) | Ei määritelty | Rekrytoi | 180 | Laskimonsisäinen levetirasetaami vs. fenobarbitaali lapsilla |
| [NCT00362141](https://clinicaltrials.gov/study/NCT00362141) | Vaihe 2 | Tila tuntematon | 12 | Lisälääkkeenä annetun levetirasetaamin turvallisuus ja siedettävyys |

Aineistossa on lisäksi muita tutkimuksia (mm. NCT07163572, NCT06067412, NCT04176887, NCT05756621, NCT02056236), joita ei ole listattu tähän.

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|---------|-----|------|------|---------|
| [31774955](https://pubmed.ncbi.nlm.nih.gov/31774955/) | 2019 | RCT | N Engl J Med | Kolmen antikonvulsantin satunnaistettu vertailu status epilepticuksessa |
| [32203691](https://pubmed.ncbi.nlm.nih.gov/32203691/) | 2020 | RCT | Lancet | ESETT: levetirasetaamin, fosfenytoiinin ja valproaatin teho ikäryhmittäin |
| [33190679](https://pubmed.ncbi.nlm.nih.gov/33190679/) | 2020 | RCT | Health Technol Assess | EcLiPSE: levetirasetaami vaihtoehtona fenytoiinille lasten status epilepticuksessa |
| [35333156](https://pubmed.ncbi.nlm.nih.gov/35333156/) | 2022 | Näyttösynteesi | Health Technol Assess | Aikuisten konvulsiivisen status epilepticuksen hoito ennen sairaalaa ja päivystyksessä |
| [38580318](https://pubmed.ncbi.nlm.nih.gov/38580318/) | 2024 | Katsaus | Semin Neurol | Status epilepticuksen lääkehoidon päivitys; fenytoiini, valproaatti ja levetirasetaami vaikuttavat turvallisuudeltaan ja teholtaan samankaltaisilta |
| [38117319](https://pubmed.ncbi.nlm.nih.gov/38117319/) | 2024 | Katsaus | Intensive Care Med | Status epilepticus tehohoidossa |
| [38830068](https://pubmed.ncbi.nlm.nih.gov/38830068/) | 2024 | Katsaus | Continuum | Status epilepticuksen akuuttihoito |
| [39626562](https://pubmed.ncbi.nlm.nih.gov/39626562/) | 2025 | Ohje | Brain Dev | Japanilainen lasten status epilepticuksen hoitosuositus 2023 |
| [34659919](https://pubmed.ncbi.nlm.nih.gov/34659919/) | 2021 | Katsaus | Cureus | Fenytoiinin ja levetirasetaamin vertailu |
| [37391637](https://pubmed.ncbi.nlm.nih.gov/37391637/) | 2023 | Katsaus | Pediatr Rev | Bentsodiatsepiinit, levetirasetaami, fosfenytoiini ja valproiinihappo voivat katkaista status epilepticuksen |

---

## Tiedot Suomen markkinoilta

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000277 | Keppra | levetiracetam | Epilepsy | Voimassa |
| EMEA/H/C/002024 | Matever | levetiracetam | Epilepsy | Voimassa |
| EMEA/H/C/002051 | Levetiracetam Sun | levetiracetam | Epilepsy | Voimassa |
| EMEA/H/C/002244 | Levetiracetam ratiopharm | levetiracetam | Epilepsy | Voimassa |
| EMEA/H/C/002290 | Levetiracetam Accord | levetiracetam | Epilepsy | Voimassa |
| EMEA/H/C/002305 | Levetiracetam Actavis Group | levetiracetam | Epilepsy | Voimassa |
| EMEA/H/C/002316 | Levetiracetam Teva | levetiracetam | Epilepsy | Voimassa |
| EMEA/H/C/002355 | Levetiracetam Actavis | levetiracetam | Epilepsy | Voimassa |
| EMEA/H/C/002783 | Levetiracetam Hospira | levetiracetam | Epilepsy | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

Myyntiluvat ja niiden tila ovat yllä olevassa taulukossa.

<!-- review:begin fi-lic-20261106-levetiracetam-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kaikki yhdeksän myyntilupaa on merkitty peruutetuiksi, eikä voimassa olevia lupia ole. Taulukossa on viisi esimerkkiä.” Poistettu: ilmoitettu myyntilupien määrä tai tila ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-levetiracetam-1 -->

---

<!-- review:begin fi-lsmpc-20261225-levetiracetam-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Keppra-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000277), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Keppra on tarkoitettu ainoaksi epilepsialääkkeeksi paikallisalkuisten (sekundaarisesti yleistyvien tai yleistymättömien) kohtausten hoitoon aikuisille ja vähintään 16-vuotiaille nuorille, joilla on äskettäin diagnosoitu epilepsia.
> Keppra on tarkoitettu lisälääkkeeksi

Lähde: [Keppra — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/keppra-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000277; valmistetiedot päivitetty 01/04/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-levetiracetam-1 -->

## Turvallisuushuomiot

Valmisteyhteenvedon varoituksia ja vasta-aiheita ei ole saatavilla, joten niihin on tutustuttava valmisteyhteenvedosta.

- **Tietämyskuvaajaan perustuvat vasta-aihesignaalit** (eivät valmisteyhteenvedon tekstiä): ahdistuneisuushäiriö, neuroottinen häiriö, dystyyminen häiriö, munuaissairaus, maksasairaus, sappirakon sairaus, psykoottiset häiriöt (mm. skitsoaffektiivinen ja skitsofreniformi häiriö), mielenterveyden häiriöt, depersonalisaatiohäiriö, neutropenia, agranulosytoosi, leukopenia ja pansytopenia.
- **Lääkeyhteisvaikutukset:** haettu yhteensä 100 yhteisvaikutusta. Kohtalaisia ovat mm. morfiini, dronabinoli, metoklopramidi, nabiloni, oopium ja sibutramiini. Useat muut (esim. pantopratsoli, metformiini, omepratsoli, doksisykliini) ovat tasoltaan tuntemattomia.
- **Kirjallisuudessa raportoidut haitat:** hyponatremia, ientenliikakasvu (tapausraportti), kohtausten paheneminen (LEV-induced seizure aggravation) sekä ärtyneisyys.

---

## Päätelmä ja seuraavat vaiheet

**Päätös: Proceed with Guardrails** (status epilepticus)

**Perustelu:**
- Kaksi vaiheen 3 satunnaistettua tutkimusta (NCT01960075, NCT01150331) ja useita vaiheen 2 tutkimuksia sekä merkittäviä julkaistuja RCT:itä (ESETT, EcLiPSE) tukevat käyttöä status epilepticuksessa. Näyttö vastaa tasoa L1. Käyttö on kuitenkin lähellä alkuperäistä käyttöaihetta.

<!-- review:begin fi-lic-20261106-levetiracetam-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Käyttö on kuitenkin lähellä alkuperäistä käyttöaihetta. / Suomessa kaikki myyntiluvat on peruutettu, mikä on selvitettävä ennen käyttöönottoa.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-levetiracetam-2 -->

**Muut ennusteet (kaikki heikommin tuettuja):**
- **Startle-epilepsia (säpsähdysepilepsia):** taso L3, Research Question. Pienet avoimet tutkimukset ja tapausraportit, ei RCT:itä.
- **Audiogeeniset kohtaukset:** taso L3, Research Question. Prekliinistä näyttöä ja kissoilla tehty RCT, ihmisnäyttö puuttuu.
- **Visuaalinen epilepsia, ajattelun, virtsaamisen ja syömisen laukaisemat kohtaukset, lukukohtaukset:** taso L4, Hold. Kirjallisuus koskee yleisiä kohtauspotilaita eikä näitä tiloja suoraan.
- **Orgasmin laukaisemat kohtaukset ja beeta-ketotiolaasipuutos:** taso L5, Hold. Pelkkä mallin ennuste. Korkea pistemäärä johtuu todennäköisesti verkostoartefaktista.

**Etenemiseksi tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet Fimean sivustolta (puute estää turvallisuusseulonnan).
- Tarkempi vaikutusmekanismitieto DrugBankista.
- Selvitys Suomen markkinatilanteesta.
- Hoitolinjan sijoittelu paikallisten hoitosuositusten mukaan, munuaisten toiminnan mukainen annoksen säätö sekä käytöshaittojen (mielialan ja käytöksen muutokset) seuranta.
- Aiheiden, joissa vain heikkoa näyttöä (startle-epilepsia, audiogeeniset kohtaukset), osalta kontrolloidut tutkimukset ennen jatkokäsittelyä.

<!-- review:begin fi-lic-20261106-levetiracetam-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Selvitys Suomen markkinatilanteesta, koska kaikki myyntiluvat on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-levetiracetam-3 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Kaikki yhdeksän myyntilupaa on merkitty peruutetuiksi, eikä voimassa olevia lupia ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Suomessa kaikki myyntiluvat on peruutettu, mikä on selvitettävä ennen käyttöönottoa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”koska kaikki myyntiluvat on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e) |
| 2026-12-25 | Keppra-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Keppra — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/keppra-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

