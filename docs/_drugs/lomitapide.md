---
layout: default
title: Lomitapide
parent: Pelkkä mallin ennuste (L5)
nav_order: 267
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "LOMITAPIDE"
predicted_indications: ["marcothrombocytopenia with mitral valve insufficiency", "hereditary thrombocytopenia with normal platelets", "dense granule disease", "transient neonatal thrombocytopenia", "thrombocytopenia", "primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "platelet storage pool deficiency"]
description: "Lomitapide: ennustettu uusi käyttöaihe Marcothrombocytopenia with mitral valve insufficiency (näytön taso L5). Alkuperäinen käyttöaihe: Hypercholesterolemia"
---

# Lomitapide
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

## Lomitapide: Marcothrombocytopenia with mitral valve insufficiency
{: .text-alpha }

## Yhden lauseen yhteenveto

Lomitapidi on suun kautta otettava MTP-estäjä (mikrosomaalinen triglyseridien siirtoproteiini), jota on käytetty hyperkolesterolemian hoitoon. TxGNN-malli ennustaa sen olevan mahdollisesti tehokas **hyperlipoproteinemian** hoidossa. Tätä suuntaa tukee **7 kliinistä tutkimusta** ja **20 julkaisua**, mutta kyse on käytännössä lääkkeen nykyiseen käyttöaiheeseen hyvin läheisesti liittyvästä käytöstä eikä varsinaisesta uudelleenkäytöstä.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Hypercholesterolemia |
| Ennustettu uusi käyttöaihe | Marcothrombocytopenia with mitral valve insufficiency |
| TxGNN-ennustepistemäärä | 0.9992 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Proceed with Guardrails (jatka suojatoimin) |

> Huomio: Aineistossa korkeimmat TxGNN-pisteet saivat verihiutaleiden ja hyytymisen häiriöt (esim. perinnölliset trombosytopeniat, Glanzmannin trombasteenia). Näille ei löydy mekanistista yhteyttä, kliinisiä tutkimuksia eikä kirjallisuutta (näytön taso L5, päätös Hold). Tämä raportti keskittyy hyperlipoproteinemiaan, jonka näyttö on ainoa merkittävä.

## Miksi ennuste on perusteltu?

Lomitapidi estää maksasoluissa ja suolen epiteelisoluissa MTP-proteiinia. Tämä estää apoB:tä sisältävien lipoproteiinien (VLDL ja kylomikronit) kokoamisen ja erityksen, mikä alentaa LDL-kolesterolia. Mekanismi on sama kuin hyväksytyssä käytössä homotsygoottisessa familiaalisessa hyperkolesterolemiassa (HoFH).

Hyperkolesterolemia ja hyperlipoproteinemia ovat läheisiä rasva-aineenvaihdunnan häiriöitä, ja HoFH on itsekin hyperlipoproteinemian muoto. Ennuste on siksi biologisesti uskottava, ja kyse on pikemminkin nykyisen käyttöaiheen lähialueesta kuin uudesta käyttötarkoituksesta.

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Lomitapide (epävirallinen käännös): ”JUXTAPID sitoutuu suoraan endoplasmakalvoston luumenissa sijaitsevaan mikrosomaaliseen triglyseridien siirtäjäproteiiniin (MTP) ja estää sitä, mikä estää apo B:tä sisältävien lipoproteiinien kokoamisen enterosyyteissä ja hepatosyyteissä. Tämä estää kylomikronien ja VLDL:n synteesiä.” Englanninkielinen alkuteksti: "JUXTAPID directly binds and inhibits microsomal triglyceride transfer protein (MTP), which resides in the lumen of the endoplasmic reticulum, thereby preventing the assembly of apo B-containing lipoproteins in enterocytes and hepatocytes. This inhibits the synthesis of chylomicrons and VLDL." ([DailyMed: Juxtapid (lomitapide mesylate) prescribing information, Chiesi USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=61a0be9d-ee58-43e0-b5cb-141011835081), versio 2026-03-30; haettu 2026-11-19). PMID 31741187).

## Kliininen tutkimusnäyttö

| Tutkimusnumero | Vaihe | Tila | Osallistujia | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT00730236](https://clinicaltrials.gov/study/NCT00730236) | Vaihe 3 | Valmistunut | 29 | Keskeinen yhden haaran tutkimus HoFH-potilailla; tuki myyntiluvalle |
| [NCT00943306](https://clinicaltrials.gov/study/NCT00943306) | Vaihe 3 | Valmistunut | 19 | Pitkäaikainen avoin jatkotutkimus HoFH:ssa; pitkäaikainen turvallisuus ja teho |
| [NCT04681170](https://clinicaltrials.gov/study/NCT04681170) | Vaihe 3 | Valmistunut | 46 | Lapsipotilaat (HoFH), avoin yhden haaran monikeskustutkimus |
| [NCT02173158](https://clinicaltrials.gov/study/NCT02173158) | Vaihe 3 | Valmistunut | 9 | Japanilaiset HoFH-potilaat; pieni mutta suora näyttö |
| [NCT02135705](https://clinicaltrials.gov/study/NCT02135705) | Ei sovellettavissa | Valmistunut | 260 | LOWER-rekisteri: pitkäaikainen turvallisuus ja teho tosielämässä (havainnoiva) |
| [NCT01556906](https://clinicaltrials.gov/study/NCT01556906) | Vaihe 2 | Valmistunut | 6 | Annoksen nostotutkimus; varhainen turvallisuus ja siedettävyys |
| [NCT02765841](https://clinicaltrials.gov/study/NCT02765841) | Vaihe 3 | Peruttu (withdrawn) | 0 | Lapsipotilastutkimus; ei dataa |
| [NCT02399852](https://clinicaltrials.gov/study/NCT02399852) | Ei sovellettavissa | Peruttu (withdrawn) | 0 | Kaulavaltimon ja aortan ateroskleroosin kuvantamistutkimus; ei dataa |

Kaikki tutkimukset ovat yhden haaran tai avoimia, eikä satunnaistettuja vertailevia vaiheen 3 tutkimuksia ole. Kaksi tutkimusta peruttiin ilman osallistujia.

<!-- review:begin fi-lic-20261106-lomitapide-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ainoa myyntilupa on peruutettu, joten valmisteen saatavuus Suomessa tulee varmistaa.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-lomitapide-1 -->

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|---------|------|------|------|---------|
| [39426393](https://pubmed.ncbi.nlm.nih.gov/39426393/) | 2024 | Kliininen tutkimus (vaihe 3) | Lancet Diabetes Endocrinol | Lomitapidin teho ja turvallisuus lapsipotilailla, joilla HoFH |
| [37130090](https://pubmed.ncbi.nlm.nih.gov/37130090/) | 2023 | Konsensuslausuma | Eur Heart J | Euroopan ateroskleroosiyhdistyksen päivitetty HoFH-ohjeistus ja uudet hoidot |
| [39751968](https://pubmed.ncbi.nlm.nih.gov/39751968/) | 2025 | Katsaus | Curr Atheroscler Rep | Uudet LDL-kolesterolia alentavat hoidot HoFH:ssa |
| [33766264](https://pubmed.ncbi.nlm.nih.gov/33766264/) | 2021 | Katsaus | J Am Coll Cardiol | Uudet LDL-C- ja apoB-tasoa alentavat hoidot |
| [25053660](https://pubmed.ncbi.nlm.nih.gov/25053660/) | 2014 | Ohjeistus/katsaus | Eur Heart J | HoFH:n tunnistaminen ja hoito |
| [31741187](https://pubmed.ncbi.nlm.nih.gov/31741187/) | 2019 | Katsaus | Curr Atheroscler Rep | Lomitapidi ja mipomorseeni: MTP:n ja apoB100:n synteesin esto |
| [28598687](https://pubmed.ncbi.nlm.nih.gov/28598687/) | 2017 | Katsaus | Expert Opin Pharmacother | Lomitapidi hyperkolesterolemian hoidossa |
| [25939291](https://pubmed.ncbi.nlm.nih.gov/25939291/) | 2015 | Katsaus | Cardiol Clin | Familiaalisen hyperkolesterolemian hoitovaihtoehdot, mukaan lukien lomitapidi |
| [21846156](https://pubmed.ncbi.nlm.nih.gov/21846156/) | 2011 | Katsaus | Am J Cardiovasc Drugs | Lomitapidin kehitys familiaalisen ja primaarisen hyperkolesterolemian hoitoon |
| [25702706](https://pubmed.ncbi.nlm.nih.gov/25702706/) | 2015 | Katsaus | Br J Clin Pharmacol | Lomitapidin farmakologinen katsaus |

## Myyntitiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/002578 | Lojuxta | Lomitapide | Hypercholesterolemia | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-lomitapide-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Lojuxta-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/002578), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Lojuxta on tarkoitettu lisähoidoksi vähärasvaisen ruokavalion ja muiden lipidipitoisuuksia pienentävien lääkkeiden sekä mahdollisen LDL-afereesin rinnalle homotsygoottista familiaalista hyperkolesterolemiaa (HoFH) sairastavien aikuispotilaiden ja vähintään 5-vuotiaiden pediatristen potilaiden hoitoon.
> HoFH on varmennettava geneettisesti aina kun mahdollista. Muut primaarin hyperlipoproteinemian muodot ja hyperkolesterolemian sekundaariset syyt (esimerkiksi nefroottinen oireyhtymä, hypotyreoosi) on suljettava pois.

Lähde: [Lojuxta — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/lojuxta-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/002578; valmistetiedot päivitetty 25/06/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-lomitapide-1 -->

## Turvallisuusnäkökohdat

- **Lääkeyhteisvaikutukset:** Tietokannasta löytyi yhteensä 100 mahdollista yhteisvaikutusta. Merkittäviksi (Major) luokiteltuja ovat mm. akarboosi, doksisykliini, pioglitatsoni, bupropioni, aprepitantti, tetrasykliini, kenodeoksikoolihappo, klaritromysiini, minosykliini, naltreksoni, oksandrolonii ja oksymetoloni. Kohtalaisia (Moderate) ovat mm. ranitidiini, loperamidi, budesonidi, simetidiini, saksagliptiini, eliglustaatti ja linagliptiini.
- **Ennakoidut riskit (ennusteen perustelun mukaan):** maksatoksisuus (transaminaasien nousu, maksan rasvoittuminen), ruoansulatuskanavan haittavaikutukset, tiukka rasvarajoitteinen ruokavalio ja REMS-tyyppinen seuranta. Lisäksi CYP3A4:n estäjät ovat keskeisiä yhteisvaikutuksia.

## Johtopäätös ja seuraavat askeleet

**Päätös: Proceed with Guardrails (jatka suojatoimin)**

**Perustelut:**
- Hyperlipoproteinemian osalta mekanismi on suora ja lääke on tutkittu HoFH:ssa useissa valmistuneissa vaiheen 3 tutkimuksissa. Näyttö on kuitenkin yhden haaran tutkimuksista, pieniä potilasmääriä ja kaksi tutkimusta on peruttu. Ennuste on käytännössä nykyisen käyttöaiheen lähialuetta.
- Verihiutaleiden ja hyytymisen häiriöitä koskevat ennusteet (sijat 1–8 ja 10) perustuvat vain graafimalliin, eikä niille ole mekanismia tai kliinistä näyttöä, joten niiden suositus on Hold.

**Jatkaminen edellyttää:**
- Valmisteen saatavuuden selvittäminen Suomessa
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden kokoaminen (tiedot puuttuvat)
- Yksityiskohtaisen vaikutusmekanismitiedon täydentäminen lääketietokannasta
- Maksan toiminnan ja rasvamaksan seurantasuunnitelma sekä yhteisvaikutusten (erityisesti CYP3A4) hallintasuunnitelma
- Täsmennys siitä, mikä hyperlipoproteinemian alatyyppi on kohderyhmänä, koska nykyinen näyttö koskee pääosin HoFH:ta

<!-- review:begin fi-lic-20261106-lomitapide-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Valmisteen saatavuuden selvittäminen Suomessa, koska ainoa myyntilupa on peruutettu” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-lomitapide-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Ainoa myyntilupa on peruutettu, joten valmisteen saatavuus Suomessa tulee varmistaa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”koska ainoa myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Lojuxta (EMEA/H/C/002578) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Juxtapid (lomitapide mesylate) prescribing information, Chiesi USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=61a0be9d-ee58-43e0-b5cb-141011835081) |
| 2026-12-25 | Lojuxta-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Lojuxta — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/lojuxta-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

