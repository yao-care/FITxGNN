---
layout: default
title: Enfortumab Vedotin
parent: Pelkkä mallin ennuste (L5)
nav_order: 164
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "ENFORTUMAB VEDOTIN"
predicted_indications: ["leprosy", "multiple endocrine neoplasia", "cytomegalovirus infection", "candidiasis", "cerebral infarction", "HIV infectious disease", "homozygous familial hypercholesterolemia", "infectious bovine rhinotracheitis", "malignant catarrh"]
description: "Enfortumab Vedotin: ennustettu uusi käyttöaihe Lepra (leprosy) (näytön taso L5). Alkuperäinen käyttöaihe: Carcinoma, Transitional Cell"
---

# Enfortumab Vedotin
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

## Enfortumab Vedotin: Lepra (leprosy)
{: .text-alpha }

## Yhteenveto

Enfortumabivedotiini on Nectin-4-kohdennettu vasta-aine-lääkekonjugaatti (MMAE-toksiini), jota on alun perin käytetty siirtymäsolusyövän (urotelikarsinooma) ja virtsatiesyöpien hoitoon.
TxGNN-malli ennustaa sen mahdolliseksi käyttöaiheeksi **lepran**, mutta ennuste perustuu pelkästään laskennalliseen malliin: **kliinisiä tutkimuksia ei ole** eikä **lepraa tukevaa kirjallisuutta** ole löytynyt.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Carcinoma, Transitional Cell;Urologic Neoplasms |
| Ennustettu uusi käyttöaihe | Lepra (leprosy) |
| TxGNN-ennustepisteet | 0.9953 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on (tai ei ole) perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Enfortumab Vedotin (epävirallinen käännös): ”Enfortumabivedotiini-ejfv on ADC. Vasta-aine on ihmisen IgG1-kappa-vasta-aine, joka kohdistuu Nectin-4:ään, solujen pinnalla sijaitsevaan adheesioproteiiniin. Pienimolekyylinen MMAE on mikrotubuluksia hajottava aine, joka on liitetty vasta-aineeseen proteaasilla pilkottavan linkkerin välityksellä.” Englanninkielinen alkuteksti: "Enfortumab vedotin-ejfv is an ADC. The antibody is a human IgG1 kappa directed against Nectin-4, an adhesion protein located on the surface of cells. The small molecule, MMAE, is a microtubule-disrupting agent, attached to the antibody via a protease-cleavable linker." ([DailyMed: Padcev Ejfv (enfortumab vedotin) prescribing information, SEAGEN INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5631d3e-4604-4363-8f20-11dfc5a4a8ed), versio 2026-08-04; haettu 2026-11-19). Tunnetun tiedon mukaan enfortumabivedotiini on Nectin-4-kohdennettu vasta-aine-lääkekonjugaatti, jonka MMAE-osa tuhoaa Nectin-4:ää ilmentäviä kasvainsoluja häiritsemällä mikrotubuluksia. Teho urotelisyövässä on osoitettu.

Mikään käytettävissä oleva tieto ei yhdistä Nectin-4-kohdennusta tai mikrotubulusten häirintää *Mycobacterium leprae* -infektioon. Korkea TxGNN-pistemäärä (0.9953) on laskennallinen ennuste, ja se tulee TxGNN-mallista (syväoppiminen). Se voi heijastaa mallin oppimia samankaltaisuuksia toisiinsa liittyvien tautien välillä, ei biologista näyttöä.

Muut mallin tuottamat ennusteet ovat samalla tavalla heikosti perusteltuja:

- **Multippeli endokriininen neoplasia** (0.9943): spekulatiivinen, ei tutkimuksia eikä kirjallisuutta. Syöpäindikaationa ennakkoon uskottavampi kuin infektiot, mutta näyttöä ei ole.
- **Sytomegalovirusinfektio** (0.9936, L4): ainoa julkaisu on tapausselostus vaikeasta haavaisesta ruokatorvitulehduksesta enfortumabivedotiini–pembrolitsumabi-hoidon jälkeen. Se on haittatapahtumailmoitus, joka viittaa pikemminkin riskiin kuin hyötyyn.
- **Kandidiaasi** (0.9930, L4): ainoa julkaisu on FAERS-lääketurvatutkimus vasta-aine-lääkekonjugaattien riskisignaaleista virtsarakkosyövässä. Se puhuu käyttöä vastaan.
- **Aivoinfarkti** (0.9923), **HIV-infektio** (0.9919), **homotsygoottinen familiaalinen hyperkolesterolemia** (0.9918): ei uskottavaa mekanistista yhteyttä, ei tutkimuksia.
- **Nautojen tarttuva nuha (IBR)** ja **malignikatarri** (0.9913): eläintauteja, jotka eivät liity ihmisen lääkehoitoon; todennäköisesti mallin oppimia samankaltaisuuksia, ei biologista näyttöä.

---

## Kliiniset tutkimukset

Ei tällä hetkellä rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Lepran osalta aiheeseen liittyvää kirjallisuutta ei ole saatavilla.

Muiden ennustettujen käyttöaiheiden osalta löytyi vain kaksi haittatapahtumiin liittyvää julkaisua:

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [42647281](https://pubmed.ncbi.nlm.nih.gov/42647281/) | 2026 | Tapausselostus | Reports (MDPI) | Vaikea diffuusi haavainen ruokatorvitulehdus potilaalla, jolla oli etäpesäkkeinen urotelikarsinooma ja jota hoidettiin enfortumabivedotiinilla ja pembrolitsumabilla (liittyy CMV-ennusteeseen) |
| [41341429](https://pubmed.ncbi.nlm.nih.gov/41341429/) | 2025 | Lääketurvatutkimus (FAERS, retrospektiivinen) | Clinical Epidemiology | Vasta-aine-lääkekonjugaattien riskisignaalit virtsarakkosyövässä (liittyy kandidiaasiennusteeseen) |

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/005392 | Padcev | Enfortumab vedotin | Carcinoma, Transitional Cell; Urologic Neoplasms | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-enfortumab_vedotin-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Padcev-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/005392), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Lihasinvasiivinen virtsarakkosyöpä
> Padcev yhdessä pembrolitsumabin kanssa, neoadjuvanttihoitona ja radikaalin kystektomian jälkeen adjuvanttihoitona, on tarkoitettu hoidoksi sellaisille aikuispotilaille, joilla on leikkaukseen soveltuva lihasinvasiivinen virtsarakkosyöpä.

Lähde: [Padcev — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/padcev-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/005392; valmistetiedot päivitetty 16/11/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-enfortumab_vedotin-1 -->

## Sytotoksisuus

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Vasta-aine-lääkekonjugaatti (Nectin-4-kohdennettu, MMAE-mikrotubulusinhibiittori); kohdennettu hoito, johon liittyy sytotoksinen kuorma |
| Myelosuppression riski | Katso valmisteyhteenvedon varoitukset ja käyttöön liittyvät varotoimet |
| Emetogeenisuusluokitus | Katso valmisteyhteenvedon varoitukset ja käyttöön liittyvät varotoimet |
| Seurattavat parametrit | Katso valmisteyhteenveto; yleisesti verenkuva sekä maksa- ja munuaisarvot |
| Käsittelysuojaus | Noudatettava sytotoksisten lääkkeiden käsittelyohjeita |

---

## Turvallisuusnäkökohdat

**Lääkeyhteisvaikutukset:** Yhteisvaikutuskyselyssä löytyi yhteensä 100 yhteisvaikutusta. Merkittävin on:

- **Klaritromysiini**: vakava (Major) yhteisvaikutus.

Useimmat muut listatut yhteisvaikutukset on luokiteltu kohtalaisiksi (Moderate), mm. diabeteslääkkeet: akarboosi, metformiini, pioglitatsoni, glimepiridi, glipitsidi, glibenklamidi, kanagliflotsiini, dapagliflotsiini, empagliflotsiini, linagliptiini, saksagliptiini sekä GLP-1-agonistit (eksenatidi, dulaglutidi, albiglutidi), sekä aprepitantti.

Varoituksista ja vasta-aiheista tietoa ei ole saatavilla; ne on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu pelkästään TxGNN-pisteisiin (näytön taso L5). Kliinisiä tutkimuksia tai tukevaa kirjallisuutta ei ole, eikä biologista yhteyttä lepraan ole osoitettu.
- Ainoat muihin ennusteisiin liittyvät julkaisut ovat haittatapahtumaraportteja, jotka viittaavat riskiin eikä hyötyyn.

<!-- review:begin fi-lic-20261106-enfortumab_vedotin-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ainoat muihin ennusteisiin liittyvät julkaisut ovat haittatapahtumaraportteja, jotka viittaavat riskiin eikä hyötyyn. Lisäksi Suomen myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-enfortumab_vedotin-1 -->

**Eteenpäin siirtyminen edellyttää:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkimista Fimean sivuilta (estää turvallisuusseulonnan jatkamisen)
- Vaikutusmekanismitietojen täydentämistä (esim. DrugBankista)
- Mekanistisen perustelun selvittämistä lepralle (esim. Nectin-4-ilmentymä tai muu biologinen yhteys) sekä prekliinistä näyttöä
- Myyntilupatilanteen ja saatavuuden selvittämistä Suomessa

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi Suomen myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Padcev (EMEA/H/C/005392) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Padcev Ejfv (enfortumab vedotin) prescribing information, SEAGEN INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5631d3e-4604-4363-8f20-11dfc5a4a8ed) |
| 2026-12-25 | Padcev-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Padcev — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/padcev-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

