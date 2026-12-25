---
layout: default
title: Darunavir
parent: Kohtalainen näyttö (L3-L4)
nav_order: 128
evidence_level: L4
indication_count: 4
last_modified_at: 2026-12-25
description: "Darunavir: ennustettu uusi käyttöaihe Apinoiden immuunikatovirusinfektio (SIV) (näytön taso L4). Alkuperäinen käyttöaihe: HIV-infektio"
monitor_inn: "DARUNAVIR"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
---

# Darunavir
{: .fs-9 }

Näytön taso: **L4** | Ennustetut käyttöaiheet: **4** kpl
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

## Darunaviiri: Apinoiden immuunikatovirusinfektio
{: .text-alpha }

## Yhden virkkeen yhteenveto

Darunaviiri on HIV-proteaasin estäjä, jota on alun perin käytetty HIV-infektion hoitoon.
TxGNN-malli ennustaa sen voivan tehota **apinoiden immuunikatovirusinfektioon (SIV)**.
Ennustetta tukee tällä hetkellä **0 kliinistä tutkimusta** ja **4 julkaisua**, jotka ovat kaikki ei-ihmisprimaattien prekliinisiä tutkimuksia.

---

## Pikakatsaus

| Kohde | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | HIV-infektio |
| Ennustettu uusi käyttöaihe | Apinoiden immuunikatovirusinfektio (SIV) |
| TxGNN-ennusteen pistemäärä | 0,9997 |
| Näytön taso | L4 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 5/5) |
| Myyntilupien määrä | 5 (voimassa: 5) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohtien ”Mechanism of Action” ja ”Microbiology” mukaan valmisteesta Darunavir (epävirallinen käännös): ”Darunaviiri on HIV-1:n viruslääke. […] Darunaviiri on HIV-1-proteaasin estäjä. Se estää selektiivisesti HIV-1:n koodaamien Gag-Pol-polyproteiinien pilkkoutumisen infektoituneissa soluissa ja estää siten kypsien viruspartikkelien muodostumisen.” Englanninkielinen alkuteksti: "Darunavir is an HIV-1 antiviral drug. […] Darunavir is an inhibitor of the HIV-1 protease. It selectively inhibits the cleavage of HIV-1 encoded Gag-Pol polyproteins in infected cells, thereby preventing the formation of mature virus particles." ([DailyMed: Prezista (darunavir) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814301f9-c990-46a5-b481-2879a521a16f), versio 2025-08-29; haettu 2026-11-19). Tunnetun tiedon mukaan darunaviiri on HIV-1-proteaasin estäjä, sen teho HIV-infektiossa on osoitettu, ja mekanistisesti se voi soveltua myös lähisukuisen SIV-viruksen aiheuttamaan infektioon.

SIV on HIV:n kanssa läheistä sukua oleva lentivirus. Proteaasin estäminen on todennäköisesti säilynyt toimintatapa eri lentivirusten välillä, joten mekanistinen perustelu on vahva. Korkea ennustepistemäärä tulee TxGNN-mallista (syväoppiminen) ja voi heijastaa mallin oppimia samankaltaisuuksia sukulaissairauksien välillä, ei biologista näyttöä.

Tämä ei kuitenkaan ole varsinaista lääkkeen uudelleenkäyttöä uuteen ihmisten sairauteen. Kyse on olennaisesti samasta lääkeryhmän vaikutuksesta kuin hyväksytyssä HIV-käyttöaiheessa, laajennettuna ei-ihmisprimaattimalliin. Löydetyt tutkimukset koskevat SIV-infektoituja makakeja, joita on hoidettu yhdistelmähoidoilla (cART) ja lisälääkkeillä. Otsikoiden perusteella darunaviirin oma osuus ei ole varmistettavissa, ja se voi olla vain yksi monilääkehoidon osa.

Muut ennustetut käyttöaiheet ovat heikommin perusteltuja:
- **Kissan immuunikatooireyhtymä (FIV):** eläinlääketieteellinen käyttöaihe, jolla ei ole merkitystä ihmisen hoidossa. FIV-proteaasi eroaa HIV-1-proteaasista, joten tehoa ei voi olettaa. Tutkimuksia ei löytynyt.
- **Harvinainen neurokehityshäiriö (ataksinen kävely, puheen puuttuminen):** uskottavaa mekanistista yhteyttä ei ole, ja pistemäärä tulee TxGNN-mallista (syväoppiminen) ja voi heijastaa mallin oppimia samankaltaisuuksia sukulaissairauksien välillä, ei biologista näyttöä.
- **Vanhentunut familiaalinen yhdistetty hyperlipidemia:** tauti on merkitty ontologiassa vanhentuneeksi. Proteaasin estäjät voivat pahentaa rasva-arvoja, joten vaikutussuunta voi olla hoidolle päinvastainen.

---

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [25033210](https://pubmed.ncbi.nlm.nih.gov/25033210/) | 2014 | Prekliininen (ei-ihmisprimaatti) | PloS one | Tehostettu yhdistelmähoito (cART) ja histonideasetylaasin estäjä SAHA SIV-infektoiduilla kiinalaisperäisillä reesusmakakeilla; virusvarastojen tutkiminen |
| [26150024](https://pubmed.ncbi.nlm.nih.gov/26150024/) | 2016 | Prekliininen (ei-ihmisprimaatti), hoito-ohjelmien vertailu | AIDS Res Hum Retroviruses | Kahden uuden yhdistelmähoito-ohjelman vertailu SIVmac239-infektoiduilla reesusmakakeilla |
| [21505294](https://pubmed.ncbi.nlm.nih.gov/21505294/) | 2011 | Prekliininen (ei-ihmisprimaatti) | AIDS | Kultayhdiste auranofiini rajoitti virusvarastoa apinoiden AIDS-mallissa ja auttoi hallitsemaan viruskuormaa hoidon keskeytyksen jälkeen |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | Prekliininen (ei-ihmisprimaatti), tehostettu ART | PLoS Pathog | Vahvasti tehostettu monilääkehoito johti pitkäaikaiseen viruksen vaimenemiseen ja virusvaraston rajoittumiseen SIV-mallissa |

---

## Tiedot Suomen markkinoista

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000707 | Prezista | darunavir | HIV Infections | Voimassa |
| EMEA/H/C/002819 | Rezolsta | darunavir; cobicistat | HIV Infections | Voimassa |
| EMEA/H/C/004068 | Darunavir Viatris (previously Darunavir Mylan) | darunavir | HIV Infections | Voimassa |
| EMEA/H/C/004273 | Darunavir Krka | darunavir | HIV Infections | Voimassa |
| EMEA/H/C/004391 | Symtuza | darunavir; cobicistat; emtricitabine; tenofovir alafenamide | HIV Infections | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-darunavir-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Darunavir Krka-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004273), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Darunavir Krka -valmisteen ja pieniannoksisen ritonaviirin yhdistelmä on tarkoitettu käytettäväksi yhdessä muiden antiretroviruslääkevalmisteiden kanssa ihmisen immuunikatovirusinfektiopotilaiden (HIV-1) hoitoon.
> Darunavir Krka 400 mg ja 800 mg -tabletteja voidaan käyttää sopivan annoksen muodostamiseen HIV-1-infektion hoitoon aikuisille ja vähintään 3-vuotiaille ja vähintään 40 kg:n painoisille pediatrisille potilaille:
> - jotka eivät ole aiemmin saaneet antiretroviruslääkitystä (ks. kohta 4.2)
> - jotka ovat saaneet aiemmin antiretroviruslääkitystä ja joilla ei ole darunaviiriresistenssiin liittyviä mutaatioita (DRV-RAMeja) ja plasman HIV-1 RNA -määrä on &lt; 100 000 kopiota/ml ja CD4+-solumäärä on ≥ 100 solua x 106/l. Kun tällaiselle antiretroviruslääkitystä saaneelle potilaalle harkitaan darunaviirihoidon aloittamista, genotyyppitestauksen on ohjattava darunaviirin käyttöä (ks. kohdat 4.2, 4.3, 4.4 ja 5.1).

Lähde: [Darunavir Krka — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/darunavir-krka-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004273; valmistetiedot päivitetty 28/01/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-darunavir-1 -->

## Turvallisuushuomiot

Tietograafissa (PrimeKG) darunaviiriin liittyy vasta-aiheita seuraavissa tiloissa (ei valmisteyhteenvedon tekstiä): maksan vajaatoiminta, maksasairaus, sappirakon sairaus, hyperglykemia, maksakirroosi, diabetes, diabeettinen ketoasidoosi, krooninen hepatiitti C- ja B-infektio, hypertriglyseridemia sekä hemofilia.

<!-- review:begin fi-lic-20261106-darunavir-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kaikki viisi myyntilupaa on merkitty peruutetuiksi.” Poistettu: ilmoitettu myyntilupien määrä tai tila ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-darunavir-1 -->

**Lääkeyhteisvaikutukset:** Yhteisvaikutuksia löytyi yhteensä 100. Merkittävin on **vakava (Major)** yhteisvaikutus sisapridin kanssa. Useita **kohtalaisia (Moderate)** yhteisvaikutuksia on mm. diabeteslääkkeiden (asarboosi, metformiini, pioglitatsoni, alogliptiini, kanagliflotsiini, dapagliflotsiini, saksagliptiini, klooripropamidi, asetoheksamidi, albiglutidi), kortikosteroidien (hydrokortisoni, deksametasoni, triamsinoloni, betametasoni, budesonidi), aprepitantin ja klaritromysiinin kanssa.

Muilta osin turvallisuustiedot on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste on mekanistisesti uskottava, mutta se koskee apinoiden SIV-infektiota eikä uutta ihmisen sairautta. Näyttö on vain prekliinistä, eikä darunaviirin omaa osuutta voi erottaa yhdistelmähoidoista.

<!-- review:begin fi-lic-20261106-darunavir-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Näyttö on vain prekliinistä, eikä darunaviirin omaa osuutta voi erottaa yhdistelmähoidoista. Lisäksi kaikki Suomen myyntiluvat on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-darunavir-2 -->

**Eteenpäin siirtyminen edellyttää:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkimista (Fimea) turvallisuusarviointia varten
- Vaikutusmekanismitietojen täydentämistä (esim. DrugBank)
- SIV-tutkimusten täystekstien tarkistamista sen selvittämiseksi, sisälsivätkö hoito-ohjelmat darunaviiria
- Arviota siitä, onko ennusteella tutkimuksellista arvoa (esim. tutkimuskysymyksenä), koska uutta ihmisen käyttöaihetta ei ole tunnistettu

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Kaikki viisi myyntilupaa on merkitty peruutetuiksi” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi kaikki Suomen myyntiluvat on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Prezista (darunavir) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814301f9-c990-46a5-b481-2879a521a16f) |
| 2026-12-25 | Darunavir Krka-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Darunavir Krka — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/darunavir-krka-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

