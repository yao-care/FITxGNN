---
layout: default
title: Nevirapine
parent: Pelkkä mallin ennuste (L5)
nav_order: 302
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "NEVIRAPINE"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Nevirapine: ennustettu uusi käyttöaihe Feline acquired immunodeficiency syndrome (näytön taso L5). Alkuperäinen käyttöaihe: HIV Infections"
---

# Nevirapine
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

## Nevirapine: Feline acquired immunodeficiency syndrome
{: .text-alpha }

## Yhden lauseen yhteenveto

Nevirapiini on ei-nukleosidirakenteinen käänteiskopioijaentsyymin estäjä (NNRTI), jota on alun perin käytetty HIV-infektion hoitoon.
TxGNN-malli ennustaa sen voivan tehota **kissan hankinnaiseen immuunikatoon (FIV)**, mutta tukena on vain **1 prekliininen julkaisu** eikä yhtään kliinistä tutkimusta.
Kyseessä on eläinlääketieteellinen käyttöaihe, jolla ei ole suoraa merkitystä ihmisen hoidossa.

---

## Pikakatsaus

| Kohde | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | HIV Infections |
| Ennustettu uusi käyttöaihe | Feline acquired immunodeficiency syndrome |
| TxGNN-ennustepistemäärä | 0.9985 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

Nevirapiini estää HIV-1:n käänteiskopioijaentsyymiä sitoutumalla ei-kilpailevasti entsyymin sitoutumistaskuun. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohtien ”Mechanism of Action” ja ”Microbiology” mukaan valmisteesta Nevirapine (epävirallinen käännös): ”Nevirapiini on antiretroviraalinen lääke. […] Nevirapiini on HIV-1:n ei-nukleosidirakenteinen käänteiskopioijaentsyymin estäjä (NNRTI). Nevirapiini sitoutuu suoraan käänteiskopioijaentsyymiin (RT) ja estää RNA-riippuvaisen ja DNA-riippuvaisen DNA-polymeraasiaktiivisuuden aiheuttamalla häiriön entsyymin katalyyttisessä kohdassa.” Englanninkielinen alkuteksti: "Nevirapine is an antiretroviral drug. […] Nevirapine is a non-nucleoside reverse transcriptase inhibitor (NNRTI) of HIV-1. Nevirapine binds directly to reverse transcriptase (RT) and blocks the RNA-dependent and DNA-dependent DNA polymerase activities by causing a disruption of the enzyme's catalytic site." ([DailyMed: nevirapine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f6c3eed-2a5d-46ed-9a7c-59715f338a15), versio 2026-10-08; haettu 2026-11-19).

FIV on HIV:n tavoin lentivirus, jolla on samankaltainen käänteiskopioijaentsyymi, joten mekanistinen perustelu on olemassa. NNRTI-lääkkeillä on kuitenkin yleensä rajallinen teho muihin kuin HIV-1-lentiviruksiin, koska sitoutumistaskun rakenne eroaa. Korkea TxGNN-pistemäärä heijastaa todennäköisesti verkostoläheisyyttä HIV-käyttöaiheeseen eikä osoitettua tehoa.

Muut ennustetut käyttöaiheet:
- **Apinan immuunikatovirusinfektio (SIV)**: Luonnollinen SIV on yleensä luontaisesti resistentti NNRTI-lääkkeille. Vaikutus havaitaan lähinnä SHIV-rakenteissa, joissa on HIV-1:n käänteiskopioijaentsyymi. Näyttö on prekliinistä ja malleihin perustuvaa (L4).
- **Neurokehityshäiriö (ataksinen kävely, puheen puuttuminen, aivokuoren valkoisen aineen vähyys)**: Selvää mekanistista yhteyttä ei löydy, eikä tukevaa kirjallisuutta ole (L5). Pistemäärä 0,9982 on pelkkä laskennallinen ennuste.

---

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Ensisijaisen ennustetun käyttöaiheen (FIV) kirjallisuus:

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [38031646](https://pubmed.ncbi.nlm.nih.gov/38031646/) | 2023 | Prekliininen biokemiallinen ja rakenteellinen tutkimus | Journal of Veterinary Science | Vertaili nevirapiinin, efavirentsin ja rilpiviriinin NNRTI-vaikutusta kissan ja ihmisen immuunikatoviruksiin; tavoitteena arvioida NNRTI-lääkkeiden potentiaalia FIV-infektion hoidossa. |

Toissijaisen ennustetun käyttöaiheen (SIV) tärkeimmät julkaisut:

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro -herkkyystutkimus | Antiviral Therapy | Arvioitiin 16 hyväksytyn lääkkeen tehoa HIV-2-, SIV- ja SHIV-kantoja vastaan. |
| [15564466](https://pubmed.ncbi.nlm.nih.gov/15564466/) | 2004 | In vitro -karakterisointi | Journal of Virology | NNRTI-lääkkeet kohdistuvat HIV-1:n käänteiskopioijaentsyymiin eivätkä estä SIV:n entsyymiä tehokkaasti; SIV-HIV-kimeeraa tutkittiin resistenssimallina. |
| [7541200](https://pubmed.ncbi.nlm.nih.gov/7541200/) | 1995 | In vitro / eläinmalli | Biochem Biophys Res Commun | SIV-virus, jossa HIV-1:n käänteiskopioijaentsyymi, oli herkkä NNRTI-lääkkeille, kun taas tavallinen SIV ei ollut. |
| [11375059](https://pubmed.ncbi.nlm.nih.gov/11375059/) | 2001 | Eläinmallitutkimus | AIDS Res Hum Retroviruses | RT-SHIV-malli HIV-resistenssin kehittymisen tutkimiseen makakeilla. |
| [16859727](https://pubmed.ncbi.nlm.nih.gov/16859727/) | 2006 | In vitro -tutkimus | Virology | Kädellisten lentivirusten endogeenisen käänteiskopioinnin esto. |
| [19195672](https://pubmed.ncbi.nlm.nih.gov/19195672/) | 2009 | Eläinmallitutkimus | Virology | RT-SHIV:n vaginaalinen tarttuminen reesusmakakeilla. |
| [11020686](https://pubmed.ncbi.nlm.nih.gov/11020686/) | 2000 | Katsaus | Annals of Emergency Medicine | HIV-altistuksen jälkeinen profylaksia päivystyksessä; epäsuoraa tukea eläinkokeista. |

Huomautus: osa haetuista julkaisuista liittyy nevirapiiniin vain sivuavasti.

---

## Markkinatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000183 | Viramune | nevirapine | HIV Infections | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-nevirapine-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Viramune-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000183), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Viramune on tarkoitettu yhdessä muiden antiretroviraalisten lääkevalmisteiden kanssa HIV-1 infektoituneiden aikuisten, nuorten ja minkä tahansa ikäisten lasten hoitoon (ks. kohta 4.2).
> Viramune-valmistetta on eniten tutkittu yhdessä nukleosidianalogikäänteiskopioijaentsyymin estäjien kanssa käytettynä. Viramune-hoidon jälkeisen lääkevalinnan tulisi perustua kliiniseen kokemukseen ja resistenssitesteihin (ks. kohta 5.1).

Lähde: [Viramune — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/viramune-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000183; valmistetiedot päivitetty 07/04/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-nevirapine-1 -->

## Turvallisuushuomiot

Aineistossa ei ole valmisteyhteenvedon varoituksia tai vasta-aiheita. Lääketietopohjaisen tietämysverkoston (PrimeKG) mukaan nevirapiiniin liittyy vasta-aihe- tai varoitussuhteita seuraaviin tiloihin:

- **Maksa**: maksan vajaatoiminta, maksasairaus, lääkkeen aiheuttama maksavaurio
- **Virushepatiitit**: krooninen hepatiitti B, hepatiitti C ja krooninen hepatiitti C
- **Iho**: ihottuma, Stevens-Johnsonin oireyhtymä, toksinen epidermaalinen nekrolyysi (Lyellin oireyhtymä)
- **Muut**: sappirakon sairaus, rabdomyolyysi, nodulaarinen faskiitti

**Lääkeyhteisvaikutukset**: Yhteensä 100 yhteisvaikutusta on tunnistettu. Esimerkkejä kohtalaisen tason yhteisvaikutuksista: omepratsolin kaltainen rabepratsoli, bupropioni, aprepitantti, klaritromysiini, deksametasoni, prednisolon, budesonidi, betametasoni, triamsinoloni, ondansetroni, granisetroni, sisapridi, naltreksoni, sakagliptiini ja linagliptiini.

Täydelliset turvallisuustiedot on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Näyttö rajoittuu yhteen prekliiniseen tutkimukseen (L4), eikä kliinisiä tutkimuksia ole. Ennustetut käyttöaiheet ovat eläinlääketieteellisiä tai eläinmalleihin liittyviä, eikä niillä ole suoraa ihmisen kliinistä merkitystä. NNRTI-lääkkeiden teho muihin kuin HIV-1-lentiviruksiin on tunnetusti rajallinen.
- Kolmannella ennusteella (neurokehityshäiriö) ei ole mitään tukevaa näyttöä (L5).

<!-- review:begin fi-lic-20261106-nevirapine-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Lisäksi valmiste on Suomessa peruutettu ja NNRTI-lääkkeiden teho muihin kuin HIV-1-lentiviruksiin on tunnetusti rajallinen.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-nevirapine-1 -->

**Jatkoa varten tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (Fimean sivustolta)
- Vaikutusmekanismin tiedot (DrugBank)
- FIV-spesifiset entsyymi- ja soluviljelykokeet nevirapiinille
- Päätös siitä, onko eläinlääketieteellinen käyttöaihe tavoiteltava vai tulisiko arviointi kohdistaa muihin ihmisen käyttöaiheisiin
- Maksa- ja ihotoksisuuden riskinhallintasuunnitelma, jos jatkotutkimuksiin edetään

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi valmiste on Suomessa peruutettu ja” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Viramune (EMEA/H/C/000183) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: nevirapine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f6c3eed-2a5d-46ed-9a7c-59715f338a15) |
| 2026-12-25 | Viramune-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Viramune — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/viramune-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

