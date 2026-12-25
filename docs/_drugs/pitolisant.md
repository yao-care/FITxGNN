---
layout: default
title: Pitolisant
parent: Pelkkä mallin ennuste (L5)
nav_order: 348
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "PITOLISANT"
predicted_indications: ["insomnia (disease)", "attention deficit-hyperactivity disorder", "faciodigitogenital syndrome"]
description: "Pitolisant: ennustettu uusi käyttöaihe Insomnia (disease) (näytön taso L5). Alkuperäinen käyttöaihe: Sleep Apnea, Obstructive"
---

# Pitolisant
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **3** kpl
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

## Pitolisant: Insomnia (disease)
{: .text-alpha }

## Yhden lauseen tiivistelmä

Pitolisantti on histamiini H3 -reseptorin käänteisagonisti, jota on käytetty narkolepsian ja obstruktiivisen uniapnean aiheuttaman päiväaikaisen uneliaisuuden hoitoon.
TxGNN-malli ennustaa sen voivan tehota **unettomuuteen** (insomnia), mutta tälle käyttöaiheelle ei ole **yhtään kliinistä tutkimusta** eikä suoraa kirjallisuutta. Lisäksi mekanistinen perustelu on ristiriitainen, koska lääke lisää valppautta.

---

## Pikayhteenveto

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Sleep Apnea, Obstructive; Narcolepsy |
| Ennustettu uusi käyttöaihe | Insomnia (disease) |
| TxGNN-ennustepistemäärä | 0.9971 |
| Näytön taso | L5 (tässä raportissa: käytännössä L5, ei unettomuutta koskevia tutkimuksia) |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 2/2) |
| Myyntilupien määrä | 2 (voimassa: 2) |
| Suositeltu päätös | Hold (odota) |

Huomio: toimitetuissa tiedoissa näytön tasoksi on annettu L4, mutta unettomuudesta ei ole kliinisiä tutkimuksia eikä suoraa kirjallisuutta, joten tason voi perustellusti nähdä olevan L5.

---

## Miksi ennuste on (tai ei ole) uskottava?

Pitolisantti on selektiivinen histamiini H3 -reseptorin antagonisti/käänteisagonisti. Se lisää aivojen histaminergistä välitystä ja edistää valppautta. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Pitolisant (epävirallinen käännös): ”Pitolisantin vaikutusmekanismi päiväaikaisessa liiallisessa uneliaisuudessa (EDS) tai katapleksiassa 6-vuotiailla ja sitä vanhemmilla narkolepsiapotilailla on epäselvä. Sen teho voisi kuitenkin välittyä sen histamiini-3 (H3) -reseptoreihin kohdistuvan antagonisti-/käänteisagonistivaikutuksen kautta.” Englanninkielinen alkuteksti: "The mechanism of action of pitolisant in excessive daytime sleepiness (EDS) or cataplexy in patients 6 years and older with narcolepsy is unclear. However, its efficacy could be mediated through its activity as an antagonist/inverse agonist at histamine-3 (H3) receptors." ([DailyMed: Wakix (pitolisant hydrochloride) prescribing information, Harmony Biosciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8daa5562-824e-476c-9652-26ceef3d4b0e), versio 2026-02-13; haettu 2026-11-20).

Unettomuuden hoidossa pyritään yleensä vähentämään vireystilaa. Pitolisantin vaikutus on siis mekanistisesti päinvastainen, ja unettomuus on lääkkeen tunnettu haittavaikutus. Korkea TxGNN-pistemäärä johtuu todennäköisesti tietämysgraafin läheisyysartefaktasta: uni–valve-biologia on yhteistä, mutta se ei tarkoita hoitohyötyä. Käyttö tähän käyttöaiheeseen on mekanistisesti epäuskottavaa ja mahdollisesti haitallista.

Muut ennusteet ovat heikompia tai vain hypoteeseja. ADHD (pistemäärä 0,9936) on mekanistisesti uskottavampi, koska H3-antagonismi lisää histamiinin, asetyylikoliinin, noradrenaliinin ja dopamiinin vapautumista prefrontaalikuorella. Näyttö on kuitenkin epäsuoraa eikä ADHD-kohtaisia kliinisiä tutkimuksia ole. Faciodigitogenitaalinen syndrooma (Aarskog-Scott, 0,9929) on todennäköisesti tietämysgraafin artefakta ilman tukevaa näyttöä.

---

## Kliininen tutkimusnäyttö

Unettomuudesta ei ole tällä hetkellä rekisteröityjä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Alla olevat julkaisut koskevat pitolisanttia muissa käyttöaiheissa. Yksikään ei osoita tehoa unettomuudessa.

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [36931805](https://pubmed.ncbi.nlm.nih.gov/36931805/) | 2023 | Vaiheen 3 RCT | The Lancet Neurology | Pitolisantin turvallisuus ja teho vähintään 6-vuotiailla lapsilla, joilla on narkolepsia |
| [33121980](https://pubmed.ncbi.nlm.nih.gov/33121980/) | 2021 | RCT | Chest | Jäännösuneliaisuus CPAP-hoitoa noudattavilla uniapneapotilailla (ei unettomuus) |
| [31917607](https://pubmed.ncbi.nlm.nih.gov/31917607/) | 2020 | RCT | Am J Respir Crit Care Med | Päiväaikainen uneliaisuus uniapneassa potilailla, jotka kieltäytyvät CPAP-hoidosta (ei unettomuus) |
| [36169322](https://pubmed.ncbi.nlm.nih.gov/36169322/) | 2022 | Tosielämän kohorttitutkimus | Revista de neurologia | WAKE-tutkimus: pitolisantti narkolepsiassa aiempiin hoitoihin vastaamattomilla potilailla |
| [41588264](https://pubmed.ncbi.nlm.nih.gov/41588264/) | 2026 | Tosielämän kohorttitutkimus | Neurological Sciences | Pitolisantti lasten narkolepsiassa Kiinassa (40 potilasta) |
| [30214155](https://pubmed.ncbi.nlm.nih.gov/30214155/) | 2018 | Katsaus | Drug Des Devel Ther | Pitolisantin profiili narkolepsian hoidossa |
| [34521328](https://pubmed.ncbi.nlm.nih.gov/34521328/) | 2022 | Katsaus | Current Neuropharmacology | Histaminergisen järjestelmän muutokset neuropsykiatrisissa sairauksissa; pitolisantti narkolepsiassa, doksepiini unettomuudessa |
| [42525367](https://pubmed.ncbi.nlm.nih.gov/42525367/) | 2026 | Katsaus | Neurology and Therapy | Lasten uni häiriöiden nykyiset ja uudet hoidot |
| [34225942](https://pubmed.ncbi.nlm.nih.gov/34225942/) | 2021 | Katsaus | Handbook of Clinical Neurology | Histamiinireseptorit, agonistit ja antagonistit terveydessä ja sairaudessa |
| [22356925](https://pubmed.ncbi.nlm.nih.gov/22356925/) | 2012 | Katsaus | Clinical Neuropharmacology | Pitolisantti nuorten narkolepsia-kataplektisessa tilassa |

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/002616 | Wakix | pitolisant | Narcolepsy | Voimassa |
| EMEA/H/C/005117 | Ozawade | pitolisant | Sleep Apnea, Obstructive | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-pitolisant-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Ozawade-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/005117), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Ozawade on tarkoitettu parantamaan valvetilaa ja vähentämään päiväaikaista uneliaisuutta obstruktiivista uniapneaa sairastavilla aikuisilla, joiden päiväaikaista uneliaisuutta ei ole saatu tyydyttävästi hoidettua obstruktiivisen uniapnean ensisijaisella hoidolla, kuten CPAP-hoidolla (jatkuva positiivinen hengitystiepaine), tai jotka eivät sietäneet tätä hoitoa.

Lähde: [Ozawade — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/ozawade-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/005117; valmistetiedot päivitetty 06/08/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-pitolisant-1 -->

## Turvallisuushuomiot

**Lääkeyhteisvaikutukset:** Yhteisvaikutuskyselyssä löytyi yhteensä 100 yhteisvaikutusta. Toimitetuista tiedoista keskeisimmät:
- **Merkittävät (Major):** bupropioni, dolasetroni
- **Kohtalaiset (Moderate), esimerkkejä:** famotidiini, simetidiini, metformiini, morfiini, asetyylisalisyylihappo, klaritromysiini, deksametasoni, hydrokortisoni, budesonidi, empagliflotsiini, eliglustaatti, loperamidi

Pakkausselosteen varoituksia ja vasta-aiheita ei ollut saatavilla, joten ne on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Unettomuudesta ei ole kliinisiä tutkimuksia, ja pitolisantin valppautta lisäävä vaikutus on ristiriidassa unettomuuden hoidon kanssa. Korkea ennustepistemäärä on todennäköisesti verkostoartefakta.

<!-- review:begin fi-lic-20261106-pitolisant-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Korkea ennustepistemäärä on todennäköisesti verkostoartefakta. / Lisäksi molemmat Suomen myyntiluvat on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-pitolisant-1 -->

**Jatkoa varten tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (Fimea), jotta turvallisuusarviointi voidaan aloittaa
- Yksityiskohtainen vaikutusmekanismitieto (DrugBank)
- Jos halutaan jatkaa, ADHD on mekanistisesti uskottavampi tutkimuskysymys (suositus: tutkimushypoteesi), mutta se vaatii omat ADHD-kohtaiset tutkimukset

<!-- review:begin fi-lic-20261106-pitolisant-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Jos halutaan jatkaa, ADHD on mekanistisesti uskottavampi tutkimuskysymys (suositus: tutkimushypoteesi), mutta se vaatii omat ADHD-kohtaiset tutkimukset / Myyntilupien peruutuksen syiden selvittäminen ja lääkemuotojen tiedot” Poistettu: valmisteiden kuvaus ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-pitolisant-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi molemmat Suomen myyntiluvat on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Myyntilupien peruutuksen syiden selvittäminen ja lääkemuotojen tiedot” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 2 myyntilupaa (Ozawade (EMEA/H/C/005117), Wakix (EMEA/H/C/002616)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-20 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Wakix (pitolisant hydrochloride) prescribing information, Harmony Biosciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8daa5562-824e-476c-9652-26ceef3d4b0e) |
| 2026-12-25 | Ozawade-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Ozawade — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/ozawade-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

