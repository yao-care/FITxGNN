---
layout: default
title: Cerliponase Alfa
parent: Pelkkä mallin ennuste (L5)
nav_order: 106
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Cerliponase Alfa: ennustettu uusi käyttöaihe Scheien oireyhtymä (näytön taso L5). Alkuperäinen käyttöaihe: Neuronaaliset seroidilipofuskinoosit"
monitor_inn: "CERLIPONASE ALFA"
predicted_indications: ["Scheie syndrome", "Hurler syndrome", "lysosomal storage disease with skeletal involvement", "cholesteryl ester storage disease", "Gaucher disease", "familial encephalopathy with neuroserpin inclusion bodies", "Wolman disease with hypolipoproteinemia and acanthocytosis", "proximal myopathy with extrapyramidal signs", "autosomal ichthyosis syndrome with fatal disease course"]
---

# Cerliponase Alfa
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

## Serliponaasialfa: Scheien oireyhtymä
{: .text-alpha }

## Yhden lauseen yhteenveto

Serliponaasialfa on entsyymikorvaushoito, jota on alun perin käytetty **neuronaalisten seroidilipofuskinoosien** (CLN2-tauti) hoitoon.
TxGNN-malli ennustaa sen voivan tehota **Scheien oireyhtymään**, mutta ennusteen tueksi ei ole **yhtään kliinistä tutkimusta eikä julkaisua**. Ennuste perustuu pelkästään mallin graafipohjaiseen päättelyyn.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Neuronaaliset seroidilipofuskinoosit |
| Ennustettu uusi käyttöaihe | Scheien oireyhtymä |
| TxGNN-ennustepisteet | 0.9998 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on (tai ei ole) perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Cerliponase Alfa (epävirallinen käännös): ”CLN2-tauti on hermostoa rappeuttava sairaus, jonka aiheuttaa lysosomaalisen entsyymin tripeptidyylipeptidaasi-1:n (TPP1) puutos; TPP1 pilkkoo polypeptidejä keskushermostossa. TPP1:llä ei ole tunnettua substraattispesifisyyttä. […] Serliponaasi alfa (rhTTP1), joka on proentsyymi, otetaan keskushermoston kohdesoluihin, ja se siirtyy lysosomeihin kationiriippumattoman mannoosi-6-fosfaattireseptorin (CI-MPR, tunnetaan myös nimellä M6P/IGF2-reseptori) välityksellä.” Englanninkielinen alkuteksti: "CLN2 disease is a neurodegenerative disease caused by deficiency of the lysosomal enzyme tripeptidyl peptidase-1 (TPP1), which catabolizes polypeptides in the CNS. TPP1 has no known substrate specificity. […] Cerliponase alfa (rhTTP1), a proenzyme, is taken up by target cells in the CNS and is translocated to the lysosomes through the Cation Independent Mannose-6-Phosphate Receptor (CI-MPR, also known as M6P/IGF2 receptor)." ([DailyMed: Brineura (cerliponase alfa) prescribing information, BioMarin Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=485ab3c5-0359-4878-872f-2fe1e7df4047), versio 2024-08-05; haettu 2026-11-19). Tunnetun tiedon perusteella serliponaasialfa on yhdistelmä-DNA-tekniikalla valmistettu tripeptidyylipeptidaasi 1 (TPP1) -entsyymi. Sitä annetaan aivokammioihin (intraventrikulaarisesti) CLN2-taudin hoitoon.

Scheien oireyhtymä (lievä MPS I -muoto) johtuu alfa-L-iduronidaasin puutteesta, joka on eri lysosomaalinen entsyymi kuin TPP1. Yhteys rajoittuu yleiseen lysosomaalisten kertymätautien ja entsyymikorvaushoidon käsitteeseen. TPP1 ei voi korvata iduronidaasia, joten suoraa mekanistista perustetta ei ole. Korkea TxGNN-pistemäärä on vain graafipohjainen ennuste.

Samanlainen päätelmä pätee myös muihin ennustettuihin käyttöaiheisiin. Esimerkiksi Hurlerin oireyhtymässä (vaikea MPS I) vika on samassa iduronidaasientsyymissä, ja siihen on jo olemassa kohdennettuja hoitoja (laronidaasi, kantasolusiirto). Kolesterolinesterien kertymätaudissa ja Wolmanin taudissa vika on lysosomaalisessa happamassa lipaasissa, johon on entsyymikohtainen hoito (sebelipaasialfa). Gaucherin taudissa puuttuu glukoserebrosidaasi, ja siihenkin on jo entsyymikorvaus- ja substraatinestohoitoja.

---

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole rekisteröityjä kliinisiä tutkimuksia, jotka liittyisivät serliponaasialfan käyttöön Scheien oireyhtymässä.

---

## Kirjallisuusnäyttö

Scheien oireyhtymän osalta ei ole saatavilla aiheeseen liittyvää kirjallisuutta.

Muiden ennustettujen käyttöaiheiden osalta löytyi vain yksi julkaisu (Gaucherin tauti, sijalla 5):

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [41527340](https://pubmed.ncbi.nlm.nih.gov/41527340/) | 2026 | Katsaus | Journal of inherited metabolic disease | Lysosomaalisten kertymätautien luonnollisen taudinkulun kartoitus Gaucherin tautia mallina käyttäen. Julkaisu ei arvioi serliponaasialfaa, vaan antaa vain taustatietoa. |

---

## Markkinatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004065 | Brineura | cerliponase alfa | Neuronal Ceroid-Lipofuscinoses | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-cerliponase_alfa-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Brineura-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004065), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Brineura on tarkoitettu neuronaalisen seroidilipofuskinoosi tyyppi 2:n (CLN2), toiselta nimeltään tripeptidyylipeptidaasi 1:n (TPP1) puute, hoitoon.

Lähde: [Brineura — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/brineura-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004065; valmistetiedot päivitetty 11/06/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-cerliponase_alfa-1 -->

## Turvallisuushuomiot

Turvallisuustiedot on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennusteelle ei ole kliinistä tai kirjallista tukea (näytön taso L5), eikä ole mekanistista perustetta, koska TPP1 ei korvaa iduronidaasia. Kaikki kymmenen ennustettua käyttöaihetta on arvioitu tasolla Hold.
- Turvallisuustiedot puuttuvat, joten edetä ei voi.

<!-- review:begin fi-lic-20261106-cerliponase_alfa-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Lisäksi Suomessa on vain yksi peruutettu myyntilupa, ja turvallisuustiedot puuttuvat, joten edetä ei voi.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-cerliponase_alfa-1 -->

**Eteneminen edellyttäisi seuraavaa:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkiminen Fimeasta (estävä tietoaukko)
- Vaikutusmekanismitietojen täydentäminen DrugBankista
- Prekliinistä tai mekanistista näyttöä siitä, että TPP1 voisi vaikuttaa Scheien oireyhtymän patologiaan
- Antoreittien yhteensopivuuden arviointi (nykyinen reitti on intraventrikulaarinen)
- Vaihtoehtoisesti sellaisen ennustetun käyttöaiheen valinta, jolla on vahvempi biologinen peruste

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi Suomessa on vain yksi peruutettu myyntilupa, ja t” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Brineura (EMEA/H/C/004065) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Brineura (cerliponase alfa) prescribing information, BioMarin Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=485ab3c5-0359-4878-872f-2fe1e7df4047) |
| 2026-12-25 | Brineura-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Brineura — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/brineura-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

