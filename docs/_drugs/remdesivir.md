---
layout: default
title: Remdesivir
parent: Pelkkä mallin ennuste (L5)
nav_order: 373
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "REMDESIVIR"
predicted_indications: ["multiple endocrine neoplasia", "HIV infectious disease", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "homozygous familial hypercholesterolemia"]
description: "Remdesivir: ennustettu uusi käyttöaihe Multiple endocrine neoplasia (näytön taso L5). Alkuperäinen käyttöaihe: COVID-19 virus infection"
---

# Remdesivir
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **6** kpl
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

## Remdesivir: Multiple endocrine neoplasia
{: .text-alpha }

## Yhden lauseen yhteenveto

Remdesiviiri on antiviraalinen lääke, jota on alun perin käytetty COVID-19-virusinfektion hoitoon.
TxGNN-malli ennustaa sen voivan tehota **moniin endokriiniseen neoplasiaan** (korkein pistemäärä), mutta tälle ennusteelle ei löydy **yhtään kliinistä tutkimusta eikä julkaisua**.
Ennuste perustuu pelkästään tietoverkkoon pohjautuvaan mallinnukseen.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | COVID-19 virus infection |
| Ennustettu uusi käyttöaihe | Multiple endocrine neoplasia |
| TxGNN-ennustepistemäärä | 0.9950 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohtien ”Mechanism of Action” ja ”Microbiology” mukaan valmisteesta Remdesivir (epävirallinen käännös): ”Remdesiviiri on viruslääke, joka vaikuttaa vakavaa akuuttia hengitystieoireyhtymää aiheuttavaan koronavirus 2:een (SARS-CoV-2). […] Remdesiviiri estää SARS-CoV-2:n RNA-riippuvaista RNA-polymeraasia (RdRp), joka on välttämätön viruksen replikaatiolle. Remdesiviiri on adenosiininukleotidiaihiolääke, joka jakautuu soluihin, joissa karboksiesteraasi 1 ja/tai katepsiini A metaboloi sen solutyypistä riippuen nukleosidimonofosfaattivälituotteeksi.” Englanninkielinen alkuteksti: "Remdesivir is an antiviral drug with activity against severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2). […] Remdesivir is an inhibitor of the SARS-CoV-2 RNA-dependent RNA polymerase (RdRp), which is essential for viral replication. Remdesivir is an adenosine nucleotide prodrug that distributes into cells where it is metabolized to a nucleoside monophosphate intermediate by carboxyesterase 1 and/or cathepsin A, depending upon the cell type." ([DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca), versio 2026-07-29; haettu 2026-11-19). Tunnetun tiedon mukaan remdesiviiri on nukleotidianalogin esilääke, joka estää viruksen RNA-riippuvaista RNA-polymeraasia. Sen teho COVID-19:ssä on osoitettu.

Multippeli endokriininen neoplasia on perinnöllinen kasvainoireyhtymä (esim. MEN1- ja RET-mutaatiot), jolla ei ole virusten RNA-polymeraasiin liittyvää kohdetta. Tunnistettavaa mekanistista yhteyttä alkuperäisen ja ennustetun käyttöaiheen välillä ei siis ole. Korkea pistemäärä (0,995) on vain verkkopohjainen ennuste, jolta puuttuu biologinen tuki.

**Muut ennustetut käyttöaiheet** (kaikki suositus Hold):

| Sija | Käyttöaihe | Pistemäärä | Näytön taso | Huomio |
|---|---|---|---|---|
| 2 | HIV-infektio | 0,9932 | L4 | Käsitteellinen yhteys (RNA-virus, nukleotidianalogi), mutta HIV-spesifistä vaikutusta ei ole osoitettu |
| 3 | Kissan hankinnainen immuunikatooireyhtymä | 0,9907 | L5 | Eläinlääketieteellinen käyttöaihe, ei tukea |
| 4 | Apinan immuunikatovirusinfektio (SIV) | 0,9907 | L5 | Lähinnä eläinmalli, ei kliininen käyttöaihe |
| 5 | Neurokehityshäiriö (ataksinen kävely, puheen puuttuminen) | 0,9903 | L5 | Ei uskottavaa mekanistista yhteyttä |
| 6 | Homotsygoottinen familiaalinen hyperkolesterolemia | 0,9903 | L5 | Ei uskottavaa mekanistista yhteyttä |

---

## Kliinisen tutkimuksen näyttö

Ensisijaiselle ennusteelle (multippeli endokriininen neoplasia) ei ole rekisteröityjä kliinisiä tutkimuksia.

Toiseksi sijoittuneelle HIV-ennusteelle löytyi yksi tutkimus, jonka relevanssi on heikko (luokka C):

| Tutkimusnumero | Vaihe | Tila | Osallistujat | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT04385719](https://clinicaltrials.gov/study/NCT04385719) | Vaihe 2 | Päättynyt | 24 | Avoin satunnaistettu kerta-annostutkimus terveillä ugandalaisilla vapaaehtoisilla: tenofoviiri/lamivudiini- tai atatsanaviiri/ritonaviiri-yhdistelmien vaikutus remdesiviirin farmakokinetiikkaan. Kyse on lääkeinteraktio-/farmakokinetiikkatutkimuksesta, ei remdesiviirin tehosta HIV:n hoidossa. |

---

## Kirjallisuusnäyttö

Ensisijaiselle ennusteelle ei ole kirjallisuutta. Alla on tärkeimmät HIV-ennusteeseen liittyvät julkaisut. Ne käsittelevät lähes yksinomaan COVID-19:ää, eivät remdesiviirin HIV-tehoa.

<!-- review:begin fi-lic-20261106-remdesivir-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Myyntilupa (valmistaja Gilead Sciences Ireland UC) on tilassa peruutettu. Voimassa olevia myyntilupia ei ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-remdesivir-1 -->

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [33264556](https://pubmed.ncbi.nlm.nih.gov/33264556/) | 2021 | RCT | N Engl J Med | WHO:n Solidarity-tutkimuksen väliraportti: uudelleenkäytettyjen viruslääkkeiden (mm. remdesiviiri) vaikutus sairaalahoidettujen COVID-19-potilaiden kuolleisuuteen |
| [35817072](https://pubmed.ncbi.nlm.nih.gov/35817072/) | 2022 | RCT | Lancet Respir Med | Tiksagevimabi-silgavimabi sairaalahoidetuilla COVID-19-potilailla, jotka saivat remdesiviiriä ja tavanomaista hoitoa |
| [42017206](https://pubmed.ncbi.nlm.nih.gov/42017206/) | 2026 | RCT | Clin Infect Dis | Ensitrelviiri sairaalahoidetuilla aikuisilla COVID-19-potilailla, vaiheen 3 tutkimus |
| [41136410](https://pubmed.ncbi.nlm.nih.gov/41136410/) | 2025 | Katsaus | Nat Rev Dis Primers | Akuutin SARS-CoV-2-infektion yleiskatsaus |
| [34696838](https://pubmed.ncbi.nlm.nih.gov/34696838/) | 2021 | Katsaus | The Enzymes | Nukleotidianalogien RNA-replikaation estomekanismit; vertailu SARS-CoV-2:n RdRp:hen, HIV:n käänteiskopioijaentsyymiin ja hepatiitti C:n RdRp:hen |
| [38675889](https://pubmed.ncbi.nlm.nih.gov/38675889/) | 2024 | Kohortti | Viruses | Remdesiviiriresistenssiä ei havaittu vaiheen 3 SIMPLE-tutkimuksissa (COVID-19) |
| [34859557](https://pubmed.ncbi.nlm.nih.gov/34859557/) | 2022 | Kohortti | HIV Med | HIV-positiivisten COVID-19-potilaiden mahdolliset lääkeinteraktiot antiretroviraalisten ja COVID-19-lääkkeiden välillä |
| [35229634](https://pubmed.ncbi.nlm.nih.gov/35229634/) | 2022 | Prekliininen | mBio | Kobisistaatti tehostaa remdesiviirin vaikutusta SARS-CoV-2:ta vastaan soluissa ja hamstereilla |
| [36097825](https://pubmed.ncbi.nlm.nih.gov/36097825/) | 2023 | Kohortti | Clin Infect Dis | Subgenomisen RNA:n seuranta remdesiviirihoidon vasteen arvioinnissa COVID-19-potilailla |
| [33002954](https://pubmed.ncbi.nlm.nih.gov/33002954/) | 2020 | Katsaus | Curr Opin HIV AIDS | Uudelleenkäytettyjen lääkkeiden katsaus COVID-19:n hoidossa |

---

## Markkinatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/005622 | Veklury | remdesivir | COVID-19 virus infection | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-remdesivir-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Veklury-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/005622), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Veklury on tarkoitettu koronavirustaudin 2019 (COVID-19) hoitoon aikuisille ja pediatrisille potilaille (vähintään 4 viikon ikäisille, joiden paino on vähintään 3 kg)
> • joilla on keuhkokuume ja jotka tarvitsevat lisähappea (pieni- ja suurivirtauksista happihoitoa tai muuta noninvasiivista ventilaatiota hoidon alussa)

Lähde: [Veklury — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/veklury-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/005622; valmistetiedot päivitetty 01/12/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-remdesivir-1 -->

## Turvallisuusnäkökohdat

**Lääkeyhteisvaikutukset:** Tietokannasta löytyi yhteensä 100 mahdollista yhteisvaikutusta. Ensimmäiset 20 ovat kaikki tasoa "kohtalainen" (Moderate), mm.:
- Antibiootit: doksisykliini, minosykliini, tetrasykliini, klaritromysiini, levofloksasiini, vankomysiini, kanamysiini, neomysiini
- Amfoterisiini B (myös lipidikompleksi)
- Diabeteslääkkeet: akarboosi, pioglitatsoni
- Muut: bupropioni, naltreksoni, mesalatsiini, balsalatsidi, olsalatsiini, kenodeoksikoolihappo, oksandroloni, oksymetoloni

Muista varoituksista ja vasta-aiheista katso valmisteyhteenveto.

---

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold (odota)**

**Perustelut:**
- Ensisijaiselle ennusteelle (multippeli endokriininen neoplasia) ei ole kliinistä tai kirjallista näyttöä eikä uskottavaa mekanistista yhteyttä, joten ennuste on vain mallipohjainen (L5).

<!-- review:begin fi-lic-20261106-remdesivir-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ensisijaiselle ennusteelle (multippeli endokriininen neoplasia) ei ole kliinistä tai kirjallista näyttöä eikä uskottavaa mekanistista yhteyttä, joten ennuste on vain mallipohjainen (L5). Lisäksi Suomen myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-remdesivir-2 -->

**Jatkamiseksi tarvitaan:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden selvitys (Fimean sivusto), sillä turvallisuusseulonta ei ole mahdollista ilman niitä
- Vaikutusmekanismitiedot (esim. DrugBank-kyselyllä) mekanistisen yhteyden arviointiin
- Prekliininen näyttö, joka tukisi ennustettua käyttöaihetta, ennen kuin kliinisiä tutkimuksia harkitaan
- Mahdollisesti uusi arvio HIV-ennusteesta (L4), jos remdesiviirin HIV-spesifistä aktiivisuutta voidaan osoittaa

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Myyntilupa (valmistaja Gilead Sciences Ireland UC) on tilassa peruutettu. Voimassa olevia myyntilupia ei ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi Suomen myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca) |
| 2026-12-25 | Veklury-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Veklury — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/veklury-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

