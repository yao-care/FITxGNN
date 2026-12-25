---
layout: default
title: Selpercatinib
parent: Pelkkä mallin ennuste (L5)
nav_order: 398
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "SELPERCATINIB"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura"]
description: "Selpercatinib: ennustettu uusi käyttöaihe Keuhkoverenpainetauti (pulmonary hypertension) (näytön taso L5). Alkuperäinen käyttöaihe: Carcinoma, Non-Small-Cell Lung"
---

# Selpercatinib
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

## Selpercatinib: Keuhkoverenpainetauti (pulmonary hypertension)
{: .text-alpha }

## Yhden lauseen yhteenveto

Selpercatinibi on kohdennettu lääke, jota on alun perin käytetty ei-pienisoluisen keuhkosyövän ja kilpirauhasen kasvainten hoitoon. TxGNN-malli ennustaa sen voivan tehota **keuhkoverenpainetautiin**, mutta ennuste perustuu pelkästään mallin laskentaan: tälle käyttöaiheelle ei ole **yhtään kliinistä tutkimusta** eikä sitä suoraan käsitteleviä julkaisuja.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Carcinoma, Non-Small-Cell Lung;Thyroid Neoplasms |
| Ennustettu uusi käyttöaihe | Keuhkoverenpainetauti (pulmonary hypertension) |
| TxGNN-ennustepistemäärä | 0.9918 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Selpercatinib (epävirallinen käännös): ”Selperkatinibi on kinaasin estäjä. Selperkatinibi esti villityypin RET:iä ja useita mutatoituneita RET-isoformeja sekä VEGFR1:tä ja VEGFR3:a IC 50 -arvojen ollessa 0,92 nM – 67,8 nM. Muissa entsyymimäärityksissä selperkatinibi esti myös FGFR 1:tä, 2:ta ja 3:a suuremmilla pitoisuuksilla, jotka olivat kuitenkin kliinisesti saavutettavissa.” Englanninkielinen alkuteksti: "Selpercatinib is a kinase inhibitor. Selpercatinib inhibited wild-type RET and multiple mutated RET isoforms as well as VEGFR1 and VEGFR3 with IC 50 values ranging from 0.92 nM to 67.8 nM. In other enzyme assays, selpercatinib also inhibited FGFR 1, 2, and 3 at higher concentrations that were still clinically achievable." ([DailyMed: Retevmo (selpercatinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7fa848ba-a59c-4144-9f52-64d090f4d828), versio 2026-09-11; haettu 2026-11-19). Tiedetään, että selpercatinibi on RET-kinaasia estävä syöpälääke ja sen teho RET-muutoksia sisältävissä syövissä on osoitettu. Tämä ei kuitenkaan yksinään selitä, miksi sen pitäisi toimia keuhkoverenpainetaudissa.

Kerätyn aineiston perusteella ei voida osoittaa mekanistista yhteyttä selektiivisen RET-estämisen ja keuhkoverisuonten uudelleenmuovautumisen välillä. Alkuperäisen käyttöaiheen (syöpä) ja ennustetun käyttöaiheen (verisuonisairaus) välinen samankaltaisuus on arvioimatta. TxGNN-pistemäärä on erittäin korkea, mutta se on graafipohjainen ennuste, ei kliininen todiste.

Muita mallin ennustamia käyttöaiheita ovat migreeni (0.9917) ja aivorunkoauraan liittyvä migreeni (0.9905). Kummallekaan ei ole kliinisiä tutkimuksia tai kirjallisuutta. Jälkimmäinen on migreenin alatyyppi, joten se todennäköisesti jakaa saman mallipohjaisen signaalin eikä tuo itsenäistä näyttöä.

## Kliininen tutkimusnäyttö

Tällä hetkellä aiheeseen liittyviä kliinisiä tutkimuksia ei ole rekisteröity.

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [39372206](https://pubmed.ncbi.nlm.nih.gov/39372206/) | 2024 | Kohorttitutkimus (todellisen maailman lääketurvatutkimus) | Frontiers in Pharmacology | Pralsetinibin ja selpercatinibin haittatapahtumaprofiilien vertailu FDA:n haittatapahtumarekisterin pohjalta |
| [34178121](https://pubmed.ncbi.nlm.nih.gov/34178121/) | 2021 | Kohorttitutkimus (retrospektiivinen) | Therapeutic Advances in Medical Oncology | Selpercatinibi RET-fuusiopositiivisessa ei-pienisoluisessa keuhkosyövässä (SIREN), hoito käyttöönotto-ohjelman kautta |
| [41918669](https://pubmed.ncbi.nlm.nih.gov/41918669/) | 2026 | Tapausraportti | Cureus | Metastasoitunut medullaarinen kilpirauhassyöpä MEN 2B -oireyhtymässä (RET M918T), pitkäaikaishoidon haasteet ja kohdennettu hoito |

Mikään julkaisuista ei tutki selpercatinibia keuhkoverenpainetaudissa. Ne koskevat RET-muutoksellisia syöpiä, joten ne eivät ole näyttöä ennustetusta käyttöaiheesta.

## Myyntiluvat Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/005375 | Retsevmo | selpercatinib | Carcinoma, Non-Small-Cell Lung; Thyroid Neoplasms | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

## Solunsalpaajaominaisuudet

| Kohta | Sisältö |
|------|------|
| Luokitus | Kohdennettu hoito (RET-kinaasin estäjä) |
| Luuydinsuppressio | Katso valmisteyhteenvedon varoitukset ja huomautukset |
| Oksettavuusluokka | Katso valmisteyhteenvedon varoitukset ja huomautukset |
| Seurantaparametrit | Katso valmisteyhteenvedon varoitukset ja huomautukset |
| Käsittelysuojaus | Katso valmisteyhteenvedon varoitukset ja huomautukset |

<!-- review:begin fi-lsmpc-20261225-selpercatinib-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Retsevmo-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/005375), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Retsevmo on tarkoitettu monoterapiaksi aikuispotilaille, joilla on
> – pitkälle edennyt RET-fuusiopositiivinen ei-pienisoluinen keuhkosyöpä, jota ei ole hoidettu aikaisemmin RET-estäjällä. Biomarkkereihin perustuva potilasvalinta, katso kohta 4.2.

Lähde: [Retsevmo — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/retsevmo-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/005375; valmistetiedot päivitetty 14/12/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-selpercatinib-1 -->

## Turvallisuusnäkökohdat

**Lääkeaineyhteisvaikutukset:** Yhteisvaikutustietoja löytyi yhteensä 100 kappaletta. Keskeisiä esimerkkejä:

- **Merkittävät (Major):** famotidiini, ranitidiini, rabepratsoli, omepratsoli, deksalansopratsoli, simetidiini (happoa vähentävät lääkkeet), aprepitantti, deksametasoni, klaritromysiini, magnesiumoksidi
- **Kohtalaiset (Moderate):** hydrokortisoni, pioglitatsoni, loperamidi, triamsinoloni, betametasoni, bisakodyyli, budesonidi, polyetyleeniglykoli, saksagliptiini

Muita turvallisuustietoja, kuten varoituksia ja vasta-aiheita, on tarkasteltava valmisteyhteenvedosta.

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu vain TxGNN-malliin (L5). Kliinisiä tutkimuksia ei ole, kirjallisuus ei käsittele keuhkoverenpainetautia, eikä mekanistista yhteyttä voida arvioida.

<!-- review:begin fi-lic-20261106-selpercatinib-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kliinisiä tutkimuksia ei ole, kirjallisuus ei käsittele keuhkoverenpainetautia, eikä mekanistista yhteyttä voida arvioida. Lisäksi Suomessa on vain peruutettu myyntilupa.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-selpercatinib-1 -->

**Jatkaminen edellyttää seuraavaa:**
- Vaikutusmekanismin (MOA) tiedot, jotta RET-estämisen ja keuhkoverisuonten uudelleenmuovautumisen välinen yhteys voidaan arvioida
- Prekliininen tai mekanistinen näyttö selpercatinibin vaikutuksesta keuhkoverenpainetaudissa
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (turvallisuusarvioinnin estävä tietopuute)
- Suomen markkinatilanteen ja saatavuuden selvittäminen
- Haittatapahtumien, erityisesti verenpaineeseen liittyvien, arviointi osana turvallisuutta

<!-- review:begin fi-lic-20261106-selpercatinib-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Suomen markkinatilanteen ja saatavuuden selvittäminen, koska myyntilupa on peruutettu” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-selpercatinib-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi Suomessa on vain peruutettu myyntilupa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”koska myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Retsevmo (EMEA/H/C/005375) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Retevmo (selpercatinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7fa848ba-a59c-4144-9f52-64d090f4d828) |
| 2026-12-25 | Retsevmo-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Retsevmo — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/retsevmo-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

