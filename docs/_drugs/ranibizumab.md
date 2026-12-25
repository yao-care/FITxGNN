---
layout: default
title: Ranibizumab
parent: Pelkkä mallin ennuste (L5)
nav_order: 365
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "RANIBIZUMAB"
predicted_indications: ["immature cataract", "mature cataract", "diabetes mellitus type 2 associated cataract", "tetanic cataract", "craniostenosis cataract", "nuclear senile cataract", "cortical cataract", "senile cataract", "hemorrhagic disease of newborn"]
description: "Ranibizumab: ennustettu uusi käyttöaihe Immature cataract (näytön taso L5). Alkuperäinen käyttöaihe: Wet Macular Degeneration"
---

# Ranibizumab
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

## Ranibizumab: Immature cataract
{: .text-alpha }

## Yhden lauseen yhteenveto

Ranibitsumabi on silmän sisään pistettävä VEGF-estäjä, jota on käytetty kosteaan silmänpohjan ikärappeumaan, makulaturvotukseen ja diabeettisiin silmäsairauksiin.
TxGNN-malli ennustaa sen voivan tehota **vaikeaan ei-proliferatiiviseen diabeettiseen retinopatiaan**.
Tätä suuntaa tukee **18 julkaisua**, mutta tähän käyttöaiheeseen ei ole annettu yhtään rekisteröityä kliinistä tutkimusta.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Wet Macular Degeneration;Macular Edema;Diabetic Retinopathy;Diabetes Complications; Wet Macular Degeneration;Macular Edema;Diabetes Complications;Myopia, Degenerative;Choroidal Neovascularization; Wet Macular Degeneration;Macular Edema;Choroidal Neovascularization;Diabetes Complications; Wet Macular |
| Ennustettu uusi käyttöaihe | Immature cataract |
| TxGNN-ennustepistemäärä | 0.9999 |
| Näytön taso | L5 (perustuu kirjallisuuteen, ei annettuihin tutkimusrekistereihin; ks. alla) |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 11/11) |
| Myyntilupien määrä | 11 (voimassa: 11) |
| Suositeltu päätös | Etene suojatoimin (Proceed with Guardrails) |

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Ranibizumab (epävirallinen käännös): ”Ranibitsumabivalmisteet sitoutuvat VEGF-A:n aktiivisten muotojen reseptoria sitovaan kohtaan, mukaan lukien tämän molekyylin biologisesti aktiivinen, pilkottu muoto VEGF110. VEGF-A:n on osoitettu aiheuttavan uudissuonittumista ja vuotoa silmän angiogeneesin ja verisuonitukoksen malleissa, ja sen arvellaan osaltaan vaikuttavan neovaskulaarisen AMD:n, mCNV:n, DR:n, DME:n ja RVO:n jälkeisen makulaturvotuksen patofysiologiaan.” Englanninkielinen alkuteksti: "Ranibizumab products bind to the receptor binding site of active forms of VEGF-A, including the biologically active, cleaved form of this molecule, VEGF110. VEGF-A has been shown to cause neovascularization and leakage in models of ocular angiogenesis and vascular occlusion and is thought to contribute to pathophysiology of neovascular AMD, mCNV, DR, DME and macular edema following RVO." ([DailyMed: Nufymco (ranibizumab-leyk) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05ed75bc-ae21-480b-9be4-cbc51689dd8a), versio 2026-11-05; haettu 2026-11-19). Lääkeluokan perusteella ranibitsumabi on VEGF:ää estävä vasta-ainefragmentti. Päätelmä perustuu lääkeluokkaan, ei toimitettuun lääketietueeseen.

Diabeettisessa retinopatiassa VEGF lisää verkkokalvon verisuonten läpäisevyyttä ja uudissuonten muodostusta. VEGF:n esto voi siksi lieventää taudin vaikeusastetta. Sama mekanismi on taustalla lääkkeen alkuperäisissä käyttöaiheissa (kostea ikärappeuma, diabeettinen makulaturvotus ja diabeettinen retinopatia), joten uusi käyttöaihe on mekanistisesti lähellä vanhoja.

Kirjallisuudessa on RIDE/RISE-tutkimusten analyysejä, joissa diabeettinen retinopatia lievittyi ranibitsumabihoidolla, sekä vuoden 2025 Pavilion-satunnaistettu tutkimus ranibitsumabin depotjärjestelmästä ei-proliferatiivisessa diabeettisessa retinopatiassa. Näytön taso L1 perustuu julkaisujen otsikoihin eikä rekisteröityihin tutkimuksiin.

---

## Kliininen tutkimusnäyttö

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [40048178](https://pubmed.ncbi.nlm.nih.gov/40048178/) | 2025 | RCT | JAMA Ophthalmology | Pavilion: ranibitsumabin depotjärjestelmä vs. seuranta ei-proliferatiivisessa diabeettisessa retinopatiassa ilman makulaturvotusta |
| [36774994](https://pubmed.ncbi.nlm.nih.gov/36774994/) | 2023 | RCT:n jälkianalyysi | Ophthalmology Retina | Retinopatian vaikeusasteen yhteys makulaturvotuksen väistymisaikaan ranibitsumabihoidossa (meta-analyysi vaiheen 3 tutkimuksista) |
| [32606578](https://pubmed.ncbi.nlm.nih.gov/32606578/) | 2020 | RCT:n jälkianalyysi | Clinical Ophthalmology | Diabeettisen retinopatian varhaisen regression ennustetekijät RIDE/RISE-tutkimuksissa |
| [36161830](https://pubmed.ncbi.nlm.nih.gov/36161830/) | 2022 | Jatkoanalyysi | BMJ Open Ophthalmology | Vähemmän tiheän ranibitsumabihoidon vaikutus retinopatian vaikeusasteeseen RIDE/RISE-jatkovaiheessa |
| [30234859](https://pubmed.ncbi.nlm.nih.gov/30234859/) | 2018 | RCT:n jälkianalyysi | Retina | Retinopatian vaikeusasteen muutokset 5 vuoden aikana DRCR.net Protocol I -tutkimuksessa |
| [28448655](https://pubmed.ncbi.nlm.nih.gov/28448655/) | 2017 | RCT:n jälkianalyysi | JAMA Ophthalmology | Retinopatian muutos kahden vuoden aikana: aflibertsepti, bevasitsumabi ja ranibitsumabi |
| [33966556](https://pubmed.ncbi.nlm.nih.gov/33966556/) | 2021 | Katsaus | Expert Opin Biol Ther | Ranibitsumabi diabeettisen retinopatian hoidossa |
| [42219053](https://pubmed.ncbi.nlm.nih.gov/42219053/) | 2026 | Systemaattinen katsaus ja meta-analyysi | European Journal of Pharmacology | Ranibitsumabin depotjärjestelmä diabeettisessa retinopatiassa ja makulaturvotuksessa |
| [39673354](https://pubmed.ncbi.nlm.nih.gov/39673354/) | 2025 | Systemaattinen katsaus ja meta-analyysi | Health Technology Assessment | Anti-VEGF-lääkkeet vs. laserhoito diabeettisessa retinopatiassa |
| [40969370](https://pubmed.ncbi.nlm.nih.gov/40969370/) | 2025 | Kohorttitutkimus | Frontiers in Endocrinology | Anti-VEGF- ja laserhoidon vasteen ennustetekijät vaikeassa ei-proliferatiivisessa retinopatiassa |

---

## Myyntiluvat Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000715 | Lucentis | ranibizumab | Wet Macular Degeneration; Macular Edema; Diabetes Complications; Myopia, Degenerative; Choroidal Neovasculari… | Voimassa |
| EMEA/H/C/005019 | Ranivisio | ranibizumab | Wet Macular Degeneration; Macular Edema; Diabetic Retinopathy; Diabetes Complications | Voimassa |
| EMEA/H/C/005545 | Byooviz | ranibizumab | Wet Macular Degeneration; Macular Edema; Diabetic Retinopathy; Myopia, Degenerative | Voimassa |
| EMEA/H/C/005617 | Ximluci | ranibizumab | Wet Macular Degeneration; Macular Edema; Diabetic Retinopathy; Diabetes Complications | Voimassa |
| EMEA/H/C/006055 | Rimmyrah | ranibizumab | Wet Macular Degeneration; Macular Edema; Diabetes Complications; Myopia, Degenerative; Choroidal Neovasculari… | Voimassa |
| EMEA/H/C/006502 | Ranluspec | ranibizumab | Wet Macular Degeneration; Macular Edema; Diabetic Retinopathy; Diabetes Complications; Retinal Vein Occlusion… | Voimassa |
| EMEA/H/C/006527 | Susvimo | ranibizumab | Wet Macular Degeneration | Voimassa |
| EMEA/H/C/006528 | Epruvy (previously Ranibizumab Midas) | ranibizumab | Wet Macular Degeneration; Macular Edema; Choroidal Neovascularization; Diabetes Complications | Voimassa |
| EMEA/H/C/006634 | Rexatilux | ranibizumab | Wet Macular Degeneration | Voimassa |
| EMEA/H/C/006926 | Vislyfa | ranibizumab | Wet Macular Degeneration; Macular Edema; Diabetes Complications; Retinal Vein Occlusion; Choroidal Neovascula… | Voimassa |
| EMEA/H/C/006940 | Fovlussea | ranibizumab | Wet Macular Degeneration; Macular Edema; Diabetes Complications; Choroidal Neovascularization | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-ranibizumab-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Byooviz-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/005545), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Byooviz on tarkoitettu aikuisten:
> - ikään liittyvän neovaskulaarisen (kostean) verkkokalvon makulan rappeuman (AMD) hoitoon
> - diabeettisen makulaturvotuksen (DME) aiheuttaman näkökyvyn heikkenemisen hoitoon
> - proliferatiivisen diabeettisen retinopatian (PDR) hoitoon
> - verkkokalvon laskimotukoksesta (verkkokalvon laskimohaara- tai keskuslaskimotukoksesta) johtuvan makulaturvotuksen aiheuttaman näkökyvyn heikkenemisen hoitoon
> - silmän suonikalvon uudissuonittumisen (CNV) aiheuttaman näkökyvyn heikkenemisen hoitoon.

Lähde: [Byooviz — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/byooviz-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/005545; valmistetiedot päivitetty 05/10/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-ranibizumab-1 -->

## Turvallisuushuomioita

- **Tietopohjaan perustuva vasta-aihesignaali:** TxGNN-tietograafissa (ei valmisteyhteenvedon teksti) ranibitsumabiin liitetään vasta-aiheina silmän infektiosairaudet ja sidekalvotulehdus. Tämä on mallin signaali, ei virallinen vasta-aihetieto.
- **Yksittäinen haittatapahtumaraportti:** Kirjallisuudessa on tapausselostus kapselilukkooireyhtymästä ranibitsumabin lasiaisensisäisen injektion jälkeen.
- **Lääkeyhteisvaikutukset:** Yhteisvaikutuksia ei löytynyt tehdyssä haussa.

<!-- review:begin fi-lic-20261106-ranibizumab-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kaikkiaan myyntilupia on 7, ja ne ovat kaikki peruutettuja.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-ranibizumab-1 -->

Valmisteyhteenvedon varoitukset ja vasta-aiheet eivät olleet saatavilla, joten niiden tarkistus on tehtävä erikseen.

---

## Johtopäätös ja jatkotoimet

**Päätös: Etene suojatoimin (Proceed with Guardrails)**

**Perustelut:**
- Ennuste on mekanistisesti uskottava (VEGF-esto), ja kirjallisuudessa on satunnaistettu tutkimus (Pavilion) sekä RIDE/RISE-analyysejä. Ennustettuun käyttöaiheeseen ei ole annettu rekisteröityjä tutkimuksia, joten L1-taso perustuu kirjallisuuteen.

<!-- review:begin fi-lic-20261106-ranibizumab-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ennustettuun käyttöaiheeseen ei ole annettu rekisteröityjä tutkimuksia, joten L1-taso perustuu kirjallisuuteen, ja suomalaiset myyntiluvat ovat kaikki peruutettuja.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-ranibizumab-2 -->

**Jatkaminen edellyttää:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkimista Fimean sivustolta (estävä tietoaukko).
- Vaikutusmekanismin vahvistamista DrugBankista.
- Kirjallisuuden suhteen tarkistamista, koskevatko tulokset nimenomaan vaikeaa ei-proliferatiivista retinopatiaa.

<!-- review:begin fi-lic-20261106-ranibizumab-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kirjallisuuden suhteen tarkistamista, koskevatko tulokset nimenomaan vaikeaa ei-proliferatiivista retinopatiaa. / Myyntilupatilanteen selvittämistä (peruutettujen lupien syyt ja mahdollinen uusi lupa tai käyttö muilla reiteillä).” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-ranibizumab-3 -->

**Muut ennustetut käyttöaiheet (Odota / Hold):** Kaihin eri muodot (kypsymätön, kypsä, tetaaninen, kraniostenoosiin liittyvä, nukleaarinen, kortikaalinen, seniili ja tyypin 2 diabetekseen liittyvä kaihi) sekä vastasyntyneen verenvuototauti saivat korkeat ennustepisteet, mutta niille ei löytynyt uskottavaa mekanistista yhteyttä tai tukevaa terapeuttista näyttöä. Kirjallisuus koski pääosin verkkokalvosairauksia tai kaihileikkauksen yhteydessä annettua ranibitsumabia. Ainoa rekisteröity tutkimus (NCT01406639, perinnöllinen verenvuototauti HHT) peruttiin ilman osallistujia, eikä toinen tutkimus (NCT00470977) liity ennustettuun käyttöaiheeseen. Näitä ei suositella jatkoon.

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Kaikkiaan myyntilupia on 7, ja ne ovat kaikki peruutettuja” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”ja suomalaiset myyntiluvat ovat kaikki peruutettuja” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Myyntilupatilanteen selvittämistä (peruutettujen lupien syyt ja mahdollinen uusi lupa tai käyttö muilla reiteillä)” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 5 myyntilupaa (Ximluci (EMEA/H/C/005617), Lucentis (EMEA/H/C/000715), Epruvy (EMEA/H/C/006528), Ranivisio (EMEA/H/C/005019), Rimmyrah (EMEA/H/C/006055)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Nufymco (ranibizumab-leyk) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05ed75bc-ae21-480b-9be4-cbc51689dd8a) |
| 2026-12-25 | Byooviz-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Byooviz — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/byooviz-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

