---
layout: default
title: Ruxolitinib
parent: Pelkkä mallin ennuste (L5)
nav_order: 391
drugbank_id: DB08877
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "Ruxolitinib"
predicted_indications: ["uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lymphangiomyoma", "lymphangioleiomyomatosis", "liposarcoma", "familial rhabdoid tumor", "lung PEComa", "ovarian myxoid liposarcoma", "hemophagocytic syndrome associated with an infection", "acquired hemophagocytic lymphohistiocytosis associated with malignant disease"]
description: "Ruxolitinib: ennustettu uusi käyttöaihe Uterine corpus perivascular epithelioid cell tumor (näytön taso L5). Alkuperäinen käyttöaihe: Vitiligo"
---

# Ruxolitinib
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

## Ruxolitinib: Uterine corpus perivascular epithelioid cell tumor
{: .text-alpha }

## Yhteenveto

Ruksolitinibi on JAK1/JAK2-estäjä, jolla on Suomessa ollut myyntilupa vitiligon (Opzelura) sekä myeloproliferatiivisten sairauksien, polycythemia veran ja graft-versus-host-taudin (Jakavi) hoitoon.
TxGNN-malli ennustaa sen voivan tehota ensisijaisesti sairauteen **kohdunrungon perivaskulaarinen epiteloidisolukasvain (PEComa)**, mutta tälle ennusteelle ei ole kliinistä tai kirjallista tukea. Parhaiten tuettu ehdokas on **infektioon liittyvä hemofagosyyttinen oireyhtymä (HLH)**, jonka tueksi on koottu **21 julkaisua** (pääosin tapaussarjoja ja retrospektiivisiä tutkimuksia) mutta ei yhtään rekisteröityä kliinistä tutkimusta.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Vitiligo; Myeloproliferative Disorders;Polycythemia Vera;Graft vs Host Disease |
| Ennustettu uusi käyttöaihe (ensimmäinen ennuste) | Uterine corpus perivascular epithelioid cell tumor |
| TxGNN-ennustepistemäärä | 0.9973 |
| Näytön taso | L5 (ensimmäinen ennuste); parhaiten tuettu ehdokas: infektioon liittyvä HLH, L3 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 2/2) |
| Myyntilupien määrä | 2 (voimassa: 2) |
| Suositeltu päätös | Hold (ensimmäinen ennuste); Proceed with Guardrails (infektioon liittyvä HLH) |

Huomio: ennusteet on listattu TxGNN-pisteiden mukaan. Kymmenestä ennustetusta käyttöaiheesta vain kahdella (liposarkooma ja HLH-ryhmä) on mitään näyttöä. Raportin loppuosa keskittyy ensimmäiseen ennusteeseen ja nostaa esiin HLH:n, koska se on näytön perusteella lupaavin.

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Ruxolitinib (epävirallinen käännös): ”Ruksolitinibi, kinaasin estäjä, estää Janus-kinaaseja (JAK), JAK1:tä ja JAK2:ta, jotka välittävät useiden hematopoieesin ja immuunitoiminnan kannalta tärkeiden sytokiinien ja kasvutekijöiden signalointia. JAK-signalointiin kuuluu STAT-proteiinien (signal transducers and activators of transcription, signaalinvälittäjät ja transkription aktivaattorit) rekrytoituminen sytokiinireseptoreihin, aktivaatio ja STAT-proteiinien myöhempi siirtyminen tumaan, mikä johtaa geenien ilmentymisen muuntumiseen.” Englanninkielinen alkuteksti: "Ruxolitinib, a kinase inhibitor, inhibits Janus Associated Kinases (JAKs), JAK1 and JAK2, which mediate the signaling of a number of cytokines and growth factors that are important for hematopoiesis and immune function. JAK signaling involves recruitment of STATs (signal transducers and activators of transcription) to cytokine receptors, activation, and subsequent localization of STATs to the nucleus leading to modulation of gene expression." ([DailyMed: Jakafi (ruxolitinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1c82580-87ae-11e0-bc84-0002a5d5c51b), versio 2026-07-20; haettu 2026-11-19). Tunnetusti ruksolitinibi estää Janus-kinaaseja JAK1, JAK2, JAK3 ja TYK2, ja sen kliininen käyttö kohdistuu myelofibroosiin, polycythemia veraan ja steroidiresistenttiin akuuttiin GvHD:hen.

**Ensimmäinen ennuste (kohdunrungon PEComa):** PEComat johtuvat tyypillisesti mTOR-reitin säätelyhäiriöstä (TSC1/TSC2), eikä JAK/STAT-reitin osuudesta ole näyttöä. Korkea pistemäärä on ennuste, ei validoitu mekanismi. Sama koskee muita PEComa-perheen ennusteita (hyvänlaatuinen PEComa, keuhkojen PEComa, lymfangiomyooma, lymfangioleiomyomatoosi), joissa vakiintunut hoito on mTOR-estäjä sirolimuusi.

**Infektioon liittyvä HLH:** Sairaus on IFN-γ-välitteinen hypertulehdustila, jossa sytokiinisignalointi kulkee JAK/STAT-reitin kautta. Hiirimalleissa ruksolitinibin on osoitettu vaimentavan T-solujen aktivaatiota ja tulehdusta (PMID 31015190) ja herkistävän CD8-T-soluja deksametasonin aiheuttamalle apoptoosille (PMID 32530039). Mekanistinen peruste on siis uskottava, vaikka kliininen näyttö on vielä rajallista.

**Liposarkooma:** Kaksi prekliinistä tutkimusta osoittaa JAK-STAT-signaloinnin liittyvän myksoidin liposarkooman kantasolu- ja kemoresistenssiominaisuuksiin. Perustelu on rajattu tähän alatyyppiin eikä kliinistä näyttöä ole.

## Kliininen tutkimusnäyttö

Rekisteröityjä kliinisiä tutkimuksia ei tällä hetkellä ole kaikille ennustetuille käyttöaiheille.

## Kirjallisuusnäyttö

Ensimmäisen ennusteen (kohdunrungon PEComa) osalta kirjallisuutta ei ole. Alla on infektioon liittyvän HLH:n keskeisin kirjallisuus (enintään 10, tutkimustyypin mukaan priorisoituna).

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset löydökset |
|------|-----|------|------|---------|
| [35344583](https://pubmed.ncbi.nlm.nih.gov/35344583/) | 2022 | Kohorttitutkimus | Blood | Ruksolitinibi ensilinjan lääkkeenä lasten HLH:ssa, hoito porrastettu varhaisen vasteen mukaan |
| [31879790](https://pubmed.ncbi.nlm.nih.gov/31879790/) | 2020 | Tapaussarja | Ann Hematol | Ruksolitinibi steroidiresistentissä akuutissa GvHD:ssa EBV-HLH-potilailla allo-HSCT:n jälkeen (12 potilasta) |
| [40665481](https://pubmed.ncbi.nlm.nih.gov/40665481/) | 2025 | Retrospektiivinen | Br J Haematol | Ruksolitinibipohjainen hoito (n = 53) verrattuna muokattuun HLH-94-kemoterapiaan (n = 42) lasten EBV-HLH:ssa |
| [33523540](https://pubmed.ncbi.nlm.nih.gov/33523540/) | 2021 | Tapaussarja | Eur J Haematol | Ruksolitinibi lisähoitona sekundaarisessa HLH:ssa |
| [37787838](https://pubmed.ncbi.nlm.nih.gov/37787838/) | 2023 | Tapaussarja | Ann Hematol | Sintilimabi yhdistettynä ruksolitinibiin 12 aikuisella EBV-HLH-potilaalla |
| [41934358](https://pubmed.ncbi.nlm.nih.gov/41934358/) | 2026 | Retrospektiivinen kysely | Pediatr Hematol Oncol | Ruksolitinibin käyttö japanilaislapsilla (17 potilasta) |
| [31015190](https://pubmed.ncbi.nlm.nih.gov/31015190/) | 2019 | Prekliininen | Blood | Ruksolitinibin vaikutusmekanismit HLH:n hiirimalleissa |
| [32530039](https://pubmed.ncbi.nlm.nih.gov/32530039/) | 2020 | Prekliininen | Blood | JAK/STAT-esto herkistää CD8-T-solut deksametasonin aiheuttamalle apoptoosille |
| [37702780](https://pubmed.ncbi.nlm.nih.gov/37702780/) | 2023 | Katsaus | Innere Medizin | HLH:n hoito tehohoidossa |
| [38691058](https://pubmed.ncbi.nlm.nih.gov/38691058/) | 2024 | Tapausselostus | J Pediatr Hematol Oncol | Emapalumabi, ruksolitinibi ja deksametasoni vaikeassa EBV-HLH:ssa |

Liposarkoomaan liittyvät prekliiniset tutkimukset: [35186752](https://pubmed.ncbi.nlm.nih.gov/35186752/) (2022, Front Oncol) ja [30650179](https://pubmed.ncbi.nlm.nih.gov/30650179/) (2019, Int J Cancer).

## Markkinatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/002464 | Jakavi | ruxolitinib phosphate | Myeloproliferative Disorders; Polycythemia Vera; Graft vs Host Disease | Voimassa |
| EMEA/H/C/005843 | Opzelura | ruxolitinib phosphate | Vitiligo | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lic-20261201s-ruxolitinib-1 -->

> **Tarkistuskorjaus (2026-12-01)**: Alun perin tässä luki: ”Lupien määrä / 2 (molemmat peruutettu)” Kiinteät myyntilupien määrät ja tilat poistettiin (tarkistus 2026-12-01), koska ne muuttuvat EMA:n viikoittain päivittyvien tietojen mukana; ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Kansallisia myyntilupia (Fimea) ei ole näissä tiedoissa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261201s-ruxolitinib-1 -->

<!-- review:begin fi-lsmpc-20261225-ruxolitinib-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Jakavi-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/002464), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Myelofibroosi (MF)
> Jakavi on tarkoitettu primaarista myelofibroosia (krooninen idiopaattinen myelofibroosi), polysytemia veran jälkeistä myelofibroosia tai essentiellin trombosytoosin jälkeistä myelofibroosia sairastavien aikuispotilaiden oireiden tai sairauteen liittyvän splenomegalian hoitoon.

Lähde: [Jakavi — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/jakavi-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/002464; valmistetiedot päivitetty 10/11/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-ruxolitinib-1 -->

## Sytotoksisuus

Ruksolitinibi on kohdennettu hoito (JAK-estäjä), ei perinteinen sytotoksinen solunsalpaaja. Sytotoksisuuteen liittyvää tietoa ei ole koottu; katso valmisteyhteenvedon varoitukset ja varotoimet. Hematologinen seuranta (verenkuva) on kuitenkin perusteltua, sillä HLH-aineistossa korostetaan sytopenioiden ja infektioriskin seurantaa.

## Turvallisuushuomioita

Lääkkeiden yhteisvaikutuksia koskevaa tietoa ei ole saatavilla; koottu tieto kuvaa vain lääkkeen kohdeproteiineja (JAK1, JAK2, JAK3, TYK2). Muuta turvallisuustietoa ei ole saatavilla. Katso turvallisuustiedot valmisteyhteenvedosta.

HLH-ehdokkaan suojatoimet: käyttö erikoissairaanhoidon keskuksissa, sytopenioiden ja infektioriskin seuranta sekä löydösten vahvistaminen prospektiivisissa tutkimuksissa.

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold** (ensimmäinen ennuste, kohdunrungon PEComa)

**Perustelut:**
- Ennuste perustuu pelkästään mallin pisteytykseen (L5), eikä kliinisiä tutkimuksia tai kirjallisuutta ole. PEComan mTOR-painotteinen biologia ei tue JAK-eston käyttöä.

**Muut ehdokkaat:**
- **Infektioon liittyvä HLH: Proceed with Guardrails (L3).** Tuki koostuu tapaussarjoista, retrospektiivisistä tutkimuksista ja prekliinisestä mekanismityöstä.
- **Liposarkooma ja HLH, johon liittyy pahanlaatuinen sairaus: Research Question (L4).** Näyttö on prekliinistä tai epäsuoraa.

**Jatkotoimet:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden kokoaminen Fimean sivustolta (nykyinen tietoaukko estää turvallisuusseulonnan).
- Vaikutusmekanismin tarkka kuvaus DrugBankista.
- Prospektiiviset kliiniset tutkimukset HLH:ssa ja rekisteröityjen tutkimusten haku.
- Suomen myyntilupatilanteen selvittäminen.
- HLH:n osalta aikuisten ja lasten erillisarviointi sekä malignitologiaan liittyvän HLH:n omat tutkimukset.

<!-- review:begin fi-lic-20261106-ruxolitinib-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Suomen myyntilupatilanteen selvittäminen, koska kaikki luvat on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-ruxolitinib-1 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”koska kaikki luvat on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 2 myyntilupaa (Opzelura (EMEA/H/C/005843), Jakavi (EMEA/H/C/002464)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Jakafi (ruxolitinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1c82580-87ae-11e0-bc84-0002a5d5c51b) |
| 2026-12-01 | „&#124; Lupien määrä &#124; 2 (molemmat peruutettu) &#124;“ → „(poistettu)“ | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Jakavi-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Jakavi — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/jakavi-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

