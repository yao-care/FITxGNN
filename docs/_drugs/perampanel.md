---
layout: default
title: Perampanel
parent: Pelkkä mallin ennuste (L5)
nav_order: 341
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "PERAMPANEL"
predicted_indications: ["beta-ketothiolase deficiency"]
description: "Perampanel: ennustettu uusi käyttöaihe Beta-ketothiolase deficiency (näytön taso L5). Alkuperäinen käyttöaihe: Epilepsies, Partial"
---

# Perampanel
{: .fs-9 }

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

## Perampanel: Beta-ketothiolase deficiency
{: .text-alpha }

## Yhteenveto

Perampaneeli on AMPA-reseptorin antagonisti, jota on alun perin käytetty osittaisepilepsian (partial epilepsy) hoitoon. TxGNN-malli ennustaa sen voivan olla tehokas **status epilepticuksen** hoidossa. Ennustetta tukee tällä hetkellä **4 kliinistä tutkimusta** ja **18 julkaisua**, mutta näyttö on pääosin retrospektiivistä ja havainnoivaa.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Epilepsies, Partial |
| Ennustettu uusi käyttöaihe | Beta-ketothiolase deficiency |
| TxGNN-ennustepistemäärä | 0.9979 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Proceed with Guardrails (eteneminen suojatoimin) |

Huomio: tulos on valittu ennusteista, joissa status epilepticuksella on vahvin näyttö.

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Perampanel (epävirallinen käännös): ”Perampaneeli on postsynaptisten hermosolujen ionotrooppisen α-amino-3-hydroksi-5-metyyli-4-isoksatsolipropionihappo (AMPA) -glutamaattireseptorin ei-kilpaileva antagonisti. Glutamaatti on keskushermoston tärkein eksitatorinen välittäjäaine, ja sillä on osuutta useisiin hermosolujen liiallisen eksitaation aiheuttamiin neurologisiin sairauksiin.” Englanninkielinen alkuteksti: "Perampanel is a non-competitive antagonist of the ionotropic α-amino-3-hydroxy-5-methyl-4-isoxazolepropionic acid (AMPA) glutamate receptor on post-synaptic neurons. Glutamate is the primary excitatory neurotransmitter in the central nervous system and is implicated in a number of neurological disorders caused by neuronal over excitation." ([DailyMed: Fycompa (perampanel) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=71cf3309-e182-473c-8b0b-280cabd0e122), versio 2022-12-28; haettu 2026-11-19). Tunnetun tiedon mukaan perampaneeli on selektiivinen, ei-kilpaileva AMPA-reseptorin antagonisti, jonka teho osittaisepilepsiassa on osoitettu. Mekanistisesti se voi soveltua myös kohtaustilan hoitoon.

Pitkittyneessä kohtaustilassa GABA-reseptoreita siirtyy solun sisään (bentsodiatsepiiniresistenssi) ja synaptisten AMPA-reseptorien ilmentyminen lisääntyy. Tämän vuoksi ei-kilpaileva AMPA-salpaus on perusteltu erityisesti refraktaarisissa tapauksissa. Prekliininen tutkimus tukee perampaneelin käyttöä midatsolaamin lisälääkkeenä.

Alkuperäinen käyttöaihe (osittaisepilepsia) ja uusi käyttöaihe (kohtaustila) liittyvät molemmat aivokuoren liialliseen kiihtyvyyteen ja glutamaattivälitteiseen kohtaustoimintaan. Systemaattiset katsaukset, tapaussarjat ja monikansalliset raportit viittaavat siihen, että perampaneeli voi auttaa katkaisemaan refraktaarisen kohtaustilan.

---

## Kliininen tutkimusnäyttö

| Tutkimusnumero | Vaihe | Tila | Osallistujat | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT05756621](https://clinicaltrials.gov/study/NCT05756621) | N/A | Valmistunut | 84 | Retrospektiivinen monikeskuskohortti: ketamiini + perampaneeli supra-refraktaarisessa kohtaustilassa sydänpysähdyksen jälkeen |
| [NCT04309721](https://clinicaltrials.gov/study/NCT04309721) | Vaihe 3 | Keskeytetty | 1 | Satunnaistettu tutkimus: enteraalinen perampaneeli lisälääkkeenä fokaalisessa motorisessa kohtaustilassa; ei käyttökelpoista tehoaineistoa |
| [NCT05684978](https://clinicaltrials.gov/study/NCT05684978) | Vaihe 4 | Keskeytetty | 1 | Perampaneelin teho ja turvallisuus refraktaarisessa kohtaustilassa; ei informatiivinen |
| [NCT06401707](https://clinicaltrials.gov/study/NCT06401707) | Vaihe 2 | Rekrytoi | 52 | Satunnaistettu lumekontrolloitu pilotti: perampaneeli kohtaustilan ehkäisyyn sydänpysähdyksen jälkeen |

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|---------|-----|------|------|---------|
| [35151187](https://pubmed.ncbi.nlm.nih.gov/35151187/) | 2022 | Systemaattinen katsaus | Epilepsy & Behavior | Perampaneelin teho ja turvallisuus kohtaustilan katkaisussa (SE, RSE, SRSE) |
| [30076046](https://pubmed.ncbi.nlm.nih.gov/30076046/) | 2018 | Systemaattinen katsaus | Epilepsy & Behavior | Teho ja siedettävyys refraktaarisessa ja supra-refraktaarisessa kohtaustilassa |
| [30613951](https://pubmed.ncbi.nlm.nih.gov/30613951/) | 2019 | Retrospektiivinen monikeskuskohortti | Acta Neurol Scand | Perampaneelin käyttö kohtaustilassa Itävallassa, Suomessa, Saksassa ja Espanjassa |
| [33754209](https://pubmed.ncbi.nlm.nih.gov/33754209/) | 2021 | Kohorttitutkimus | J Neurol | 81 potilasta refraktaarisessa ja supra-refraktaarisessa kohtaustilassa; tehokas annos selvitettiin |
| [38872031](https://pubmed.ncbi.nlm.nih.gov/38872031/) | 2024 | Retrospektiivinen kohortti | Neurocritical Care | Lisälääkkeenä refraktaarisessa kohtaustilassa ja anoksisessa enkefalopatiassa |
| [39436521](https://pubmed.ncbi.nlm.nih.gov/39436521/) | 2025 | Tapaussarja | Neurol Sci | Perampaneelin teho ja turvallisuus refraktaarisessa kohtaustilassa |
| [38256862](https://pubmed.ncbi.nlm.nih.gov/38256862/) | 2023 | Tapaussarja | Pharmaceuticals | Refraktaarinen kohtaustila, jossa epäilty tulehduksellinen etiologia (7 potilasta) |
| [25962657](https://pubmed.ncbi.nlm.nih.gov/25962657/) | 2015 | Havainnoiva | Epilepsy & Behavior | Refraktaarinen ja supra-refraktaarinen kohtaustila neurologisella teho-osastolla |
| [32915470](https://pubmed.ncbi.nlm.nih.gov/32915470/) | 2020 | Prekliininen (eläin) | Ann N Y Acad Sci | Allopregnanoloni ja perampaneeli midatsolaamin lisänä rotan DFP-kohtaustilamallissa |
| [29663350](https://pubmed.ncbi.nlm.nih.gov/29663350/) | 2018 | Katsaus | Epilepsia | AMPA-reseptorien ja niiden antagonistien rooli kohtaustilassa |

---

## Tiedot Suomen markkinoilta

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/002434 | Fycompa | perampanel | Epilepsies, Partial | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-perampanel-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Fycompa-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/002434), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Fycompa (perampaneeli) on tarkoitettu seuraavien häiriöiden liitännäishoitoon:
> - vähintään 4-vuotiaiden potilaiden paikallisalkuiset (toissijaisesti yleistyneet tai yleistymättömät) kohtaukset
> - vähintään 7-vuotiaiden, idiopaattista yleistynyttä epilepsiaa sairastavien potilaiden primaaristi yleistyneet toonis-klooniset kohtaukset.

Lähde: [Fycompa — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/fycompa-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/002434; valmistetiedot päivitetty 10/07/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-perampanel-1 -->

## Turvallisuusnäkökohdat

- **Lääkeinteraktiot:** Tietokannasta löytyi yhteensä 56 interaktiota. Esimerkkejä kohtalaisen tason interaktioista: morfiini, deksametasoni, kodeiini, hydrokodoni, metoklopramidi, prometatsiini, etanoli, dronabinoli, nabiloni, klorokiini ja hydroksiklorokiini. Klaritromysiini on lievä interaktio. Useat näistä liittyvät keskushermostoa lamaavaan vaikutukseen.
- **Käyttäytymisvaikutukset:** Kirjallisuudessa kuvataan perampaneelin yhteydessä ärtyneisyyttä, psykoosia (tapausraportti, jossa mainitaan psykiatrisia ja käyttäytymiseen liittyviä haittoja koskeva varoitus) sekä ruokaa kohtaan kehittynyt vastenmielisyys (tapausraportti).

<!-- review:begin fi-lic-20261106-perampanel-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Lupa on peruutettu, joten voimassa olevia myyntilupia ei ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-perampanel-1 -->

Muiden varoitusten ja vasta-aiheiden osalta katso valmisteyhteenveto.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Proceed with Guardrails (eteneminen suojatoimin)**

**Perustelu:**
Mekanistinen peruste on vahva ja useat systemaattiset katsaukset sekä kohorttitutkimukset tukevat perampaneelin käyttöä refraktaarisessa kohtaustilassa. Valmistuneita satunnaistettuja tutkimuksia ei kuitenkaan ole: kaksi rekisteröityä tutkimusta keskeytyi yhden osallistujan jälkeen ja vaiheen 2 tutkimus on yhä kesken. Käyttö tulisi rajata refraktaarisiin tapauksiin ja seurantaan.

**Etenemiseksi tarvitaan:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden kokoaminen (Fimean aineisto puuttuu; tämä estää turvallisuusseulonnan)
- Yksityiskohtainen vaikutusmekanismitieto (DrugBank)
- Valmistunut satunnaistettu tutkimus (esim. NCT06401707:n tulokset)
- Käyttäytymishaittojen ja interaktioiden seurantasuunnitelma
- Selvitys Suomen markkinatilanteesta, sekä lääkemuodon ja antoreitin soveltuvuudesta tehohoitoon

<!-- review:begin fi-lic-20261106-perampanel-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Selvitys Suomen markkinatilanteesta, koska Fycompa-lupa on peruutettu, sekä lääkemuodon ja antoreitin soveltuvuudesta tehohoitoon” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-perampanel-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lupa on peruutettu, joten voimassa olevia myyntilupia ei ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”koska Fycompa-lupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Fycompa (perampanel) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=71cf3309-e182-473c-8b0b-280cabd0e122) |
| 2026-12-25 | Fycompa-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Fycompa — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/fycompa-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

