---
layout: default
title: Siltuximab
parent: Pelkkä mallin ennuste (L5)
nav_order: 402
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "SILTUXIMAB"
predicted_indications: ["extracutaneous mastocytoma", "hepatic infarction", "hepatic veno-occlusive disease", "peliosis hepatis", "Kaposi's sarcoma (disease)", "autosomal recessive familial Mediterranean fever", "aggressive systemic mastocytosis", "autosomal dominant familial periodic fever"]
description: "Siltuximab: ennustettu uusi käyttöaihe Ekstrakutaaninen mastosytooma (extracutaneous mastocytoma) (näytön taso L5). Alkuperäinen käyttöaihe: Giant Lymph Node Hyperplasia"
---

# Siltuximab
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **8** kpl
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

## Siltuximab: Ekstrakutaaninen mastosytooma (extracutaneous mastocytoma)
{: .text-alpha }

## Yhteenveto

Siltuksimabi on anti-IL-6-kimeerinen monoklonaalinen vasta-aine, jota on käytetty jättimäisen imusolmukehyperplasian (Castlemanin tauti) hoitoon.
TxGNN-malli ennustaa sen voivan tehota **ekstrakutaaniseen mastosytoomaan**, mutta ennusteen tueksi ei ole **yhtään kliinistä tutkimusta eikä julkaisua**. Ennuste perustuu pelkästään laskennalliseen malliin.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Giant Lymph Node Hyperplasia |
| Ennustettu uusi käyttöaihe | Ekstrakutaaninen mastosytooma (extracutaneous mastocytoma) |
| TxGNN-ennustepistemäärä | 0.9964 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste voisi olla perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Siltuximab (epävirallinen käännös): ”Siltuksimabi sitoutuu ihmisen IL-6:een ja estää IL-6:n sitoutumisen sekä liukoisiin että kalvoon sitoutuneisiin IL-6-reseptoreihin. IL-6:n on osoitettu osallistuvan moniin normaaleihin fysiologisiin prosesseihin, kuten immunoglobuliinien erityksen indusointiin.” Englanninkielinen alkuteksti: "Siltuximab binds human IL-6 and prevents the binding of IL-6 to both soluble and membrane-bound IL-6 receptors. IL-6 has been shown to be involved in diverse normal physiologic processes such as induction of immunoglobulin secretion." ([DailyMed: Sylvant (siltuximab) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d663642-f52e-49c0-a023-2da083fdfc0b), versio 2024-08-27; haettu 2026-11-19). Siltuksimabi on kuitenkin tunnetusti IL-6:ta estävä vasta-aine, ja sen teho Castlemanin taudissa, jossa IL-6 on keskeinen taudin ajuri, on osoitettu.

IL-6:lla voi olla rooli syöttösolubiologiassa, mutta tämä on spekulatiivista, eikä toimitettu aineisto tue sitä. Alkuperäisen ja ennustetun käyttöaiheen välistä yhteyttä ei ole vahvistettu.

Ennustelistalla on myös muita kohteita, joista yksi on poikkeuksellisesti hieman tuettu:

- **Kaposin sarkooma** (pistemäärä 0,9928, näytön taso L4): Kaposin sarkoomaan ja multisentriseen Castlemanin tautiin liittyy molempiin HHV-8-viruksen osallisuus, ja virus-IL-6 sekä ihmisen IL-6 ajavat HHV-8-liitännäistä tautia. Tämä antaa biologisesti uskottavan, mutta epäsuoran yhteyden siltuksimabiin. Ainoa julkaisu (PMID 39970477) on katsaus Castlemanin taudin etiologioista, ei siltuksimabitutkimus Kaposin sarkoomassa.
- Muut ennusteet (maksainfarkti, maksan veno-okklusiivinen tauti, peliosis hepatis, familiaalinen Välimeren kuume, aggressiivinen systeeminen mastosytoosi, autosomaalisesti dominantti familiaalinen jaksoittainen kuume) perustuvat pelkästään malliin, eikä niille ole toimitettu tutkimus- tai kirjallisuusnäyttöä.

---

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Ensisijaisesta ennusteesta (ekstrakutaaninen mastosytooma) ei ole saatavilla kirjallisuutta. Ainoa koko ennustelistalla tunnistettu julkaisu liittyy Kaposin sarkoomaan:

<!-- review:begin fi-lic-20261106-siltuximab-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Myyntilupa on tilassa "peruutettu", eikä voimassa olevia myyntilupia ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-siltuximab-1 -->

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [39970477](https://pubmed.ncbi.nlm.nih.gov/39970477/) | 2024 | Katsaus | AIDS Reviews | Castlemanin taudin etiologiat: heterogeeninen harvinaisten lymfoproliferatiivisten sairauksien ryhmä; multisentrisen Castlemanin taudin neljää alatyyppiä ja virusinfektioiden roolia on tutkittu laajasti. Ei suoraa tietoa siltuksimabista Kaposin sarkoomassa. |

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/003708 | Sylvant | siltuximab | Giant Lymph Node Hyperplasia | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-siltuximab-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Sylvant-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/003708), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> SYLVANT on tarkoitettu multisentristä Castlemanin tautia (MCD) sairastavien aikuispotilaiden hoitoon, kun ihmisen immuunikatovirus- (HIV) ja ihmisen herpesvirus-8 (HHV8) -testitulos on negatiivinen.

Lähde: [Sylvant — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/sylvant-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/003708; valmistetiedot päivitetty 30/07/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-siltuximab-1 -->

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoituksia ja vasta-aiheita ei ole saatavilla tässä aineistossa, joten turvallisuustiedot tulee tarkistaa valmisteyhteenvedosta.

**Lääkeyhteisvaikutukset:** Yhteisvaikutushaku on tehty, ja yhteensä 100 yhteisvaikutusta löytyi. Alla on esimerkkejä toimitetusta otoksesta (20 ensimmäistä):

- **Merkittävä (Major):** deferiproni
- **Kohtalainen (Moderate):** simvastatiini, apiksabaani, varfariini, rivaroksabaani, dikumaroli, lidokaiini, hydrokodoni, teofylliini, roflumilasti, aminofylliini, oksitrofylliini, takrolimuusi, fentanyyli, tetanustoksoidirokote, nifedipiini
- **Vähäinen (Minor):** sinkkisulfaatti, sinkkiasetaatti, sinkkiglukonaatti, sinkkikloridi

<!-- review:begin fi-lang-20270101-siltuximab-1 -->

> **Tarkistuskorjaus (2027-01-01)**: Alun perin tässä luki: ”**Merkittävä (Major):** deferipronі” Korjaus: Tekstissä oli toisenkielisiä sanoja, jotka tulivat mukaan raporttia luotaessa. Vain sanamuotoa on muutettu; tiedot, mallin ennuste, näytön taso ja päätös ovat ennallaan. Lähde: [本站語言設定 FITxGNN/docs/_config.yml 的 lang（頁面正文一律用這個語言）](https://github.com/yao-care/FITxGNN/blob/main/docs/_config.yml); [正文語言判定程式（母 repo yao-care/txgnn 的 .claude/report_lang.py，2027-01-01 起由各站 gate 執行）](https://github.com/yao-care/txgnn).

<!-- review:end fi-lang-20270101-siltuximab-1 -->

Huomionarvoista on, että IL-6:n esto voi palauttaa tiettyjen CYP450-entsyymien aktiivisuutta, mikä selittää todennäköisesti monia kohtalaisia yhteisvaikutuksia kapean terapeuttisen alueen lääkkeiden (esim. varfariini, takrolimuusi, teofylliini) kanssa.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennustetta tukee vain korkea TxGNN-pistemäärä (0,9964). Kliinisiä tutkimuksia ja kirjallisuutta ei ole, joten näytön taso on L5.
- Kaposin sarkooma on ennustelistan ainoa kohde, jolla on epäsuora biologinen perustelu (HHV-8 ja IL-6), ja se voisi olla jatkoselvityksen tutkimuskysymys (L4).

<!-- review:begin fi-lic-20261106-siltuximab-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kliinisiä tutkimuksia ja kirjallisuutta ei ole, joten näytön taso on L5. Lisäksi lääkkeen Suomen myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-siltuximab-2 -->

**Eteenpäin siirtyminen edellyttää:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkimista Fimean sivustolta (turvallisuusseulonnan estävä tietoaukko)
- Vaikutusmekanismitietojen täydentämistä (esim. DrugBank)
- Kirjallisuushakua IL-6:n eston ja syöttösolusairauksien yhteydestä sekä siltuksimabista HHV-8-liitännäisissä sairauksissa
- Reittiyhteensopivuuden ja saatavuuden selvittämistä

<!-- review:begin fi-lic-20261106-siltuximab-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Reittiyhteensopivuuden ja saatavuuden selvittämistä, koska voimassa olevaa myyntilupaa ei ole” Poistettu: ilmoitettu myyntilupien määrä tai tila ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-siltuximab-3 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Myyntilupa on tilassa "peruutettu", eikä voimassa olevia myyntilupia ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi lääkkeen Suomen myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”koska voimassa olevaa myyntilupaa ei ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Sylvant (siltuximab) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d663642-f52e-49c0-a023-2da083fdfc0b) |
| 2026-12-25 | Sylvant-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Sylvant — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/sylvant-epar-product-information_fi.pdf) |
| 2027-01-01 | **Merkittävä (Major):** deferipronі | Korjattu | [本站語言設定 FITxGNN/docs/_config.yml 的 lang（頁面正文一律用這個語言）](https://github.com/yao-care/FITxGNN/blob/main/docs/_config.yml); [正文語言判定程式（母 repo yao-care/txgnn 的 .claude/report_lang.py，2027-01-01 起由各站 gate 執行）](https://github.com/yao-care/txgnn) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

