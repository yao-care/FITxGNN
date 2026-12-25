---
layout: default
title: Epinephrine
parent: Pelkkä mallin ennuste (L5)
nav_order: 169
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Epinephrine: ennustettu uusi käyttöaihe Obstruktiivinen keuhkosairaus (näytön taso L5). Alkuperäinen käyttöaihe: Anafylaksia"
monitor_inn: "EPINEPHRINE"
predicted_indications: ["obstructive lung disease", "Rienhoff syndrome", "respiratory malformation"]
---

# Epinephrine
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **3** kpl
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

## Epinefriini: Obstruktiivinen keuhkosairaus
{: .text-alpha }

## Yhden virkkeen yhteenveto

Epinefriini on adrenerginen agonisti, jota on alun perin käytetty anafylaksian hoitoon.
TxGNN-malli ennustaa sen voivan tehota **obstruktiiviseen keuhkosairauteen** (astma, keuhkoahtaumatauti ja bronkioliitti),
ja tätä suuntaa tukee tällä hetkellä **15 kliinistä tutkimusta** ja **20 julkaisua**.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Anafylaksia |
| Ennustettu uusi käyttöaihe | Obstruktiivinen keuhkosairaus |
| TxGNN-ennusteen pistemäärä | 0,9971 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Proceed with Guardrails (eteneminen suojatoimin) |

---

## Miksi ennuste on perusteltu?

Epinefriini on epäselektiivinen adrenerginen agonisti. Beta-2-reseptorien aktivoituminen rentouttaa keuhkoputkien sileää lihaksistoa ja laajentaa keuhkoputkia. Alfa-1-reseptorien aktivoituminen supistaa verisuonia ja vähentää limakalvojen turvotusta. Tämä sopii suoraan palautuvaan hengitysteiden ahtautumiseen (astma) ja pienten hengitysteiden tulehdukselliseen ahtautumiseen (bronkioliitti).

Alkuperäinen käyttöaihe, anafylaksia, ja ennustettu käyttöaihe jakavat saman farmakologisen perustan: molemmissa hoidon tavoitteena on keuhkoputkien laajentaminen ja hengitysteiden turvotuksen vähentäminen. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Epinephrine (epävirallinen käännös): ”Adrenaliini vaikuttaa sekä alfa- että beeta-adrenergisiin reseptoreihin. Vaikuttamalla alfa-adrenergisiin reseptoreihin adrenaliini vähentää anafylaksian aikana ilmenevää vasodilataatiota ja verisuonten lisääntynyttä läpäisevyyttä, jotka voivat johtaa suonensisäisen nestetilavuuden menetykseen ja hypotensioon.” Englanninkielinen alkuteksti: "Epinephrine acts on both alpha and beta-adrenergic receptors. Through its action on alpha-adrenergic receptors, epinephrine lessens the vasodilation and increased vascular permeability that occurs during anaphylaxis, which can lead to loss of intravascular fluid volume and hypotension." ([DailyMed: Auvi-Q (epinephrine) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f40988b-8365-4f7b-84d1-b88e053725cf), versio 2026-09-18; haettu 2026-11-19).

Systeemisen adrenergisen vaikutuksen sydän- ja verisuonihaittoja (takykardia, verenpaineen nousu) on seurattava, erityisesti potilailla, joilla on keuhkoahtaumatauti ja sydänsairauksia.

---

## Kliininen tutkimusnäyttö

| Tutkimusnumero | Vaihe | Tila | Osallistujia | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT01357642](https://clinicaltrials.gov/study/NCT01357642) | Vaihe 3 | Päättynyt | 373 | Epinefriini-inhalaatioaerosolin (HFA-MDI) teho ja turvallisuus astmassa vs. lume ja Primatene Mist |
| [NCT01476904](https://clinicaltrials.gov/study/NCT01476904) | Vaihe 3 | Päättynyt | 208 | 3 kuukauden kaksoissokkoutettu turvallisuuslaajennus astmapotilailla |
| [NCT01460511](https://clinicaltrials.gov/study/NCT01460511) | Vaihe 3 | Päättynyt | 70 | E004-inhalaatioaerosolin teho ja turvallisuus lasten astmassa (4 viikkoa) |
| [NCT01737905](https://clinicaltrials.gov/study/NCT01737905) | Vaihe 3 | Päättynyt | 28 | Kerta-annos E004:ää 4–11-vuotiailla astmalapsilla, satunnaistettu ristikkäisasetelma |
| [NCT01705964](https://clinicaltrials.gov/study/NCT01705964) | Vaihe 4 | Päättynyt | 49 | Lihaksensisäinen epinefriini lisähoitona lasten vaikeassa astman pahenemisvaiheessa |
| [NCT01834820](https://clinicaltrials.gov/study/NCT01834820) | Vaihe 4 | Päättynyt | 120 | Epinefriini, deksametasoni ja hypertoninen keittosuola lasten bronkioliitissa (yhdistelmähoito) |
| [NCT00817466](https://clinicaltrials.gov/study/NCT00817466) | Vaihe 4 | Tuntematon | 500 | Optimaalinen inhalaatiohoito alle 12 kk:n ikäisten bronkioliitissa |
| [NCT04207840](https://clinicaltrials.gov/study/NCT04207840) | Vaihe 4 | Päättynyt | 28 | Primatene Mistin systeeminen altistus verrattuna lihaksensisäiseen epinefriiniin terveillä |
| [NCT01255709](https://clinicaltrials.gov/study/NCT01255709) | Vaihe 2 | Päättynyt | 24 | Epinefriini-inhalaatioaerosolin farmakokinetiikka terveillä vapaaehtoisilla |
| [NCT00114478](https://clinicaltrials.gov/study/NCT00114478) | Ei määritelty | Tuntematon | 600 | Epinefriinin ja albuterolin vertailu bronkioliitissa |

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|---------|-----|------|------|---------|
| [33893229](https://pubmed.ncbi.nlm.nih.gov/33893229/) | 2021 | Verkostometa-analyysi | Pediatrics | Bronkioliitin hoitojen vertaileva teho akuuttihoidossa |
| [35093318](https://pubmed.ncbi.nlm.nih.gov/35093318/) | 2022 | RCT | The Journal of Pediatrics | Kortikosteroidien ja inhaloidun epinefriinin yhdistelmä lasten teho-osastolla bronkioliitissa |
| [21678340](https://pubmed.ncbi.nlm.nih.gov/21678340/) | 2011 | Systemaattinen katsaus (Cochrane) | Cochrane Database Syst Rev | Epinefriini bronkioliitissa |
| [14974006](https://pubmed.ncbi.nlm.nih.gov/14974006/) | 2004 | Systemaattinen katsaus (Cochrane) | Cochrane Database Syst Rev | Bronkodilataattorit tuottavat lievän lyhytaikaisen hyödyn lievässä tai keskivaikeassa bronkioliitissa |
| [22389988](https://pubmed.ncbi.nlm.nih.gov/22389988/) | 2011 | Satunnaistettu tutkimus | Turk J Pediatr | Nebulisoidun epinefriinin ja salbutamolin vertailu akuutissa bronkioliitissa päivystyksessä (75 potilasta) |
| [40378135](https://pubmed.ncbi.nlm.nih.gov/40378135/) | 2025 | Bayesilainen analyysi | PLoS One | Epinefriinin ja deksametasonin vaikutus bronkioliitin sairaalahoitoon (CanBEST-aineisto) |
| [35953216](https://pubmed.ncbi.nlm.nih.gov/35953216/) | 2022 | Katsaus | Emerg Med Clin North Am | Astman ja keuhkoahtaumataudin pahenemisvaiheiden arviointi ja hoito päivystyksessä |
| [30488718](https://pubmed.ncbi.nlm.nih.gov/30488718/) | 2019 | Katsaus | Expert Rev Respir Med | Rasemisen epinefriinin, kortikosteroidien, hypertonisen keittosuolan ja high-flow-hapen rooli bronkioliitissa |
| [23393929](https://pubmed.ncbi.nlm.nih.gov/23393929/) | 2012 | Katsaus | Duodecim | Bronkioliitti Suomessa; rasemista epinefriiniä tarvittaessa inhalaationa |
| [20876171](https://pubmed.ncbi.nlm.nih.gov/20876171/) | 2010 | Kustannusvaikuttavuusanalyysi | Pediatrics | Epinefriinin ja deksametasonin kustannusvaikuttavuus bronkioliitissa |

---

## Tiedot Suomen markkinoilta

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/006139 | Eurneffy | epinephrine | Anaphylaxis | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-epinephrine-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Eurneffy-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/006139), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> EURneffy on tarkoitettu hyönteisen pistosten tai puremien, ruoka-aineiden, lääkevalmisteiden ja muiden allergeenien aiheuttamien allergisten reaktioiden (anafylaksian) sekä idiopaattisen anafylaksian tai rasitusanafylaksian ensihoitoon. Hoito on tarkoitettu aikuisille ja vähintään 4- vuotiaille lapsille, joiden paino on vähintään 15 kg.

Lähde: [Eurneffy — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/eurneffy-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/006139; valmistetiedot päivitetty 10/11/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-epinephrine-1 -->

## Turvallisuushuomiot

- **Mahdolliset vasta-aiheet (tietämysgraafista, ei valmisteyhteenvedosta):** Tietämysgraafi liittää epinefriiniin mm. seuraavat sairaudet: hypertensio, sepelvaltimotauti, sydäninfarkti, eteisvärinä, sydämen johtumishäiriöt, sydänsairaudet, kilpirauhasen liikatoiminta, diabetes ja diabeettinen ketoasidoosi, ahdaskulmaglaukooma, epilepsia, munuaisten ja maksan sairaudet, myasthenia gravis sekä hengitysvajaus.
- **Lääkeyhteisvaikutukset:** Yhteisvaikutuksia löytyi yhteensä 100. Vakavia (Major) ovat mm. amitriptyliini ja amoksapiini. Kohtalaisia (Moderate) ovat mm. beetasalpaajat (asebutololi, atenololi, betaksololi), beeta-2-agonistit (formoteroli, salbutamoli, arformoteroli), metyylifenidaatti, amfetamiini, atomoksetiini, aripipratsoli, amisulpridi sekä diabeteslääkkeet (akarboosi, alogliptiini, albiglutidi).

Valmisteyhteenvedon varoituksia ja vasta-aiheita ei ole saatavilla, joten ne on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Proceed with Guardrails (eteneminen suojatoimin)**

**Perustelut:**
- Useat päättyneet vaiheen 3 tutkimukset tukevat inhaloidun epinefriinin tehoa ja turvallisuutta astmassa, ja bronkioliitista on satunnaistettuja tutkimuksia sekä Cochrane-katsauksia. Mekanismi sopii hyvin hengitysteiden ahtautumiseen. Bronkioliitissa näyttö on kuitenkin ristiriitaista ja osin yhdistelmähoitoihin perustuvaa, ja sydän- ja verisuoniriskit vaativat rajauksia.

<!-- review:begin fi-lic-20261106-epinephrine-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Bronkioliitissa näyttö on kuitenkin ristiriitaista ja osin yhdistelmähoitoihin perustuvaa, ja sydän- ja verisuoniriskit vaativat rajauksia. / Suomessa ainoa myyntilupa on peruutettu, joten valmistetta ei tällä hetkellä ole markkinoilla.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-epinephrine-1 -->

**Eteneminen edellyttää seuraavaa:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkiminen Fimean sivuilta (estävä tietoaukko turvallisuusseulonnalle).
- Yksityiskohtaisten vaikutusmekanismitietojen täydentäminen DrugBankista.
- Annostelureitin ja lääkemuodon arviointi (inhalaatio vs. lihaksensisäinen) sekä myyntiluvan tilanteen selvittäminen.
- Sydän- ja verisuoniturvallisuuden seurantasuunnitelma erityisesti keuhkoahtaumatautia sairastaville ja sydänsairaille potilaille.

---

*Muut ennustetut käyttöaiheet:* ruokaperäinen rasitusanafylaksia (L4, tutkimuskysymys; käytännössä nykyisen anafylaksiaindikaation laajennus ilman erillisiä tutkimuksia), hengitysteiden epämuodostuma (L3, tutkimuskysymys; vaikutus oireenmukainen, yhteys epäsuora) ja Rienhoffin oireyhtymä (L5, Hold; ei tutkimus- tai kirjallisuusnäyttöä, pelkkä mallin ennuste).

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Suomessa ainoa myyntilupa on peruutettu, joten valmistetta ei tällä hetkellä ole markkinoilla” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Eurneffy (EMEA/H/C/006139) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Auvi-Q (epinephrine) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f40988b-8365-4f7b-84d1-b88e053725cf) |
| 2026-12-25 | Eurneffy-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Eurneffy — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/eurneffy-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

