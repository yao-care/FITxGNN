---
layout: default
title: Anagrelide
parent: Kohtalainen näyttö (L3-L4)
nav_order: 32
drugbank_id: DB00261
evidence_level: L4
indication_count: 2
last_modified_at: 2026-12-25
description: "Anagrelide: ennustettu uusi käyttöaihe Reaktiivinen trombosytoosi (näytön taso L4). Alkuperäinen käyttöaihe: Essentiaalinen trombosytemia"
monitor_inn: "ANAGRELIDE"
predicted_indications: ["reactive thrombocytosis", "inverse Klippel-Trenaunay syndrome"]
---

# Anagrelide
{: .fs-9 }

Näytön taso: **L4** | Ennustetut käyttöaiheet: **2** kpl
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

## Anagrelidi: Reaktiivinen trombosytoosi
{: .text-alpha }

## Yhteenveto

Anagrelidi on verihiutaleiden määrää alentava lääke, jota käytetään alun perin **essentiaalisen trombosytemian** hoitoon. TxGNN-malli ennustaa sen voivan olla hyödyllinen **reaktiivisessa trombosytoosissa**, mutta tälle käyttöaiheelle ei ole kliinisiä tutkimuksia, ja kirjallisuus (10 julkaisua) käsittelee pääosin essentiaalista trombosytemiaa, ei reaktiivisen trombosytoosin hoitoa anagrelidilla. Näyttö on käytännössä pelkkää mallin ennustetta.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Essentiaalinen trombosytemia |
| Ennustettu uusi käyttöaihe | Reaktiivinen trombosytoosi |
| TxGNN-ennusteen pistemäärä | 0,9983 |
| Näytön taso | L4 (kirjallisuus on pääosin katsauksia ja tapausselostuksia, ei suoraa tutkimusnäyttöä uudesta käyttöaiheesta; mallin ennuste on ainoa varsinainen tuki) |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 2/2) |
| Myyntilupien määrä | 2 (voimassa: 2) |
| Suositeltu päätös | Hold (odota) |

## Miksi ennuste voi olla perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Anagrelide (epävirallinen käännös): ”Tarkkaa mekanismia, jolla anagrelidi pienentää verihiutaleiden määrää, ei tunneta. Soluviljelytutkimuksissa anagrelidi esti megakaryosytopoeesiin tarvittavien transkriptiotekijöiden, kuten GATA-1:n ja FOG-1:n, ilmentymistä, mikä lopulta johti verihiutaleiden tuotannon vähenemiseen.” Englanninkielinen alkuteksti: "The precise mechanism by which anagrelide reduces blood platelet count is unknown. In cell culture studies, anagrelide suppressed expression of transcription factors including GATA-1 and FOG-1 required for megakaryocytopoiesis, ultimately leading to reduced platelet production." ([DailyMed: Agrylin (anagrelide hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb960074-99c1-4a73-941f-f0644a7ec219), versio 2026-04-08; haettu 2026-11-19). Tunnetun tiedon mukaan anagrelidi alentaa verihiutaleiden määrää estämällä megakaryosyyttien kypsymistä ja erilaistumista, mikä on sen hyväksytyn käytön (essentiaalinen trombosytemia) perusta. Lääkkeen tiedetään myös olevan PDE3-estäjä.

Reaktiivinen (sekundaarinen) trombosytoosi johtuu taustalla olevasta tilasta, kuten tulehduksesta, raudanpuutteesta, infektiosta tai pernanpoistosta, eikä kloonaalisesta megakaryosyyttien lisääntymisestä. Verihiutaleita alentava vaikutus on siksi teoriassa uskottava, mutta vakiohoito on taustasyyn hoito. Verihiutaleiden alentamista ei yleensä tarvita, koska reaktiiviseen trombosytoosiin liittyvä tromboosiriski on pieni. TxGNN-pistemäärä on todennäköisesti seurausta tilan läheisestä samankaltaisuudesta hyväksytyn käyttöaiheen kanssa, ei itsenäisestä näytöstä.

## Kliininen tutkimusnäyttö

Tälle käyttöaiheelle ei ole tällä hetkellä rekisteröityjä kliinisiä tutkimuksia.

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [15270658](https://pubmed.ncbi.nlm.nih.gov/15270658/) | 2004 | Katsaus | Expert Rev Anticancer Ther | Anagrelidin vaikutusmekanismit ja terapeuttinen potentiaali; kloonaalinen trombosytoosi voi vaatia hoitoa, reaktiivinen ei |
| [16019501](https://pubmed.ncbi.nlm.nih.gov/16019501/) | 2005 | Katsaus | Leuk Lymphoma | Kriittinen katsaus anagrelidihoitoon essentiaalisessa trombosytemiassa ja sukulaistiloissa |
| [10494240](https://pubmed.ncbi.nlm.nih.gov/10494240/) | 1999 | Katsaus | Med J Aust | Essentiaalinen trombosytemia; diagnoosi edellyttää reaktiivisen trombosytoosin poissulkemista |
| [28380402](https://pubmed.ncbi.nlm.nih.gov/28380402/) | 2017 | Katsaus | Leuk Res | Trombosytafereesin rooli myeloproliferatiivisten neoplasioiden hypertrombosytoosin hoidossa |
| [7783354](https://pubmed.ncbi.nlm.nih.gov/7783354/) | 1995 | Katsaus | Rinsho Ketsueki | Essentiaalisen trombosytemian diagnostiikka ja hoito (mm. anagrelidi) |
| [1994734](https://pubmed.ncbi.nlm.nih.gov/1994734/) | 1991 | Katsaus | Am J Med Sci | Trombosytoosin ja trombosytemian kliininen kirjo |
| [17171694](https://pubmed.ncbi.nlm.nih.gov/17171694/) | 2007 | Retrospektiivinen tutkimus | Pediatr Blood Cancer | Essentiaalinen vs. reaktiivinen trombosytemia lapsilla, 12 tapausta |
| [38455691](https://pubmed.ncbi.nlm.nih.gov/38455691/) | 2024 | Tapausselostus | Eur J Case Rep Intern Med | Akuutti sydäninfarkti anagrelidilla hoidetulla essentiaalista trombosytemiaa sairastavalla potilaalla |
| [27276864](https://pubmed.ncbi.nlm.nih.gov/27276864/) | 2016 | Tapausselostus | Srp Arh Celok Lek | Essentiaalinen trombosytemia ja selkärankareuma, hoitona anagrelidi, DMARD-lääkkeet ja etanersepti |
| [29851840](https://pubmed.ncbi.nlm.nih.gov/29851840/) | 2018 | Tapausselostus | Medicine | Kahden sormen replantaatio pernanpoiston jälkeisessä trombosytoosissa |

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000480 | Xagrid | anagrelide | Thrombocythemia, Essential | Voimassa |
| EMEA/H/C/004585 | Anagrelide Viatris (previously Anagrelide Mylan) | anagrelide hydrochloride | Thrombocythemia, Essential | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-anagrelide-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Anagrelide Viatris (previously Anagrelide Mylan)-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004585), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Anagrelidi on tarkoitettu alentamaan kohonnutta trombosyyttitasoa riskinalaisilla essentiaalista trombosytemiaa (ET) sairastavilla potilailla, jotka eivät siedä heidän nykyistä lääkitystänsä tai joiden nykyinen lääkitys ei ole alentanut kohonnutta trombosyyttitasoa hyväksyttävälle tasolle.
> Riskinalainen potilas

Lähde: [Anagrelide Viatris (previously Anagrelide Mylan) — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/anagrelide-viatris-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004585; valmistetiedot päivitetty 14/11/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-anagrelide-1 -->

## Sytotoksisuus

Anagrelidia ei luokitella perinteiseksi solunsalpaajaksi, vaan se on verihiutaleiden muodostusta estävä lääke. Tämän vuoksi sytotoksisten lääkkeiden luokittelua ei sovelleta.

## Turvallisuushuomiot

**Mahdolliset vasta-aiheet tietopohjan mukaan (ei valmisteyhteenvedosta):** Tietämysgraafiin perustuvat ennusteet liittävät lääkkeen seuraaviin tiloihin: maksan vajaatoiminta ja maksasairaus, munuaissairaus, sappirakon sairaus, trombosytopenia, veren hyytymishäiriöt, sydänsairaus ja sydän- ja verisuonisairaudet, anemia (myös makrosyyttinen), interstitiaalinen keuhkosairaus, eosinofiilinen keuhkokuume ja keuhkojen eosinofilia sekä korkean minuuttitilavuuden sydämen vajaatoiminta. Nämä eivät ole valmisteyhteenvedon tekstiä, vaan ne on varmistettava valmisteyhteenvedosta.

**Lääkeyhteisvaikutukset:** Yhteisvaikutuksia on kirjattu yhteensä 100, joista esimerkkeinä:
- **Merkittävät (Major):** sisapridi, klaritromysiini, dolasetroni, granisetroni, levofloksasiini (mahdollisesti QT-ajan pidentymiseen liittyviä)
- **Kohtalaiset (Moderate):** famotidiini, alosetroni, aprepitantti, asetyylisalisyylihappo, simetidiini, loperamidi, fenfluramiini sekä useita ulosteenpehmentäjiä ja laksatiiveja (esim. bisakodyyli, laktuloosi, magnesiumhydroksidi)

Valmisteyhteenvedon varoitukset ja vasta-aiheet tulee tarkistaa erikseen.

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold (odota)**

**Perustelu:**
- Ennuste perustuu lähinnä mallin samankaltaisuuteen hyväksytyn käyttöaiheen kanssa. Kliinisiä tutkimuksia ei ole, ja reaktiivisessa trombosytoosissa verihiutaleiden alentaminen ei yleensä ole aiheellista.

<!-- review:begin fi-lic-20261106-anagrelide-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kliinisiä tutkimuksia ei ole, ja reaktiivisessa trombosytoosissa verihiutaleiden alentaminen ei yleensä ole aiheellista. Lisäksi lääkkeen kaikki myyntiluvat Suomessa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-anagrelide-1 -->

**Eteenpäin siirtyminen edellyttää:**
- Vaikutusmekanismin tietojen täydentämistä (DrugBank)
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkimista Fimean sivuilta
- Kliinisen tarpeen osoittamista: potilasryhmä, jossa reaktiivinen trombosytoosi on vaikea ja hoitoresistentti
- Tutkimusnäyttöä (esim. tapaussarjoja tai pilottitutkimus) anagrelidin käytöstä tässä tilassa
- Selvitystä valmisteen saatavuudesta Suomessa

<!-- review:begin fi-lic-20261112-anagrelide-1 -->

> **Tarkistuskorjaus (2026-11-12)**: Alun perin tässä luki: ”Selvitystä peruutettujen myyntilupien syistä ja valmisteen saatavuudesta Suomessa” Poistettu: EMA:n tietojen (2026-11-09) mukaan anagrelidin molemmat myyntiluvat (EMEA/H/C/000480, EMEA/H/C/004585) ovat voimassa, joten peruutettuja lupia ei ole. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261112-anagrelide-1 -->

**Sivuhuomio:** Toinen ennustettu käyttöaihe, käänteinen Klippel–Trenaunayn oireyhtymä (TxGNN-pistemäärä 0,9959), perustuu pelkkään mallin ennusteeseen (L5), eikä sille ole tutkimuksia tai kirjallisuutta. Sille ei voida perustella mekanistista yhteyttä toimitetun aineiston pohjalta, ja suositus on myös Hold.

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi lääkkeen kaikki myyntiluvat Suomessa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Poistettu: ”peruutettujen myyntilupien syistä” | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 2 myyntilupaa (Xagrid (EMEA/H/C/000480), Anagrelide Viatris, aiemmin Anagrelide Mylan (EMEA/H/C/004585)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Agrylin (anagrelide hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb960074-99c1-4a73-941f-f0644a7ec219) |
| 2026-12-25 | Anagrelide Viatris (previously Anagrelide Mylan)-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Anagrelide Viatris (previously Anagrelide Mylan) — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/anagrelide-viatris-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

