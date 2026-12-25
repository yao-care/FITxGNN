---
layout: default
title: Methotrexate
parent: Pelkkä mallin ennuste (L5)
nav_order: 286
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "METHOTREXATE"
predicted_indications: ["pulmonary blastoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "Hodgkins lymphoma", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Methotrexate: ennustettu uusi käyttöaihe Pulmonary blastoma (näytön taso L5). Alkuperäinen käyttöaihe: Arthritis, Psoriatic"
---

# Methotrexate
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **7** kpl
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

## Methotrexate: Pulmonary blastoma
{: .text-alpha }

## Yhden lauseen yhteenveto

Metotreksaatti on antifolaatti, jota on alun perin käytetty nivelreuman, psoriaasin, psoriaattisen artriitin, lasten nivelreuman ja akuutin lymfoblastileukemian hoitoon.
TxGNN-malli ennustaa sen voivan tehota ensisijaisesti **Hodgkinin lymfoomaan** (todistusaineiston perusteella vahvin ehdokas), ja myös keuhkosyöpiin ja lymfoomiin sekä rabdomyosarkoomaan.
Hodgkinin lymfoomasta on koottu **44 kliinistä tutkimusta** ja **20 julkaisua**, mutta suuri osa niistä koskee muita sairauksia tai metotreksaatin käyttöä tukihoitona.

> Huomautus: ennusteluettelon sijalla 1 on keuhkoblastooma (pulmonary blastoma, TxGNN-pistemäärä 0,9945), mutta siitä ei löytynyt lainkaan tutkimus- tai kirjallisuusnäyttöä. Tämä raportti keskittyy Hodgkinin lymfoomaan, koska sen näyttö on listan vahvin. Muut ehdokkaat on käsitelty lyhyesti kohdassa "Muut ennustetut käyttöaiheet".

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Arthritis, Psoriatic;Precursor Cell Lymphoblastic Leukemia-Lymphoma;Psoriasis;Arthritis, Rheumatoid;Arthritis; Arthritis, Psoriatic;Psoriasis;Arthritis, Juvenile Rheumatoid;Arthritis, Rheumatoid |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 2/2) |
| Ennustettu uusi käyttöaihe | Pulmonary blastoma |
| TxGNN-ennustepistemäärä | 0.9945 |
| Näytön taso | L5 (Hodgkinin lymfooma); keuhkoblastoomalla L5 |
| Myyntilupien määrä | 2 (voimassa: 2) |
| Suositeltu päätös | Hold (odotetaan) – tutkimuskysymys, ei valmis käyttöönottoon |

---

## Miksi tämä ennuste on järkevä?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Methotrexate (epävirallinen käännös): ”Metotreksaatti estää dihydrofoolihapporeduktaasia. Tämän entsyymin on pelkistettävä dihydrofolaatit tetrahydrofolaateiksi, ennen kuin niitä voidaan käyttää yhden hiilen ryhmien kantajina puriininukleotidien ja tymidylaatin synteesissä.” Englanninkielinen alkuteksti: "Methotrexate inhibits dihydrofolic acid reductase. Dihydrofolates must be reduced to tetrahydrofolates by this enzyme before they can be utilized as carriers of one-carbon groups in the synthesis of purine nucleotides and thymidylate." ([DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e), versio 2026-11-05; haettu 2026-11-19). Tunnetun tiedon mukaan metotreksaatti on antifolaatti, joka estää DHFR-entsyymiä (dihydrofolaattireduktaasi) ja tymidylaattisynteesiä. Tämä hidastaa nopeasti jakautuvien solujen DNA:n tuotantoa.

Alkuperäiset käyttöaiheet, kuten leukemia ja lymfooma sekä tulehdukselliset sairaudet, liittyvät joko nopeasti jakautuviin lymfoidisoluihin tai immuunijärjestelmän aktiivisuuteen. Siksi on mekanistisesti uskottavaa, että lääke voisi vaikuttaa myös muihin lymfaattisiin kasvaimiin.

Hodgkinin lymfooman kohdalla metotreksaatti on historiallisesti ollut osa lymfoomalääkeyhdistelmiä. Esimerkiksi VBM-hoito (vinblastiini, bleomysiini, metotreksaatti) yhdistettynä sädehoitoon on annettu varhaisvaiheen Hodgkinin lymfoomaan. Katsauksen (PMID 21592816) mukaan täydellisiä remissioita saavutettiin 94–100 %:lla, mutta keuhkotoksisuutta havaittiin.

Näyttö on kuitenkin pääosin epäsuoraa: monissa tutkimuksissa metotreksaattia käytetään osana yhdistelmähoitoa tai siirteen isäntäreaktion (GVHD) ehkäisyyn, ei yksittäisenä lymfoomalääkkeenä.

---

## Kliinisen tutkimuksen näyttö

Hodgkinin lymfoomaan liittyviä tutkimuksia löytyi 44. Alla ovat tärkeimmät. Moni on ei-Hodgkin-lymfoomaa, joten ne tukevat ennustetta vain epäsuorasti.

| Tutkimusnumero | Vaihe | Tila | Osallistujat | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT03206671](https://clinicaltrials.gov/study/NCT03206671) | Vaihe 3 | Käynnissä (ei rekrytoi) | 650 | Lasten ja nuorten aggressiivinen B-solulymfooma (NHL-BFM/NOPHO), rituksimabin rooli; metotreksaattipohjainen solunsalpaajahoito |
| [NCT00002471](https://clinicaltrials.gov/study/NCT00002471) | Vaihe 2 | Päättynyt | Ei tiedossa | Intensiivinen lyhytkestoinen yhdistelmäsolunsalpaajahoito lymfoomassa |
| [NCT00928018](https://clinicaltrials.gov/study/NCT00928018) | Vaihe 3 | Päättynyt | 139 | GVHD-profylaksia lymfoomapotilailla (takrolimuusi/sirolimuusi/metotreksaatti); metotreksaatti immunosuppressanttina |
| [NCT00012051](https://clinicaltrials.gov/study/NCT00012051) | Vaihe 3 | Päättynyt | 340 | Rituksimabi relapsoituneessa B-solu-NHL:ssä; metotreksaatti ei ole tutkittava muuttuja |
| [NCT00290498](https://clinicaltrials.gov/study/NCT00290498) | Vaihe 2 | Päättynyt | 67 | R-HCVAD / R-metotreksaatti-sytarabiini vs. R-CHOP aggressiivisessa B-solulymfoomassa |
| [NCT00005977](https://clinicaltrials.gov/study/NCT00005977) | Vaihe 3 | Päättynyt | 83 | Metotreksaatin annoksen tehostaminen pitkälle edenneessä NHL:ssä ja B-ALL:ssa |
| [NCT00045539](https://clinicaltrials.gov/study/NCT00045539) | Vaihe 2 | Päättynyt | Ei tiedossa | Metotreksaatti ja tiotepa primaarissa keskushermostolymfoomassa |
| [NCT00068250](https://clinicaltrials.gov/study/NCT00068250) | Vaihe 1/2 | Päättynyt | 60 | Metotreksaatti, rituksimabi ja temotsolomidi keskushermostolymfoomassa |
| [NCT01399372](https://clinicaltrials.gov/study/NCT01399372) | Vaihe 2 | Päättynyt | 91 | Rituksimabi, metotreksaatti, prokarbatsiini, vinkristiini ja sytarabiini keskushermostolymfoomassa |
| [NCT00574496](https://clinicaltrials.gov/study/NCT00574496) | Vaihe 2 | Päättynyt | 25 | Salvage-hoito ja allogeeninen kantasolusiirto korkean riskin tai uusiutuneessa Hodgkinin lymfoomassa |

Huomioitavaa: yksikään listatuista tutkimuksista ei testaa metotreksaattia yksinään Hodgkinin lymfoomassa.

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|---------|-----|------|------|---------|
| [21592816](https://pubmed.ncbi.nlm.nih.gov/21592816/) | 2012 | Katsaus | Crit Rev Oncol Hematol | VBM-solunsalpaajahoito ja sädehoito varhaisvaiheen Hodgkinin lymfoomassa: täydellinen remissio 94–100 %, 5 vuoden etenemisvapaa elossaolo 75–95 %; alkuvaiheen tutkimuksissa merkittävää keuhkotoksisuutta |
| [14635074](https://pubmed.ncbi.nlm.nih.gov/14635074/) | 2003 | Kliininen tutkimus | Cancer | VBM-hoito ja sädehoito varhaisvaiheen, suotuisan Hodgkinin lymfooman potilailla (italialainen GISL-kokemus); ristiriitaisia toksisuusraportteja |
| [16525183](https://pubmed.ncbi.nlm.nih.gov/16525183/) | 2006 | Katsaus | J Clin Oncol | Primaarin keskushermostolymfooman diagnostiikka ja hoito |
| [8635099](https://pubmed.ncbi.nlm.nih.gov/8635099/) | 1996 | Kliininen tutkimus | Cancer | Ifosfamidi, etoposidi, sytarabiini ja metotreksaatti (IVAM) relapsoituneessa tai refraktaarisessa aggressiivisessa NHL:ssä |
| [15659500](https://pubmed.ncbi.nlm.nih.gov/15659500/) | 2005 | Satunnaistettu vaiheen 3 tutkimus | J Clin Oncol | Keskisuuri metotreksaattiannos ja suuriannoksinen sytarabiini lasten ja nuorten isosolulymfoomassa |
| [7653488](https://pubmed.ncbi.nlm.nih.gov/7653488/) | 1995 | Kohorttitutkimus | Am J Med | Metotreksaatin käyttö nivelreumassa ja hematologisten syöpien kehittyminen (turvallisuussignaali) |
| [35848760](https://pubmed.ncbi.nlm.nih.gov/35848760/) | 2022 | Kohorttitutkimus | Am J Surg Pathol | Metotreksaattiin liittyvä EBV-positiivinen Hodgkinin lymfooma; 9p24.1-muutos ja PD-L1-ilmentyminen |
| [17452815](https://pubmed.ncbi.nlm.nih.gov/17452815/) | 2007 | Katsaus | Adv Anat Pathol | Immuunipuutokseen liittyvä Hodgkinin lymfooma |
| [24246254](https://pubmed.ncbi.nlm.nih.gov/24246254/) | 2014 | Tapausselostus ja katsaus | J Oral Maxillofac Surg | EBV-positiivinen suun haavauma, joka muistutti Hodgkinin lymfoomaa metotreksaattihoidon yhteydessä |
| [10559573](https://pubmed.ncbi.nlm.nih.gov/10559573/) | 1999 | Katsaus | Dermatology | Ihon T-solulymfooman hoito; pieniannoksinen metotreksaatti hoitoresistentissä mycosis fungoides -taudissa |

Osa kirjallisuudesta koskee metotreksaattiin liittyviä lymfoproliferatiivisia sairauksia, jotka ovat turvallisuussignaali eivätkä tehonäyttö.

<!-- review:begin fi-lic-20261106-methotrexate-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Molemmat myyntiluvat on peruutettu, joten voimassa olevia yksittäisvalmisteen myyntilupia ei ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-methotrexate-1 -->

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/003756 | Jylamvo | methotrexate | Arthritis, Psoriatic; Precursor Cell Lymphoblastic Leukemia-Lymphoma; Psoriasis; Arthritis, Rheumatoid; Arthr… | Voimassa |
| EMEA/H/C/003983 | Nordimet | methotrexate | Arthritis, Psoriatic; Psoriasis; Arthritis, Juvenile Rheumatoid; Arthritis, Rheumatoid | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lic-20261201s-methotrexate-1 -->

> **Tarkistuskorjaus (2026-12-01)**: Alun perin tässä luki: ”Tilanne Suomessa / Vain peruutettuja myyntilupia” Kiinteät myyntilupien määrät ja tilat poistettiin (tarkistus 2026-12-01), koska ne muuttuvat EMA:n viikoittain päivittyvien tietojen mukana; ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Kansallisia myyntilupia (Fimea) ei ole näissä tiedoissa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261201s-methotrexate-1 -->

---

<!-- review:begin fi-lsmpc-20261225-methotrexate-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Jylamvo-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/003756), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Jylamvon käyttöaiheet ovat seuraavat:
> Reuma- ja ihosairaudet
> • Aikuispotilaiden aktiivinen nivelreuma.
> • Nuorten ja vähintään 3-vuotiaiden lasten aktiivinen ja vaikea juveniili idiopaattinen polyartriitti (pJIA), kun hoitovaste ei-steroidisiin tulehduskipulääkkeisiin ei ole ollut riittävä.
> • Vaikea hoitoon vastaamaton psoriaasi, johon muut hoitomuodot, kuten valohoito, PUVA-hoito (psoraleeni ja UVA-säteily) ja retinoidit, eivät tehoa riittävästi, ja aikuispotilaiden vaikea nivelpsoriaasi.

Lähde: [Jylamvo — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/jylamvo-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/003756; valmistetiedot päivitetty 24/11/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-methotrexate-1 -->

## Sytotoksisuus

Metotreksaatti on antimetaboliittityyppinen solunsalpaaja, ja ennustetut uudet käyttöaiheet ovat syöpiä, joten sytotoksisuustiedot ovat olennaisia. Tämän raportin aineistossa ei ole yksityiskohtaisia toksisuustietoja, ellei toisin mainita.

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Perinteinen sytotoksinen lääke (antifolaatti/antimetaboliitti) |
| Luuytimen suppression riski | Korkea suuriannoksisessa hoidossa; verisolujen väheneminen (mm. leukopenia, trombosytopenia) on tunnettu riski. Tarkat tiedot: katso valmisteyhteenvedon varoitukset ja varotoimet |
| Oksentelua aiheuttavuus | Annoksesta riippuva (matala–kohtalainen); tarkista valmisteyhteenvedosta |
| Seurattavat parametrit | Täydellinen verenkuva (differentiaalilaskenta), maksa- ja munuaisarvot; suuriannoksisessa hoidossa myös metotreksaattipitoisuus |
| Käsittelysuojaus | Noudatettava sytotoksisten lääkkeiden käsittelyohjeita |

---

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoituksia ja vasta-aiheita ei ole saatavilla tämän raportin aineistosta. Tätä on pidettävä merkittävänä puutteena ennen etenemistä.

**Tietopohjaiset vasta-aiheet (tietämysgraafista, ei valmisteyhteenvedosta):**
maksan vajaatoiminta ja maksasairaus, munuaissairaus, ohutsuolen ja mahahaavasairaus, haavainen paksusuolitulehdus ja tulehduksellinen suolistosairaus, trombosytopenia, leukopenia, anemia (myös makrosyyttinen), interstitiaalinen keuhkosairaus ja keuhkofibroosi, stomatiitti, sappirakon sairaus, päihde-/riippuvuusongelmat sekä immuunijärjestelmän sairaus.

**Lääkeyhteisvaikutukset:** aineistossa on 100 yhteisvaikutusta; esimerkkejä:
- **Merkittävät (Major):** rabepratsoli, amoksisilliini, asetyylisalisyylihappo
- **Kohtalaiset (Moderate):** doksisykliini, tetrasykliini, klaritromysiini, hydrokortisoni, deksametasoni, betametasoni, triamsinoloni, budesonidi, mesalatsiini, balsalatsidi, amfoterisiini B, bupropioni, pioglitatsoni, akarboosi, kenodeoksikolihappo
- **Vähäinen (Minor):** kaliumsitraatti

---

## Muut ennustetut käyttöaiheet

| Sija | Sairaus | Pistemäärä | Näytön taso | Huomio |
|---|---|---|---|---|
| 1 | Keuhkoblastooma | 0,9945 | L5 | Vain laskennallinen ennuste |
| 2 | Primaarinen keuhkolymfooma | 0,9945 | L5 | Epäsuora kirjallisuus (suuriannoksinen metotreksaatti keskushermostolymfoomassa); ei keuhkospesifistä tutkimusta |
| 4 | Keuhkon hyvin erilaistunut sikiötyyppinen adenokarsinooma | 0,9942 | L5 | Ei tutkimusnäyttöä |
| 6 | Rabdomyosarkooma | 0,9925 | L2 | Vaiheen 2 tutkimus suuriannoksisella metotreksaatilla (PMID 9329466) lasten pitkälle edenneessä rabdomyosarkoomassa; metotreksaatti ei kuulu standardihoitoon |
| 9–10 | Parameningeaalinen ja vaginan botryoidi-rabdomyosarkooma | 0,9921 | L5 | Ei alatyyppikohtaista näyttöä |

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odotetaan)**

**Perustelut:**
- Hodgkinin lymfoomassa on historiallista näyttöä metotreksaattia sisältävästä VBM-hoidosta, mutta tutkimukset ovat pieniä ja vanhoja, ja niissä on raportoitu keuhkotoksisuutta. Rekisteröidyt tutkimukset eivät testaa metotreksaattia suoraan Hodgkinin lymfoomassa.
- Valmisteyhteenvedon turvallisuustiedot puuttuvat. Aineiston mukaan tämä estää etenemisen turvallisuusseulontaan.

<!-- review:begin fi-lic-20261106-methotrexate-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Suomessa ei ole voimassa olevaa myyntilupaa, ja valmisteyhteenvedon turvallisuustiedot puuttuvat.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-methotrexate-2 -->

**Etenemiseksi tarvitaan:**
- Suomen lääkeviraston (Fimea) valmisteyhteenvedon varoitukset ja vasta-aiheet
- Yksityiskohtainen vaikutusmekanismitieto (esim. DrugBankista)
- Tutkimusten tarkistus siitä, onko metotreksaatti anti-lymfoomatekijä vai tukihoito (esim. GVHD-profylaksia)
- Nykyaikaisten Hodgkin-hoitojen (esim. PD-1-estäjät) vertailu VBM-hoitoon
- Turvallisuusseurantasuunnitelma erityisesti maksan, munuaisten ja keuhkojen osalta sekä lääkeyhteisvaikutusten hallinta

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Molemmat myyntiluvat on peruutettu, joten voimassa olevia yksittäisvalmisteen myyntilupia ei ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Suomessa ei ole voimassa olevaa myyntilupaa, ja v” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 2 myyntilupaa (Jylamvo (EMEA/H/C/003756), Nordimet (EMEA/H/C/003983)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e) |
| 2026-12-01 | „&#124; Tilanne Suomessa &#124; Vain peruutettuja myyntilupia &#124;“ → „(poistettu)“ | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Jylamvo-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Jylamvo — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/jylamvo-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

