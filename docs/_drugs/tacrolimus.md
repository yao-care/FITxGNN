---
layout: default
title: Tacrolimus
parent: Vahva näyttö (L1-L2)
nav_order: 414
drugbank_id: DB00864
evidence_level: L1
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "TACROLIMUS"
predicted_indications: ["seborrheic dermatitis", "parapsoriasis"]
description: "Tacrolimus: ennustettu uusi käyttöaihe Seborrheic dermatitis (näytön taso L1). Alkuperäinen käyttöaihe: Liver Transplantation"
---

# Tacrolimus
{: .fs-9 }

Näytön taso: **L1** | Ennustetut käyttöaiheet: **2** kpl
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

## Tacrolimus: Seborrheic dermatitis
{: .text-alpha }

## Yhden lauseen yhteenveto

Takrolimuusi on kalsineuriinin estäjä, jota on alun perin käytetty maksan ja munuaisen elinsiirteiden hyljinnän estoon sekä atooppisen ihottuman hoitoon. TxGNN-malli ennustaa sen voivan tehota **seborrooiseen ihottumaan**. Aiheesta on koottu **2 suoraan kohdesairauteen liittyvää kliinistä tutkimusta** (yksi vaiheen 3 ja yksi vaiheen 4 tutkimus, molemmat valmistuneet) ja **20 julkaisua**, joihin kuuluu myös satunnaistettu, kaksoissokkoutettu tutkimus.

## Pikayhteenveto

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Liver Transplantation;Kidney Transplantation; Graft Rejection; Dermatitis, Atopic |
| Ennustettu uusi käyttöaihe | Seborrheic dermatitis |
| TxGNN-ennustepisteet | 0.9926 |
| Näytön taso | L1 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 5/5) |
| Myyntilupien määrä | 5 (voimassa: 5) |
| Suositeltu päätös | Etene suojatoimin (Proceed with Guardrails) |

## Miksi ennuste on perusteltu?

Takrolimuusi estää kalsineuriinia ja siten T-solujen aktivaatiota sekä tulehdusta ylläpitävien sytokiinien (IL-2, IL-4, IFN-gamma) vapautumista. Tämä mekanismi selittää sen tehon elinsiirteen hyljinnän estossa ja atooppisessa ihottumassa. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Tacrolimus (epävirallinen käännös): ”Takrolimuusi sitoutuu solunsisäiseen proteiiniin, FKBP-12:een. Tämän jälkeen muodostuu takrolimuusi-FKBP-12:n, kalsiumin, kalmoduliinin ja kalsineuriinin (kaikkialla esiintyvä nisäkkään solunsisäinen entsyymi) kompleksi, ja kalsineuriinin fosfataasiaktiivisuus estyy.” Englanninkielinen alkuteksti: "Tacrolimus binds to an intracellular protein, FKBP-12. A complex of tacrolimus-FKBP-12, calcium, calmodulin, and calcineurin (an ubiquitous mammalian intracellular enzyme) is then formed and the phosphatase activity of calcineurin inhibited." ([DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7), versio 2025-02-26; haettu 2026-11-19).

Seborrooisessa ihottumassa ihon Malassezia-hiivalle antama tulehdusvaste on keskeisessä roolissa, ja sillä on T-soluvälitteinen tulehdusreitti, joka on yhteinen atooppisen ihottuman kanssa. Koska paikallinen takrolimuusi on jo hyväksytty atooppiseen ihottumaan, mekanismi on uskottava myös seborrooisessa ihottumassa. Lisäksi takrolimuusilla voi olla suoraa sienilääkevaikutusta Malassezia-hiivaan, mutta tämä on vielä alustavaa.

Muut ennustetut käyttöaiheet ovat heikommin tuettuja. Parapsoriaasista on vain tapausselostuksia samankaltaisesta tilasta (pityriasis lichenoides), joten näyttö on L4 ja suositus "Hold". Yleinen "ihottuma"-ennuste (L1) on lähinnä vahvistava, koska näyttö koskee pääosin atooppista ihottumaa, joka on jo hyväksytty käyttöaihe.

<!-- review:begin fi-lic-20261106-tacrolimus-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kaikki viisi myyntilupaa on merkitty peruutetuiksi, joten voimassa olevia myyntilupia ei tähän raporttiin koottujen tietojen mukaan ole.” Poistettu: ilmoitettu myyntilupien määrä tai tila ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-tacrolimus-1 -->

## Kliininen tutkimusnäyttö

| Tutkimusnumero | Vaihe | Tila | Osallistujia | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT02004860](https://clinicaltrials.gov/study/NCT02004860) | Vaihe 3 | Valmistunut | 120 | Takrolimuusivoiteen (Protopic) ylläpitohoito aikuisten vaikean kasvojen seborrooisen ihottuman uusiutumisten vähentämiseksi |
| [NCT01591070](https://clinicaltrials.gov/study/NCT01591070) | Vaihe 4 | Valmistunut | 104 | 0,1 % takrolimuusivoiteen ennakoiva käyttö kerran tai kahdesti viikossa aikuisten kasvojen seborrooisen ihottuman remission ylläpitoon |

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Julkaisu | Keskeiset havainnot |
|------|-----|------|------|---------|
| [23388687](https://pubmed.ncbi.nlm.nih.gov/23388687/) | 2013 | RCT | Acta Derm Venereol | Satunnaistettu, kaksoissokkoutettu, vehikkelikontrolloitu monikeskustutkimus: 0,1 % takrolimuusivoiteen ennakoiva käyttö kasvojen seborrooisessa ihottumassa (75 potilasta) |
| [26512166](https://pubmed.ncbi.nlm.nih.gov/26512166/) | 2015 | Kliininen tutkimus | Ann Dermatol | Kasvojen seborrooisen ihottuman ylläpitohoito 0,1 % takrolimuusivoiteella |
| [19222250](https://pubmed.ncbi.nlm.nih.gov/19222250/) | 2009 | Katsaus | Am J Clin Dermatol | Paikallisten kalsineuriinin estäjien rooli seborrooisen ihottuman hoidossa: patofysiologia, turvallisuus ja teho |
| [27804089](https://pubmed.ncbi.nlm.nih.gov/27804089/) | 2017 | Systemaattinen katsaus | Am J Clin Dermatol | Kasvojen seborrooisen ihottuman paikallishoidot |
| [19213227](https://pubmed.ncbi.nlm.nih.gov/19213227/) | 2009 | Katsaus | J Drugs Dermatol | Kasvojen seborrooisen ihottuman nykytila ja hoidon näkymät |
| [24171300](https://pubmed.ncbi.nlm.nih.gov/24171300/) | 2013 | Kliininen tutkimus | Ann Parasitol | Sertakonatsolikreemi 2 % verrattuna takrolimuusikreemiin 0,03 % seborrooisessa ihottumassa (60 potilasta) |
| [31476936](https://pubmed.ncbi.nlm.nih.gov/31476936/) | 2019 | Katsaus | J Cutan Med Surg | Paikallisten kalsineuriinin estäjien off-label-käyttö ihosairauksissa |
| [39219446](https://pubmed.ncbi.nlm.nih.gov/39219446/) | 2024 | Systemaattinen katsaus / verkostometa-analyysi | Clin Exp Allergy | Ekseeman paikalliset tulehdusta estävät hoidot (epäsuora näyttö) |
| [15461548](https://pubmed.ncbi.nlm.nih.gov/15461548/) | 2004 | Katsaus | Expert Opin Pharmacother | Takrolimuusivoide atooppisen ja muiden tulehduksellisten ihosairauksien hoidossa |
| [17685874](https://pubmed.ncbi.nlm.nih.gov/17685874/) | 2007 | Katsaus | Expert Opin Investig Drugs | Paikallisen takrolimuusin uudet käyttöalueet |

## Markkinatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000374 | Protopic | tacrolimus | Dermatitis, Atopic | Voimassa |
| EMEA/H/C/000712 | Advagraf | tacrolimus | Graft Rejection | Voimassa |
| EMEA/H/C/000954 | Modigraf | tacrolimus | Graft Rejection | Voimassa |
| EMEA/H/C/002655 | Envarsus | tacrolimus | Graft Rejection | Voimassa |
| EMEA/H/C/004435 | Tacforius | tacrolimus monohydrate | Liver Transplantation; Kidney Transplantation | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-tacrolimus-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Advagraf-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000712), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Siirteen hyljinnän ehkäisy allogeenisen munuais- tai maksasiirteen saaneilla aikuisilla.
> Muille immunosuppressiivisille lääkevalmisteille vastustuskykyisen siirteen hyljinnän hoito aikuisilla.

Lähde: [Advagraf — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/advagraf-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000712; valmistetiedot päivitetty 10/11/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-tacrolimus-1 -->

## Turvallisuushuomiot

- **Tietokannan vasta-aiheet (tietämysgraafi, ei valmisteyhteenvedon teksti):** Tietämysgraafi liittää takrolimuusiin mm. seuraavia sairauksia: kohonnut verenpaine, pitkä QT-oireyhtymä ja kääntyvien kärkien takykardia, maksan vajaatoiminta, munuaissairaus, epilepsia, hyperglykemia ja diabetes (mukaan lukien ketoasidoosi), infektiot (mm. herpes simplex, vyöruusu, Epstein–Barr-virusinfektiot), syöpä ja lymfooma (mm. primaarinen keskushermoston lymfooma), progressiivinen multifokaalinen leukoenkefalopatia, posteriorinen leukoenkefalopatiaoireyhtymä sekä aplastiset anemiat. Nämä ovat pääosin systeemiseen käyttöön liittyviä huomioita, eikä niitä ole vahvistettu valmisteyhteenvedosta.
- **Lääkeyhteisvaikutukset:** Yhteisvaikutuksia on kirjattu yhteensä 100. Vakavia (Major) ovat mm. amfoterisiini B (myös lipidikompleksi), loperamidi, mesalatsiini, balsalatsidi ja omepratsoli. Keskivaikeita (Moderate) ovat mm. famotidiini, rabepratsoli, hydrokortisoni, deksametasoni, betametasoni, triamsinoloni, budesonidi, metformiini, pioglitatsoni, akarboosi, alogliptiini, albiglutidi, metronidatsoli ja aprepitantti.
- **Syöpäriski:** Paikallisiin kalsineuriinin estäjiin liittyy varoitus pahanlaatuisten kasvainten riskistä. Vuoden 2023 systemaattinen katsaus ja meta-analyysi (Lancet Child & Adolescent Health) tarkasteli tätä huolta atooppisessa ihottumassa.

Valmisteyhteenvedon varoitus- ja vasta-aihetietoja ei ollut saatavilla, joten niiden osalta on tutustuttava valmisteyhteenvetoon.

## Johtopäätös ja seuraavat vaiheet

**Päätös: Etene suojatoimin (Proceed with Guardrails)**

**Perustelu:**
- Seborrooisesta ihottumasta on valmistunut vaiheen 3 tutkimus (n=120), vaiheen 4 tutkimus (n=104) ja satunnaistettu, kaksoissokkoutettu, vehikkelikontrolloitu tutkimus (n=75). Mekanismi on uskottava ja TxGNN-pistemäärä korkea. Näyttö on kuitenkin pääosin ylläpitohoidosta kasvoilla.

<!-- review:begin fi-lic-20261106-tacrolimus-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Näyttö on kuitenkin pääosin ylläpitohoidosta kasvoilla, ja Suomessa ei ole voimassa olevaa myyntilupaa.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-tacrolimus-2 -->

**Eteneminen edellyttää:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden selvittämistä (tämä on estävä tietoaukko).
- Yksityiskohtaisten vaikutusmekanismitietojen täydentämistä.
- Pitkäaikaisen turvallisuuden seurantasuunnitelmaa (mm. pahanlaatuisten kasvainten riski) ja käytön rajaamista paikalliseen antoon.
- Vaiheen 3 tulosten ja satunnaistettujen tutkimusten tarkempaa arviointia sekä ihottuman alatyyppikohtaista validointia.

<!-- review:begin fi-lic-20261106-tacrolimus-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Yksityiskohtaisten vaikutusmekanismitietojen täydentämistä. / Suomen myyntilupatilanteen selvittämistä, koska kaikki lupatiedot ovat peruutettuja, sekä paikallisen lääkemuodon saatavuuden varmistamista.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-tacrolimus-3 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Kaikki viisi myyntilupaa on merkitty peruutetuiksi, joten voimassa olevia myyntilupia ei tähän raporttiin koottujen tietojen mukaan ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”ja Suomessa ei ole voimassa olevaa myyntilupaa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Suomen myyntilupatilanteen selvittämistä, koska kaikki lupatiedot ovat peruutettuja, sekä paikallisen lääkemuodon saatavuuden varmistamista” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7) |
| 2026-12-25 | Advagraf-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Advagraf — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/advagraf-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

