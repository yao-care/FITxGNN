---
layout: default
title: Bupivacaine
parent: Pelkkä mallin ennuste (L5)
nav_order: 88
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "BUPIVACAINE"
predicted_indications: ["acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "amyopathic dermatomyositis"]
description: "Bupivacaine: ennustettu uusi käyttöaihe Krooninen atrofinen akrodermatiitti (acrodermatitis chronica atrophicans) (näytön taso L5). Alkuperäinen käyttöaihe: Acute Pain"
---

# Bupivacaine
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **4** kpl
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

## Bupivacaine: Krooninen atrofinen akrodermatiitti (acrodermatitis chronica atrophicans)
{: .text-alpha }

## Yhden lauseen yhteenveto

Bupivakaiini on pitkävaikutteinen amidityyppinen paikallispuudute, jota on käytetty akuutin kivun hoitoon.
TxGNN-malli ennustaa sen voivan olla tehokas **kroonisessa atrofisessa akrodermatiitissa (acrodermatitis chronica atrophicans)**,
mutta tälle suunnalle ei ole toistaiseksi **yhtään kliinistä tutkimusta eikä julkaisua**. Ennuste perustuu pelkästään mallin laskentaan.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Acute Pain |
| Ennustettu uusi käyttöaihe | Krooninen atrofinen akrodermatiitti (acrodermatitis chronica atrophicans) |
| TxGNN-ennustepisteet | 0.9923 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odotetaan) |

---

## Miksi ennuste on (tai ei ole) perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Bupivacaine (epävirallinen käännös): ”Paikallispuudutteet estävät hermoimpulssien syntymisen ja johtumisen oletettavasti nostamalla hermon sähköisen ärsytyksen kynnystä, hidastamalla hermoimpulssin etenemistä ja vähentämällä aktiopotentiaalin nousunopeutta. Yleisesti puudutuksen eteneminen riippuu vaikutuksen kohteena olevien hermosäikeiden läpimitasta, myelinisaatiosta ja johtumisnopeudesta.” Englanninkielinen alkuteksti: "Local anesthetics block the generation and the conduction of nerve impulses presumably by increasing the threshold for electrical excitation in the nerve, by slowing the propagation of the nerve impulse, and by reducing the rate of rise of the action potential. In general, the progression of anesthesia is related to the diameter, myelination, and conduction velocity of affected nerve fibers." ([DailyMed: Exparel (bupivacaine) prescribing information, Pacira Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bb5a9e59-0f51-11df-8a39-0800200c9a66), versio 2026-11-09; haettu 2026-11-20). Tiedossa on, että bupivakaiini on pitkävaikutteinen amidityyppinen paikallispuudute, joka salpaa jänniteherkkiä natriumkanavia. Sen teho akuutin kivun hoidossa on osoitettu.

Krooninen atrofinen akrodermatiitti on Borrelia-infektion myöhäisvaiheen ihomuutos, jota hoidetaan antibiooteilla. Natriumkanavasalpauksen ja taudin välillä ei ole selvää mekanistista yhteyttä. Ainoa mahdollinen yhteys olisi neuropaattisen kivun oireenmukainen lievitys, mikä on spekulatiivista. Korkea pistemäärä on siis todennäköisesti verkkopohjaisen ennusteen tulos, ei osoitus todellisesta vaikutuksesta.

Muut ennustetut käyttöaiheet ovat samankaltaisia heikosti perusteltuja:

| Sija | Ennustettu käyttöaihe | TxGNN-pisteet | Huomio |
|------|------|------|------|
| 2 | Vastasyntyneen dermatomyosiitti | 0.9915 | Bupivakaiinin tunnettu myotoksisuus on turvallisuushuoli tulehduksellisessa lihassairaudessa; vastasyntyneillä annostelussa tarvitaan lisävarovaisuutta |
| 3 | Lapsuuden sidekudossairauteen liittyvä sekundaarinen interstitiaalinen keuhkosairaus | 0.9911 | Ei tunnettua anti-fibroottista tai immuunivastetta muokkaavaa vaikutusta |
| 4 | Amyopaattinen dermatomyosiitti | 0.9903 | Ryhmittyy muiden dermatomyosiitti- ja keuhkosairausennusteiden kanssa, mikä viittaa verkkorakenteesta johtuvaan artefaktaan |

---

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Tällä hetkellä ei ole saatavilla aiheeseen liittyvää kirjallisuutta.

<!-- review:begin fi-lic-20261106-bupivacaine-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Tämä myyntilupa on tilassa peruutettu, joten voimassa olevia myyntilupia ei ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-bupivacaine-1 -->

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004586 | Exparel liposomal | bupivacaine | Acute Pain | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-bupivacaine-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Exparel liposomal-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004586), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> EXPAREL liposomal on tarkoitettu (ks. kohta 5.1):
> • hartiapunoksen tai femoralishermon johtopuudutuksena kirurgisen toimenpiteen jälkeisen kivun hoitoon aikuisille
> • aluepuudutuksena kirurgisen toimenpiteen jälkeiseen, pienistä tai keskisuurista leikkuuhaavoista aiheutuvan somaattisen kivun hoitoon aikuisille ja vähintään 6-vuotiaille lapsille.

Lähde: [Exparel liposomal — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/exparel-liposomal-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004586; valmistetiedot päivitetty 13/08/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-bupivacaine-1 -->

## Turvallisuusnäkökohdat

**Tietokannan kontraindikaatiot (tietämysgraafista, ei valmisteyhteenvedosta):**
TxGNN-tietämysgraafin mukaan bupivakaiinin ja seuraavien tilojen välillä on vasta-aiheisuuteen viittaava yhteys. Tiedot eivät perustu valmisteyhteenvedon tekstiin, joten ne on varmistettava virallisista lähteistä:
- Sydän- ja verisuonisairaudet: verenpainetauti, hypotensio, eteisvärinä, sepelvaltimotauti, sydäninfarkti, sepelvaltimotromboosi, äkillinen sydänpysähdys, sydämen johtumishäiriöt
- Maksa- ja munuaissairaudet: maksan vajaatoiminta, maksasairaus, munuaissairaus, sappirakkosairaus, märkävirtsanjohdin (pyoureter)
- Hengityselimet: keuhkoahtaumatauti (COPD), hengitysvajaus
- Umpieritys ja aineenvaihdunta: kilpirauhasen vajaatoiminta (myös synnynnäinen), myksedeema, diabetes, diabeettinen ketoasidoosi, kaliumin puutos
- Muut: epilepsia, tulehdukselliset suolistosairaudet, hyvänlaatuinen eturauhasen liikakasvu, ahdaskulmaglaukooma, hemoglobinopatia, päihteiden väärinkäyttö tai riippuvuus

**Lääkeyhteisvaikutukset:** Tietokannasta löytyi yhteensä 56 yhteisvaikutusta. Keskeisimmät:
- Moderaatit: aprepitantti, liposomaalinen morfiini
- Vaikeusaste tuntematon, esimerkkejä: pantopratsoli, omepratsoli, lansopratsoli, vankomysiini, atropiini, simvastatiini, prednisoni, deksametasoni, ondansetroni, metronidatsoli, naloksoni, metoklopramidi

Valmisteyhteenvedon varoitukset ja vasta-aiheet puuttuvat aineistosta, joten turvallisuustiedot on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odotetaan)**

**Perustelut:**
- Ennuste perustuu pelkästään TxGNN-mallin laskentaan (L5), eikä kliinisiä tutkimuksia tai julkaisuja ole. Mekanistinen yhteys natriumkanavasalpauksen ja Borrelia-infektion myöhäisoireiden välillä puuttuu.

<!-- review:begin fi-lic-20261106-bupivacaine-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Mekanistinen yhteys natriumkanavasalpauksen ja Borrelia-infektion myöhäisoireiden välillä puuttuu. Lisäksi Suomessa ainoa myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-bupivacaine-2 -->

**Eteneminen edellyttää seuraavaa:**
- Suomen lääkeviraston (Fimea) valmisteyhteenvedon varoitusten ja vasta-aiheiden hankinta ja läpikäynti (estää nykyisellään turvallisuusseulonnan)
- Vaikutusmekanismitietojen täydentäminen (esim. DrugBankista)
- Kirjallisuushaku prekliinisestä tai kliinisestä näytöstä, esimerkiksi neuropaattisen kivun lievityksestä kroonisessa atrofisessa akrodermatiitissa
- Annostelureitin ja lääkemuodon soveltuvuuden arviointi ennustetulle käyttöaiheelle
- Dermatomyosiittiin liittyvien ennusteiden osalta myotoksisuusriskin arviointi ennen jatkotarkastelua

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Tämä myyntilupa on tilassa peruutettu, joten voimassa olevia myyntilupia ei ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi Suomessa ainoa myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-20 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Exparel (bupivacaine) prescribing information, Pacira Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bb5a9e59-0f51-11df-8a39-0800200c9a66) |
| 2026-12-25 | Exparel liposomal-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Exparel liposomal — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/exparel-liposomal-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

