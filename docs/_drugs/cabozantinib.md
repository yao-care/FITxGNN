---
layout: default
title: Cabozantinib
parent: Pelkkä mallin ennuste (L5)
nav_order: 94
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "CABOZANTINIB"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "angiolipoma"]
description: "Cabozantinib: ennustettu uusi käyttöaihe Liposarkooma (liposarcoma) (näytön taso L5). Alkuperäinen käyttöaihe: Carcinoma, Renal Cell"
---

# Cabozantinib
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

## Cabozantinib: Liposarkooma (liposarcoma)
{: .text-alpha }

## Yhteenveto

Kabotsantinibi on monikinaasi-inhibiittori, jota on käytetty munuaissolusyövän, maksasolusyövän ja kilpirauhasen kasvainten hoitoon. TxGNN-malli ennustaa sen voivan tehota **liposarkoomaan** (ennustepisteet 0,9983). Tälle ennusteelle on tällä hetkellä **1 kliininen tutkimus** ja **1 julkaisu**, ja näyttö on rajallista. Vahvin näyttö liittyy **luokittelemattomaan munuaissolusyöpään**, jota tukee **4 vaiheen 2 tutkimusta** ja **7 julkaisua**. Munuaissolusyöpä kuuluu kuitenkin jo lääkkeen alkuperäisiin käyttöaiheisiin.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Carcinoma, Renal Cell;Carcinomas, Hepatocellular; Thyroid Neoplasms |
| Ennustettu uusi käyttöaihe | Liposarkooma (liposarcoma) |
| TxGNN-ennustepisteet | 0,9983 |
| Näytön taso | L5 (liposarkooma); L1 (munuaissyöpä, joka on jo alkuperäinen käyttöaihe) |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 2/2) |
| Myyntilupien määrä | 2 (voimassa: 2) |
| Suositeltu päätös | Hold (liposarkooma); Proceed with Guardrails (luokittelematon munuaissolusyöpä) |

**Huomio:** ennustelistalla liposarkooma on sijalla 1, mutta sen tuki on pienen satunnaistetun vaiheen 2 tutkimuksen varassa. Seuraavat kohdat keskittyvät ensisijaiseen ennusteeseen, ja lopussa on lyhyt vertailu muihin ennusteisiin.

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Cabozantinib (epävirallinen käännös): ”In vitro -biokemiallisissa määrityksissä ja/tai solumäärityksissä kabotsantinibin on osoitettu estävän MET:n, VEGFR-1:n, -2:n ja -3:n, AXL:n, RET:n, ROS1:n, TYRO3:n, MER:n, KIT:n, TRKB:n, FLT-3:n ja TIE-2:n tyrosiinikinaasiaktiivisuutta. Nämä reseptorityrosiinikinaasit osallistuvat sekä normaaliin solutoimintaan että patologisiin prosesseihin, kuten onkogeneesiin, etäpesäkkeiden muodostumiseen, kasvaimen angiogeneesiin, lääkeresistenssiin ja kasvaimen mikroympäristön ylläpitoon.” Englanninkielinen alkuteksti: "In vitro biochemical and/or cellular assays have shown that cabozantinib inhibits the tyrosine kinase activity of MET, VEGFR-1, -2 and -3, AXL, RET, ROS1, TYRO3, MER, KIT, TRKB, FLT-3, and TIE-2. These receptor tyrosine kinases are involved in both normal cellular function and pathologic processes such as oncogenesis, metastasis, tumor angiogenesis, drug resistance, and maintenance of the tumor microenvironment." ([DailyMed: Cabometyx (cabozantinib) prescribing information, Exelixis, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5), versio 2025-10-19; haettu 2026-11-19). Tunnetun tiedon mukaan kabotsantinibi estää VEGFR2-, MET- ja AXL-kinaaseja. Näiden reittien tiedetään liittyvän verisuonten uudismuodostukseen ja kasvaimen etenemiseen myös sarkoomissa.

Alkuperäiset käyttöaiheet, kuten munuaissolusyöpä, ovat kasvaimia, joissa samat signalointireitit ovat keskeisiä. Tämä tekee mekanistisesti uskottavaksi, että lääke voisi tehota myös pehmytkudossarkoomiin ja liposarkoomaan. Liposarkoomaspesifistä näyttöä ei kuitenkaan vielä ole. Tutkimus koskee sekalaista pehmytkudossarkoomapotilasryhmää, jossa liposarkooma on korkeintaan osaryhmä.

Luokittelemattoman munuaissolusyövän kohdalla perustelu on vahvempi: MET- ja VEGF-reitit ovat merkityksellisiä ei-kirkassolusyövissä, ja useat vaiheen 2 tutkimukset sekä takautuvat aineistot osoittavat lääkkeen tehoavan niihin.

<!-- review:begin fi-lic-20261106-cabozantinib-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Molemmat myyntiluvat on peruutettu, eikä voimassa olevia valmisteita ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-cabozantinib-1 -->

## Kliininen tutkimusnäyttö

### Liposarkooma (ennuste 1)

| Tutkimusnumero | Vaihe | Tila | Osallistujia | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT05836571](https://clinicaltrials.gov/study/NCT05836571) | Vaihe 2 | Aktiivinen, ei rekrytoi | 66 | Satunnaistettu tutkimus: ipilimumabi + nivolumabi verrattuna samaan yhdistelmään kabotsantinibin kanssa pitkälle edenneessä pehmytkudossarkoomassa. Tuloksia ei vielä ole. |

| Tutkimusnumero | Vaihe | Tila | Osallistujia | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT04413123](https://clinicaltrials.gov/study/NCT04413123) | Vaihe 2 | Aktiivinen, ei rekrytoi | 60 | Kabotsantinibi + nivolumabi + ipilimumabi pitkälle edenneessä ei-kirkassolusyövässä |
| [NCT03541902](https://clinicaltrials.gov/study/NCT03541902) | Vaihe 2 | Aktiivinen, ei rekrytoi | 32 | CaboSun II: kabotsantinibi vs. sunitinibi varianttihistologian munuaissyövässä |
| [NCT03635892](https://clinicaltrials.gov/study/NCT03635892) | Vaihe 2 | Aktiivinen, ei rekrytoi | 60 | Nivolumabi + kabotsantinibi ei-kirkassolusyövässä |
| [NCT04071223](https://clinicaltrials.gov/study/NCT04071223) | Vaihe 2 | Aktiivinen, ei rekrytoi | 98 | Radium-223 + kabotsantinibi munuaissyövässä, jossa luustoetäpesäkkeitä |

## Kirjallisuusnäyttö

### Liposarkooma

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [41770651](https://pubmed.ncbi.nlm.nih.gov/41770651/) | 2026 | Vaiheen 1 tutkimus | Am J Clin Oncol | Neoadjuvantti kabotsantinibi yhdessä sädehoidon kanssa raajojen sarkoomissa: arvioitiin samanaikaisen hoidon turvallisuutta (fisteli- ja perforaatioriski) |

### Luokittelematon munuaissolusyöpä (valikoima)

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [35298296](https://pubmed.ncbi.nlm.nih.gov/35298296/) | 2022 | Vaiheen 2 tutkimus | J Clin Oncol | Kabotsantinibi + nivolumabi ei-kirkassolusyövässä, genomiset korrelaatit |
| [38782695](https://pubmed.ncbi.nlm.nih.gov/38782695/) | 2024 | Vaiheen 2 tutkimus (päivitys) | Eur Urol | Päivitetyt tulokset papillaari-, luokittelemattomassa ja translokaatioon liittyvässä munuaissyövässä, seuranta 34 kk |
| [30827746](https://pubmed.ncbi.nlm.nih.gov/30827746/) | 2019 | Takautuva kohorttitutkimus | Lancet Oncol | Kabotsantinibin teho ja toksisuus ei-kirkassolusyövässä |
| [30380460](https://pubmed.ncbi.nlm.nih.gov/30380460/) | 2018 | Takautuva analyysi | Eur J Cancer | Kabotsantinibi metastaattisessa ei-kirkassolusyövässä |
| [42366526](https://pubmed.ncbi.nlm.nih.gov/42366526/) | 2026 | Takautuva monikeskustutkimus | Oncoimmunology | Kabotsantinibi + nivolumabi, 62 potilasta Etelä-Koreassa |
| [41558869](https://pubmed.ncbi.nlm.nih.gov/41558869/) | 2026 | Takautuva kohortti | Eur Urol Oncol | IMDC-aineisto: ensilinjan hoitojen tulokset ei-kirkassolusyövän alatyypeittäin |
| [40597937](https://pubmed.ncbi.nlm.nih.gov/40597937/) | 2025 | Tapausselostus | BMC Nephrol | Luokittelematon munuaissolusyöpä, jossa monielinmetastaasit, hoidettu leikkauksella ja kohdennetulla hoidolla |

## Myyntilupatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/002640 | Cometriq | cabozantinib | Thyroid Neoplasms | Voimassa |
| EMEA/H/C/004163 | Cabometyx | cabozantinib (s)-malate | Carcinoma, Renal Cell; Carcinomas, Hepatocellular | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-cabozantinib-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Cabometyx-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004163), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Munuaissyöpä (RCC)
> CABOMETYX on tarkoitettu monoterapiana edenneen munuaissyövän

Lähde: [Cabometyx — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/cabometyx-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004163; valmistetiedot päivitetty 15/10/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-cabozantinib-1 -->

## Sytotoksisuus

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Kohdennettu hoito (monityrosiinikinaasi-inhibiittori), ei perinteinen sytostaatti |
| Luuydinsuppression riski | Katso valmisteyhteenvedon varoitukset ja huomautukset |
| Oksennusta aiheuttava vaikutus | Katso valmisteyhteenvedon varoitukset ja huomautukset |
| Seurattavat parametrit | Verenkuva, maksa- ja munuaisarvot, elektrolyytit, verenpaine |
| Käsittelysuojaus | Noudatettava sytotoksisten lääkkeiden käsittelyohjeita |

## Turvallisuusnäkökohdat

**Lääkeinteraktiot:** tietokannasta löytyi 100 interaktiota; alla merkittävimmät esimerkit.

- **Merkittävä (Major):** asetyylisalisyylihappo, sisapridi, klaritromysiini, dolasetroni, granisetroni, levofloksasiini
- **Kohtalainen (Moderate):** loperamidi, aprepitantti, deksametasoni, bisakodyyli, risiiniöljy, klotrimatsoli, deksfenfluramiini, fenfluramiini, glyseroli, glyserolifenyylibutyraatti, laktitoli, laktuloosi, magnesiumsitraatti
- **Lievä (Minor):** fidaksomisiini

Lisäksi liposarkooma-ennusteen yhteydessä kirjallisuudessa nostetaan esiin fisteli- ja perforaatioriski yhdistettynä sädehoitoon.

Varoitusten ja vasta-aiheiden osalta katso valmisteyhteenveto.

## Muut ennusteet lyhyesti

| Ennuste | Pisteet | Näytön taso | Päätös |
|------|------|------|------|
| Liposarkooma | 0.9983 | L5 | Hold / tutkimuskysymys |
| Munasarjan myksoidi liposarkooma | 0.9980 | L5 | Hold |
| Munuaiskarsinooma | 0.9966 | L5 | Proceed with Guardrails (jo alkuperäinen käyttöaihe) |
| Amyotrofinen lateraaliskleroosi | 0.9966 | L5 | Hold |
| Parasagittaalinen parieto-okkipitaalinen polymikrogyria | 0.9963 | L5 | Hold |
| Angiolipooma | 0.9963 | L5 | Hold |

Munuaiskarsinooman L1-näyttö perustuu vaiheen 3 tutkimuksiin (METEOR, CheckMate 9ER, CONTACT-03, COSMIC-313), mutta kyseessä on vakiintunut käyttö eikä aito uudelleenkäyttö. ALS:n, polymikrogyrian ja angiolipooman ennusteet vaikuttavat graafin tuottamilta artefakteilta.

## Johtopäätös ja jatkotoimet

**Päätös: Hold (liposarkooma); Proceed with Guardrails (luokittelematon munuaissolusyöpä)**

**Perustelu:**
- Liposarkoomaa tukee vain yksi pieni, vielä tuloksia julkaisematon sekapotilasryhmän vaiheen 2 tutkimus ja yksi vaiheen 1 turvallisuustutkimus, joten ennuste on toistaiseksi tutkimuskysymys.
- Luokittelemattomassa munuaissolusyövässä on useita vaiheen 2 tutkimuksia ja takautuvia aineistoja, mutta vaiheen 3 näyttöä ei ole ja histologia on heterogeeninen.

**Jatkon edellytykset:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (Fimea) on selvitettävä; tämä on tällä hetkellä estävä tietoaukko turvallisuusarviolle.
- Vaikutusmekanismitiedot on täydennettävä (DrugBank).
- NCT05836571:n tulokset ja liposarkoomaspesifiset alaryhmäanalyysit on odotettava.
- Nykyinen saatavuus (esim. keskitetty EU-myyntilupa) on selvitettävä.
- Yhteisvaikutusten hallintasuunnitelma (erityisesti QT-aikaa pidentävät ja CYP3A4:n kautta vaikuttavat lääkkeet) ja turvallisuusseurantasuunnitelma on laadittava.

<!-- review:begin fi-lic-20261106-cabozantinib-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Suomen myyntilupien peruutuksen syy ja nykyinen saatavuus (esim. keskitetty EU-myyntilupa) on selvitettävä.” Poistettu: väite oli ristiriidassa myyntilupatietojen kanssa (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-cabozantinib-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Molemmat myyntiluvat on peruutettu, eikä voimassa olevia valmisteita ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Suomen myyntilupien peruutuksen syy ja n” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 2 myyntilupaa (Cabometyx (EMEA/H/C/004163), Cometriq (EMEA/H/C/002640)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Cabometyx (cabozantinib) prescribing information, Exelixis, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5) |
| 2026-12-25 | Cabometyx-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Cabometyx — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/cabometyx-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

