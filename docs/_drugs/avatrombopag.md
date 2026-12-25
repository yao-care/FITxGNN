---
layout: default
title: Avatrombopag
parent: Pelkkä mallin ennuste (L5)
nav_order: 56
drugbank_id: DB11995
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Avatrombopag: ennustettu uusi käyttöaihe Marcothrombocytopenia with mitral valve insufficiency (näytön taso L5). Alkuperäinen käyttöaihe: Trombosytopenia"
monitor_inn: "Avatrombopag"
predicted_indications: ["marcothrombocytopenia with mitral valve insufficiency", "hereditary thrombocytopenia with normal platelets", "transient neonatal thrombocytopenia", "dense granule disease", "amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "lower motor neuron syndrome with late-adult onset", "Mills syndrome", "monomelic amyotrophy"]
---

# Avatrombopag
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

## Avatrombopaagi: Trombosytopeniasta marcothrombocytopenia with mitral valve insufficiency -ennusteeseen
{: .text-alpha }

## Yhden lauseen yhteenveto

Avatrombopaagi on trombopoietiinireseptorin (TPO-R) agonisti, jota on alun perin käytetty **trombosytopenian** hoitoon. TxGNN-malli ennustaa sen voivan tehota ensisijaisesti sairauteen **marcothrombocytopenia with mitral valve insufficiency** (perinnöllinen makrotrombosytopenia, johon liittyy mitraaliläpän vuoto). Ennuste perustuu pelkästään laskennalliseen malliin: **kliinisiä tutkimuksia ja julkaisuja ei ole**.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Trombosytopenia |
| Ennustettu uusi käyttöaihe | Marcothrombocytopenia with mitral valve insufficiency |
| TxGNN-ennustepisteet | 1.0000 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

Avatrombopaagi on suun kautta otettava TPO-R:n (MPL-geeni) agonisti. Se edistää megakaryosyyttien lisääntymistä ja siten verihiutaleiden tuotantoa. Solukokeissa sen EC50-arvo reseptorin aktivaatiolle oli 3,3 nM, ja suurin vaikutus vastasi rekombinantin ihmisen trombopoietiinin vaikutusta. ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Avatrombopag vaikutusmekanismiksi (epävirallinen käännös): ”Trombopoietiinireseptorin agonisti”. Englanninkielinen alkuteksti: "Thrombopoietin receptor agonist" ([ChEMBL CHEMBL2103883 (avatrombopag): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2103883), CC BY-SA 3.0; haettu 2026-11-19).

Alkuperäinen käyttöaihe, trombosytopenia, ja ennustettu käyttöaihe ovat molemmat sairauksia, joissa verihiutaleita on liian vähän. Mekanistinen yhteys on uskottava vain, jos verihiutalepuutos johtuu vähentyneestä tuotannosta ja megakaryosyyttilinja vastaa edelleen TPO-R-signalointiin. Mitraaliläpän vuotoa lääke ei todennäköisesti korjaa.

Muut ennustetut käyttöaiheet ovat heikommin perusteltuja:
- **Hereditary thrombocytopenia with normal platelets** ja **transient neonatal thrombocytopenia**: mekanismi on uskottava, mutta tautinimike on epäselvä (mahdollinen ontologia-artefakti) tai tila paranee itsestään, eikä vastasyntyneiden turvallisuustietoa ole.
- **Dense granule disease**: kyseessä on ensisijaisesti verihiutaleiden toimintahäiriö, joten verihiutalemäärän nosto auttaisi vain osittain.
- **ALS-sairauden ja muiden motoneuronisairauksien** (lower motor neuron syndrome, Mills syndrome, monomelic amyotrophy), sekä **polymicrogyria**: biologista yhteyttä TPO-R-agonismiin ei havaittu. Korkeat pisteet (0.9999) tulevat TxGNN-mallista (deep learning) ja voivat heijastaa mallin oppimia samankaltaisuuksia sairauksien välillä, eivät biologista näyttöä.

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004722 | Doptelet | avatrombopag maleate | Thrombocytopenia | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-avatrombopag-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Doptelet-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004722), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Doptelet on tarkoitettu vaikean trombosytopenian hoitoon aikuispotilaille, joilla on krooninen maksasairaus ja joille suunnitellaan kajoavaa toimenpidettä.
> Doptelet on tarkoitettu primaarin kroonisen immuunitrombosytopenian (ITP) hoitoon aikuispotilaille, jotka ovat resistenttejä muille hoidoille (esim. kortikosteroidit, immunoglobuliinit).

Lähde: [Doptelet — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/doptelet-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004722; valmistetiedot päivitetty 30/06/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-avatrombopag-1 -->

## Turvallisuusnäkökohdat

- **Lääkeaineyhteisvaikutukset**: Tässä aineistossa ei ole lueteltu varsinaisia yhteisvaikutuksia. Ainoa tieto on farmakologinen: avatrombopaagin kohde on trombopoietiinireseptori (MPL).

Tarkemmat turvallisuustiedot, varoitukset ja vasta-aiheet on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennusteet perustuvat pelkästään laskennalliseen malliin (L5), eikä yhtään kliinistä tutkimusta tai julkaisua tue niitä.

<!-- review:begin fi-lic-20261106-avatrombopag-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ennusteet perustuvat pelkästään laskennalliseen malliin (L5), eikä yhtään kliinistä tutkimusta tai julkaisua tue niitä. Lisäksi Suomessa ainoa myyntilupa on peruttu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-avatrombopag-1 -->

**Eteenpäin siirtyminen edellyttää:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hakemista Fimeasta (turvallisuusseulonta ei ole mahdollista ilman niitä)
- Vaikutusmekanismitietojen täydentämistä DrugBankista
- Kirjallisuushakua ja kliinisten tutkimusten rekisterihakua perinnöllisistä makrotrombosytopenioista
- Tautinimikkeiden (esim. "thrombocytopenia with normal platelets") tarkistamista mahdollisten ontologia-artefaktien poissulkemiseksi
- Lapsipotilaiden ja vastasyntyneiden turvallisuustietojen arviointia, jos nämä käyttöaiheet otetaan tarkasteluun

<!-- review:begin fi-lic-20261106-avatrombopag-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Lapsipotilaiden ja vastasyntyneiden turvallisuustietojen arviointia, jos nämä käyttöaiheet otetaan tarkasteluun / Myyntiluvan peruuntumisen syyn selvittämistä sekä sen vaikutusta lääkkeen saatavuuteen Suomessa” Poistettu: väite oli ristiriidassa myyntilupatietojen kanssa (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-avatrombopag-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi Suomessa ainoa myyntilupa on peruttu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Myyntiluvan peruuntumisen syyn selvittämistä sekä sen vaikutusta lääkkeen saatavuuteen Suomessa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella (päivitetty 2026-11-20; aiempi versio tallessa lokissa) | [ChEMBL CHEMBL2103883 (avatrombopag): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2103883) |
| 2026-12-25 | Doptelet-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Doptelet — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/doptelet-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

