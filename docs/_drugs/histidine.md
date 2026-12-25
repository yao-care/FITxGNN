---
layout: default
title: Histidine
parent: Pelkkä mallin ennuste (L5)
nav_order: 214
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Histidine: ennustettu uusi käyttöaihe Gastropareesi (näytön taso L5). Keskitetyt EU-myyntiluvat (EMA): 1 (voimassa: 1)"
monitor_inn: "histidine"
predicted_indications: ["gastroparesis (disease)", "sclerosing cholangitis"]
---

# Histidine
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **2** kpl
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

## Histidiini: Vaahterasiirappitaudista mahalaukun vajaatoimintaan (gastropareesi)
{: .text-alpha }

## Yhden lauseen yhteenveto

Histidiini on aminohappo, jonka valmiste (Maapliv) oli alun perin tarkoitettu vaahterasiirappitaudin (MSUD) hoitoon. TxGNN-malli ennustaa sen voivan tehota **gastropareesiin**, mutta ennusteelle ei ole tällä hetkellä **yhtään kliinistä tutkimusta eikä julkaisua**. Toiseksi sijoittuneelle ennusteelle (sklerosoiva kolangiitti) löytyy 8 julkaisua, mutta ne viittaavat pikemminkin siihen, että histidiinistä muodostuva histamiini voi pahentaa tautia.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Ei kirjattu paikallisiin tietoihin |
| Ennustettu uusi käyttöaihe | Gastropareesi |
| TxGNN-ennusteen pistemäärä | 0,9955 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

<!-- review:begin fi-lic-20261201y-histidine-1 -->

> **Tarkistuskorjaus (2026-12-01)**: Alun perin tässä luki: ”Alkuperäinen käyttöaihe / Vaahterasiirappitauti (Maple Syrup Urine Disease)” Aiempi teksti oli monikomponenttivalmisteen (Maapliv) käyttöaihe, ja Histidine on siinä vain yksi aineosa; paikallisissa tiedoissa ei ole tämän aineen omaa valmistetta, jolla olisi käyttöaiheteksti. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261201y-histidine-1 -->

---

## Miksi ennuste voisi olla perusteltu?

Histidiinin täsmällisestä vaikutusmekanismista ei ole tällä hetkellä saatavilla tietoa. Tiedossa on, että histidiini on aminohappo ja histamiinin esiaste: L-histidiinidekarboksylaasi (HDC) muuttaa sen histamiiniksi. Alkuperäisessä käyttöaiheessa, vaahterasiirappitaudissa, valmiste liittyy aminohappoaineenvaihdunnan häiriön hoitoon.

Gastropareesin osalta tähän raporttiin koottu aineisto ei tue mitään mekanistista yhteyttä histidiinin (tai histamiinin) ja mahalaukun motiliteetin välillä. Korkea pistemäärä on pelkkä laskennallinen ennuste, eikä alkuperäisen ja uuden käyttöaiheen samankaltaisuutta ole arvioitu.

Toinen ennuste, sklerosoiva kolangiitti (PSC), saa tukea vain epäsuorasti ja väärästä suunnasta. Hiirimalleissa (Mdr2-/-) syöttösolujen vapauttama histamiini lisää sappitiehyiden proliferaatiota ja fibroosia H1/H2-reseptorien kautta. Histamiinin vapautumisen estäminen, H1/H2-reseptorien salpaus tai HDC:n poisto vähensi sappitiehyiden vauriota ja fibroosia. Lisähistidiini voisi siksi todennäköisemmin pahentaa kuin parantaa tautia.

---

## Kliiniset tutkimukset

Gastropareesiin: tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

Sklerosoivaan kolangiittiin: tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Gastropareesiin ei ole tällä hetkellä aiheeseen liittyvää kirjallisuutta. Alla on sklerosoivan kolangiitin (toiseksi sijoittunut ennuste) kirjallisuus.

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [29601088](https://pubmed.ncbi.nlm.nih.gov/29601088/) | 2018 | Prekliininen | Hepatology | H1/H2-histamiinireseptorien salpaus vähensi vaurioita ja fibroosia Mdr2-/- hiirillä sekä ihmisen kolangiokarsinooman kasvaimen muodostumista |
| [27351144](https://pubmed.ncbi.nlm.nih.gov/27351144/) | 2016 | Prekliininen | Hepatology | Syöttösolujen histamiinin eritymisen esto vähensi sappitiehyiden proliferaatiota ja fibroosia PSC-hiirimallissa |
| [32054995](https://pubmed.ncbi.nlm.nih.gov/32054995/) | 2020 | Prekliininen | Laboratory Investigation | HDC/histamiinisignaloinnin puuttuminen lievensi sappitiehyiden vauriota ja maksafibroosia hiirillä |
| [35799467](https://pubmed.ncbi.nlm.nih.gov/35799467/) | 2022 | Prekliininen | Hepatology Communications | Syöttösolut kohdistuvat suuriin kolangiosyytteihin H2-reseptorivälitteisen cAMP/pERK1/2-signaloinnin kautta |
| [30325540](https://pubmed.ncbi.nlm.nih.gov/30325540/) | 2019 | Kohorttitutkimus | Hepatology | Seerumin metaboliitit diagnostisina biomarkkereina kolangiokarsinoomassa, maksasolusyövässä ja PSC:ssä; ei osoita histidiinin hoitohyötyä |
| [8020893](https://pubmed.ncbi.nlm.nih.gov/8020893/) | 1994 | Katsaus | Hepatology | Autoimmuunin maksasairauden molekyyligenetiikka |
| [23928409](https://pubmed.ncbi.nlm.nih.gov/23928409/) | 2013 | Kohorttitutkimus | Journal of Hepatology | Siirteen säilytysliuoksen mikroRNA-profiilit ennustavat iskeemisiä sappitiehyiden vaurioita maksansiirron jälkeen |
| [19691661](https://pubmed.ncbi.nlm.nih.gov/19691661/) | 2010 | Retrospektiivinen kohorttitutkimus | Transplant International | Iskeemisten sappitiehyiden vaurioiden ilmaantuvuus ja riskitekijät maksansiirron jälkeen |

---

## Tiedot Suomen markkinoilta

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/005557 | Maapliv | glycine,L-alanine,L-arginine,L-aspartic acid,L-cysteine hydrochloride monohydrate,L-histi… | Maple Syrup Urine Disease | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-histidine-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Maapliv-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/005557), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Maapliv on tarkoitettu synnynnäisen vaahterasiirappitaudin hoitoon, kun potilaalla on taudin äkillinen epätasapainotila ja kun potilaalle ei voida antaa oraalisesti ja enteraalisesti haaraketjuisia aminohappoja sisältämätöntä valmistetta.

Lähde: [Maapliv — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/maapliv-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/005557; valmistetiedot päivitetty 30/09/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-histidine-1 -->

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoitus- ja vasta-aihetietoja ei ole saatavilla. Tutustu valmisteyhteenvetoon turvallisuustietojen osalta.

Tietämysgraafista (TxGNN/PrimeKG) on johdettu seuraavat mahdolliset vasta-aihetta tai erityistä varovaisuutta indikoivat sairaudet. Ne eivät perustu myyntiluvan tekstiin:

- **Munuaiset ja virtsatiet**: munuaissairaus, krooninen munuaisten vajaatoiminta, loppuvaiheen munuaisten vajaatoiminta, nefrokalsinoosi, munuaiskivitauti, akuutti virtsahapponefropatia, märkäinen virtsanjohdin
- **Kalsium- ja fosfaattiaineenvaihdunta**: hyperkalsemia, maligniteetin humoraalinen hyperkalsemia, sarkoidoosi, fosforiaineenvaihdunnan häiriö
- **Sydän ja verenkierto**: sydänsairaus, sydän- ja verisuonisairaus, kammiovärinä, digitalismyrkytys
- **Aminohappoaineenvaihdunta**: fenyyliketonuria, fenyylialaniiniaineenvaihdunnan häiriö

Lääkkeiden yhteisvaikutuksia ei löytynyt kyselyssä.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Gastropareesiennusteella on korkea laskennallinen pistemäärä, mutta ei kliinisiä tutkimuksia, ei kirjallisuutta eikä mekanistista perustetta (L5). Sklerosoivan kolangiitin prekliininen näyttö (L4) puhuu histidiinin hyödyllisyyttä vastaan, koska histamiinireitin esto lievensi tautia.

<!-- review:begin fi-lic-20261106-histidine-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Sklerosoivan kolangiitin prekliininen näyttö (L4) puhuu histidiinin hyödyllisyyttä vastaan, koska histamiinireitin esto lievensi tautia. Lisäksi Suomessa ainoa myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-histidine-1 -->

**Jatkotoimiin tarvitaan:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden selvitys (Fimean sivusto), jotta turvallisuusseulonta on mahdollinen
- Vaikutusmekanismin tiedot (esim. DrugBank)
- Mekanistinen selvitys histidiinin tai histamiinin yhteydestä mahalaukun motiliteettiin
- Prekliininen arviointi siitä, pahentaako histidiinin lisäys histamiinivälitteistä sappitiehyiden vauriota
- Antoreittien yhteensopivuuden ja alkuperäisen sekä uuden käyttöaiheen samankaltaisuuden arviointi
- Kidesairauksien, munuaisten vajaatoiminnan ja fenyylialaniiniaineenvaihdunnan häiriöiden huomioiminen turvallisuusarvioinnissa

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen.

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi Suomessa ainoa myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Maapliv (EMEA/H/C/005557) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | Alkuperäinen käyttöaihe: «Vaahterasiirappitauti (Maple Syrup Urine» → «Ei kirjattu paikallisiin tietoihin» | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | description: «Vaahterasiirappitauti (Maple Syrup Urine» → «Ei kirjattu paikallisiin tietoihin» | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Maapliv-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Maapliv — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/maapliv-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

