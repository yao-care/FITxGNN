---
layout: default
title: Melphalan
parent: Pelkkä mallin ennuste (L5)
nav_order: 279
drugbank_id: DB01042
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "Melphalan"
predicted_indications: ["female breast carcinoma", "rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "cervical mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma"]
description: "Melphalan: ennustettu uusi käyttöaihe Female breast carcinoma (näytön taso L5). Alkuperäinen käyttöaihe: Multiple Myeloma"
---

# Melphalan
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **6** kpl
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

## Melphalan: Female breast carcinoma
{: .text-alpha }

## Yhden lauseen yhteenveto

Melfalaani on DNA:ta alkyloiva solunsalpaaja (typpisinappikaasujohdannainen), jota on käytetty multippelin myelooman, lymfoomien, leukemioiden, neuroblastooman ja munasarjasyövän hoitoon sekä kantasolusiirtoa edeltävässä esihoidossa.
TxGNN-malli ennustaa sen voivan tehoavaa **gonadaaliseen itusolukasvaimeen**.
Tätä suuntaa tukee tällä hetkellä **7 kliinistä tutkimusta** ja **1 julkaisu**, mutta näyttö on epäsuoraa, koska melfalaania on käytetty lähinnä osana suuriannoksisia yhdistelmähoitoja.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Multiple Myeloma;Hodgkin Disease;Lymphoma, Non-Hodgkin;Precursor Cell Lymphoblastic Leukemia-Lymphoma;Leukemia, Myeloid, Acute;Neuroblastoma;Ovarian Neoplasms;Hematopoietic Stem Cell Transplantation |
| Ennustettu uusi käyttöaihe | Female breast carcinoma |
| TxGNN-ennustepistemäärä | 0.9967 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota lisänäyttöä); jatkotutkimuskysymyksenä (Research Question) |

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Melphalan (epävirallinen käännös): ”Melfalaani on bis-kloorietyyliamiinityyppinen alkyloiva aine. Tämän vuoksi sen sytotoksisuus näyttää liittyvän siihen, missä määrin se muodostaa DNA:n juosteiden välisiä ristisidoksia, todennäköisesti sitoutumalla guaniinin N 7 -asemaan.” Englanninkielinen alkuteksti: "Melphalan is an alkylating agent of the bischloroethylamine type. As a result, its cytotoxicity appears to be related to the extent of its interstrand cross-linking with DNA, probably by binding at the N 7 position of guanine." ([DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c), versio 2026-09-15; haettu 2026-11-19). Tunnetun tiedon perusteella melfalaani on DNA:ta alkyloiva aine, joka muodostaa DNA-juosteiden välisiä ristisidoksia ja on myrkyllinen nopeasti jakautuville soluille. Sen teho on osoitettu alkuperäisissä käyttöaiheissa, ja mekanistisesti se voi soveltua myös itusolukasvaimiin.

Itusolukasvaimet ovat tunnetusti herkkiä DNA:ta vaurioittaville solunsalpaajille, mikä tekee ennusteesta uskottavan. Toisaalta kerätyissä tutkimuksissa melfalaani on annettu pääosin osana suuriannoksista solunsalpaajahoitoa ja autologista kantasolutukea uusiutuneessa tai huonoennusteisessa taudissa, ei yksittäisenä lääkkeenä. Melfalaanin osuutta hoitovasteeseen ei siksi voida erottaa muista lääkkeistä.

---

## Kliininen tutkimusnäyttö

| Tutkimustunnus | Vaihe | Tila | Osallistujia | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT00936936](https://clinicaltrials.gov/study/NCT00936936) | Vaihe 2 | Päättynyt | 64 | Kaksi suuriannoksista solunsalpaajakuuria (mm. gemsitabiini, doketakseli, melfalaani, karboplatiini; sitten ifosfamidi, karboplatiini, etoposidi) huonoennusteisessa uusiutuneessa itusolukasvaimessa. Suorin näyttö, mutta melfalaanin osuus on epävarma. |
| [NCT00003425](https://clinicaltrials.gov/study/NCT00003425) | Vaihe 1/2 | Päättynyt | 25 | Annosta nostava melfalaani, kantasolutuki ja amifostiinisuoja syöpäpotilailla; pieni sekapotilasaineisto. |
| [NCT00060255](https://clinicaltrials.gov/study/NCT00060255) | Vaihe 2 | Päättynyt | 451 | Kahdeksan suuriannoksista solunsalpaajaohjelmaa ja autologinen siirto hematologisissa syövissä ja valikoiduissa kiinteissä kasvaimissa; heterogeeninen aineisto. |
| [NCT00638898](https://clinicaltrials.gov/study/NCT00638898) | Vaihe 1 | Päättynyt | 25 | Busulfaani, melfalaani ja topotekaani autologisen siirron yhteydessä edenneissä ja uusiutuneissa kasvaimissa; yhdistelmähoito. |
| [NCT00536601](https://clinicaltrials.gov/study/NCT00536601) | Ei sovellettavissa | Päättynyt | 174 | Suuriannoksiset hoito-ohjelmat ± koko kehon sädetys ennen autologista siirtoa; itusolukasvainkohtaista tietoa ei ole selvästi. |
| [NCT00002750](https://clinicaltrials.gov/study/NCT00002750) | Vaihe 1 | Päättynyt | 6 | Intratekaalinen melfalaani neoplastisessa meningiitissä; antoreitti ja asetelma poikkeavat itusolukasvaimen hoidosta. |
| [NCT00003926](https://clinicaltrials.gov/study/NCT00003926) | Vaihe 1 | Keskeytetty | 13 | Amifostiini suojalääkkeenä lasten kiinteissä kasvaimissa; painopiste tukihoidossa, ei melfalaanin tehossa. |

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [14151951](https://pubmed.ncbi.nlm.nih.gov/14151951/) | 1964 | Muu (aivolisäketoimintatutkimus) | Acta - Unio Internationalis Contra Cancrum | Hormonaalisten ja alkyloivien lääkkeiden vaikutus aivolisäkkeen follikkelia stimuloivaan toimintaan; tiivistelmää ei ole saatavilla, eikä kyse ole suoraan hoitotehosta. |

---

## Markkinatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/005173 | Phelinun | melphalan hydrochloride | Multiple Myeloma; Hodgkin Disease; Lymphoma, Non-Hodgkin; Precursor Cell Lymphoblastic Leukemia-Lymphoma; Leu… | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-melphalan-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Phelinun-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/005173), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Suuriannoksinen Phelinun, jota käytetään yksinään tai muihin sytotoksisiin lääkevalmisteisiin ja/tai koko kehon sädehoitoon yhdistettynä, on tarkoitettu seuraavien sairauksien hoitoon:
> - multippeli myelooma
> - lymfooma (Hodgkinin lymfooma, non-Hodgkin-lymfooma)

Lähde: [Phelinun — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/phelinun-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/005173; valmistetiedot päivitetty 18/06/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-melphalan-1 -->

## Sytotoksisuus

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Perinteinen sytotoksinen lääke (alkyloiva aine, typpisinappikaasujohdannainen) |
| Luuydinsuppression riski | Korkea (tietokannan haittayhteyksissä mm. neutropenia, trombosytopenia, leukopenia ja anemia) |
| Oksentelua aiheuttavuus | Kohtalainen (luokitus lääkeryhmän perusteella) |
| Seurattavat parametrit | Verenkuva erotuslaskennalla, maksa- ja munuaisarvot |
| Käsittelysuojaus | Sytostaattien käsittelyohjeiden mukaiset suojatoimet ovat tarpeen |

Tarkemmat tiedot: ks. valmisteyhteenvedon varoitukset ja varotoimet.

---

## Turvallisuusnäkökohdat

- **Vasta-aiheet (tietämysverkon perusteella, ei valmisteyhteenvedosta):** munuaissairaus, trombosytopenia, anemia (myös makrosyyttinen ja hemolyyttinen), leukopenia, agranulosytoosi, neutropenia (useat synnynnäiset muodot mukaan lukien), interstitiaalinen keuhkosairaus, keuhkofibroosi, lääkeaiheutteinen maksavaurio ja vaskuliitti.
- **Lääkeyhteisvaikutukset (100 kirjattua, tärkeimmät):**
  - Kohtalaiset: amfoterisiini B (myös lipidikompleksi-, kolesterolisulfaatti- ja liposomaalinen muoto).
  - Lievät: simetidiini, levofloksasiini, sinkkisulfaatti, sinkkiglukonaatti.
  - Luokittelemattomat: mm. lansopratsoli, omepratsoli, pantopratsoli, famotidiini, metformiini, morfiini, vankomysiini, prednisoni, simvastatiini, asetyylisalisyylihappo, dolasetroni ja granisetroni.
- Valmisteyhteenvedon varoitus- ja vasta-aihetietoja ei ollut saatavilla; ne tulee tarkistaa Fimean valmisteyhteenvedosta.

---

## Muut ennustetut käyttöaiheet (lyhyesti)

| Käyttöaihe | Pistemäärä | Näytön taso | Päätös |
|------|------|------|------|
| Naisen rintasyöpä | 0,9967 | L5 | Research Question (suuriannoshoidoilla ei ole selvää eloonjäämishyötyä tavanomaiseen hoitoon verrattuna) |
| Peräsuolen, paksusuolen, sappirakon, kohdunkaulan ja kohdun limaa tuottavat adenokarsinoomat | 99,25–0,9938 | L5 | Hold |

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold**

**Perustelut:**
- Korkea ennustepistemäärä ja yksi suoraan itusolukasvaimia koskeva vaiheen 2 tutkimus tekevät suunnasta tutkimisen arvoisen, mutta melfalaani on tutkimuksissa vain osa yhdistelmähoitoa, eikä sen oma osuus ole erotettavissa. Kirjallisuusnäyttö on lähes olematonta.

<!-- review:begin fi-lic-20261106-melphalan-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kirjallisuusnäyttö on lähes olematonta, ja Suomessa ainoa myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-melphalan-1 -->

**Eteenpäin siirtyminen edellyttää:**
- NCT00936936-tutkimuksen tulosten ja melfalaanin osuuden arviointia
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkimista Fimealta (estää nykyisellään turvallisuusseulonnan)
- Vaikutusmekanismitietojen täydentämistä DrugBankista
- Turvallisuuden seurantasuunnitelmaa luuydinsuppression, munuaisten ja keuhkojen riskeille

<!-- review:begin fi-lic-20261106-melphalan-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Vaikutusmekanismitietojen täydentämistä DrugBankista / Selvitystä melfalaanivalmisteen saatavuudesta Suomessa myyntiluvan peruutuksen jälkeen” Poistettu: väite oli ristiriidassa myyntilupatietojen kanssa (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-melphalan-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”ja Suomessa ainoa myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Selvitystä melfalaanivalmisteen saatavuudesta Suomessa myyntiluvan peruutuksen jälkeen” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Phelinun (EMEA/H/C/005173 (peruutettu)) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c) |
| 2026-12-25 | Phelinun-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Phelinun — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/phelinun-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

