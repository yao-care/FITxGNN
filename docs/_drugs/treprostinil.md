---
layout: default
title: Treprostinil
parent: Pelkkä mallin ennuste (L5)
nav_order: 455
drugbank_id: DB00374
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "Treprostinil"
predicted_indications: ["pulmonary arteriovenous malformation (disease)", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "malformation syndrome with odontal and/or periodontal component", "Ambras type hypertrichosis universalis congenita"]
description: "Treprostinil: ennustettu uusi käyttöaihe Pulmonary arteriovenous malformation (disease) (näytön taso L5). Alkuperäinen käyttöaihe: Hypertension, Pulmonary"
---

# Treprostinil
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **5** kpl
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

## Treprostinil: Pulmonary arteriovenous malformation (disease)
{: .text-alpha }

## Yhden lauseen yhteenveto

Treprostiniili on prostasykliinin synteettinen analogi, jota on alun perin käytetty keuhkoverenpainetaudin (pulmonaalihypertension) hoitoon.
TxGNN-malli ennustaa sen voivan tehota ennen kaikkea **sidekudossairauteen liittyvään keuhkovaltimoverenpainetautiin (CTD-PAH)**.
Tätä tukee tällä hetkellä **19 julkaisua** (mm. satunnaistettu lumekontrolloitu tutkimus ja järjestelmällinen katsaus), mutta rekisteröityjä kliinisiä tutkimuksia ei ole.

---

## Pikayhteenveto

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Hypertension, Pulmonary |
| Ennustettu uusi käyttöaihe | Pulmonary arteriovenous malformation (disease) |
| TxGNN-ennustepistemäärä | 0.9970 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Proceed with Guardrails (CTD-PAH); muut ennusteet Hold tai tutkimuskysymys |

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Treprostinil (epävirallinen käännös): ”Treprostiniili on prostasykliinianalogi. Treprostiniilin tärkeimmät farmakologiset vaikutukset ovat keuhkoverenkierron ja systeemisen valtimoverenkierron suonipohjien suora laajentaminen sekä verihiutaleiden aggregaation estäminen.” Englanninkielinen alkuteksti: "Treprostinil is a prostacyclin analogue. The major pharmacologic actions of treprostinil are direct vasodilation of pulmonary and systemic arterial vascular beds and inhibition of platelet aggregation." ([DailyMed: Tyvaso (treprostinil) prescribing information, United Therapeutics Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbc31ab1-a80f-4b50-a3b1-39910b0fb609), versio 2026-04-14; haettu 2026-11-20). Tunnetun tiedon perusteella treprostiniili on prostasykliinianalogi (IP-reseptorin agonisti), jonka teho keuhkoverenpainetaudissa on osoitettu. Farmakologiatietojen mukaan se sitoutuu myös EP1–EP4- ja DP1-reseptoreihin. Vaikutuksina ovat keuhkovaltimoiden laajeneminen, verihiutaleiden aggregaation esto ja keuhkoverisuonten sileälihassolujen proliferaation hillintä.

Sidekudossairauteen liittyvä PAH (esim. systeeminen skleroosi, lupus) on Ryhmän 1 PAH:n alaryhmä. Sen patologia, eli keuhkovaltimoiden uudelleenmuovautuminen ja verisuonten ahtautuminen, on sama kuin hyväksytyssä käyttöaiheessa. Mekanismi on siksi suoraan sovellettavissa, ja kyse on pikemminkin hyväksytyn väestön alaryhmästä kuin täysin uudesta sairaudesta.

Muut ennusteet ovat heikommin perusteltuja. Keuhkojen valtimo-laskimomuodostumat ovat rakenteellisia oikovirtauksia, joita verisuonia laajentava lääke ei korjaa, ja se voisi jopa pahentaa oikovirtausta tai hypoksemiaa.

---

## Kliininen tutkimusnäyttö

Toistaiseksi ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Näyttö koskee ensisijaisesti CTD-PAH:ta (sijoitus 6). Tutkimustyypit on pääosin päätelty otsikoista, ja ne tulee vahvistaa.

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [11897647](https://pubmed.ncbi.nlm.nih.gov/11897647/) | 2002 | Kaksoissokkoutettu, satunnaistettu, lumekontrolloitu tutkimus | Am J Respir Crit Care Med | Jatkuva ihonalainen treprostiniili-infuusio PAH-potilailla 12 viikon ajan |
| [15302727](https://pubmed.ncbi.nlm.nih.gov/15302727/) | 2004 | Kohortti / alaryhmäanalyysi | Chest | Ihonalaisen treprostiniilin teho ja turvallisuus sidekudossairauteen liittyvässä PAH:ssa |
| [38378970](https://pubmed.ncbi.nlm.nih.gov/38378970/) | 2024 | Järjestelmällinen katsaus ja meta-analyysi | Intern Emerg Med | CTD-PAH:n hoito; näyttö perustuu pääosin RCT-tutkimusten alaryhmä- ja jälkikäteisanalyyseihin |
| [22291467](https://pubmed.ncbi.nlm.nih.gov/22291467/) | 2012 | Katsaus | Drug Des Devel Ther | Inhaloitavan treprostiniilin terapeuttinen katsaus |
| [22621693](https://pubmed.ncbi.nlm.nih.gov/22621693/) | 2012 | Katsaus | Drugs | PAH:n hoito sidekudossairauksissa |
| [37765060](https://pubmed.ncbi.nlm.nih.gov/37765060/) | 2023 | Katsaus | Pharmaceuticals (Basel) | Uusimmat edistysaskeleet CTD-PAH:n hoidossa |
| [34462153](https://pubmed.ncbi.nlm.nih.gov/34462153/) | 2021 | Monikeskus-retrospektiivinen tutkimus | Rev Med Interne | Prostanoideilla hoidettujen CTD-PAH-potilaiden ominaisuudet ja hoitotulokset |
| [41201625](https://pubmed.ncbi.nlm.nih.gov/41201625/) | 2026 | Rekisteritutkimus | J Heart Lung Transplant | Parenteraalisten prostasykliinianalogien lisähoito COMPERA-rekisterissä (mukana CTD-PAH ja CHD-PAH) |

Muiden ennusteiden näyttö:
- **PAH ja synnynnäinen sydänsairaus (sijoitus 2, L3):** Ihonalainen treprostiniili CHD-PAH:ssa ([29436381](https://pubmed.ncbi.nlm.nih.gov/29436381/), 2018, kohortti) ja pitkäaikainen jatkuva prostasykliinihoito aikuisilla ([23890862](https://pubmed.ncbi.nlm.nih.gov/23890862/), 2013, kohortti, 8 potilasta). Huolena on teoreettinen oikea–vasen-oikovirtauksen paheneminen.
- **PAH ja HIV (sijoitus 5, L4):** Vain yleiskatsauksia ([14720012](https://pubmed.ncbi.nlm.nih.gov/14720012/), [18473715](https://pubmed.ncbi.nlm.nih.gov/18473715/), [18260882](https://pubmed.ncbi.nlm.nih.gov/18260882/)); HIV-spesifistä kliinistä aineistoa ei ole.
- Sijoitukset 1, 3, 4 ja 7–10: ei kirjallisuutta.

<!-- review:begin fi-lic-20261106-treprostinil-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Valmisteella on tällä hetkellä vain peruutettu myyntilupa, joten voimassa olevaa valmistetta ei ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-treprostinil-1 -->

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/005207 | Trepulmix | treprostinil sodium | Hypertension, Pulmonary | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-treprostinil-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Trepulmix-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/005207), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Trepulmix on tarkoitettu fyysisen suorituskyvyn parantamiseen aikuisille potilaille, joiden WHO- toimintakykyluokka on III tai IV ja joilla on
> − krooninen tromboembolinen keuhkoverenpainetauti (KTEPH), jota ei voi leikata tai

Lähde: [Trepulmix — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/trepulmix-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/005207; valmistetiedot päivitetty 31/07/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-treprostinil-1 -->

## Turvallisuusnäkökohdat

- **Vasta-aiheet (tietograafin perusteella, ei valmisteyhteenvedosta):** Tietograafi (PrimeKG) liittää treprostiniiliin vasta-aihesuhteita seuraaviin sairauksiin: munuaissairaus, märkäinen virtsanjohdin (pyoureter), maksasairaus, sappirakon sairaus, hypotensio, veren hyytymishäiriöt, keuhkosairaus ja harvinainen keuhkosairaus. Nämä eivät ole lääkevalmisteen virallista tekstiä, ja ne tulee tarkistaa valmisteyhteenvedosta.
- **Yhteisvaikutukset ja farmakologia:** Treprostiniili sitoutuu prostanoidireseptoreihin (IP, DP1, EP1–EP4). Lääkeyhteisvaikutuksista ei ole saatavilla luokiteltuja tietoja.
- **Hoitoon liittyvät riskit:** Ihonalaisessa annossa tyypillisiä ovat infuusiokohdan kipu ja infuusioon liittyvät riskit. CHD-PAH:ssa on seurattava oikovirtauksen pahenemista.

Muuten turvallisuustiedoista on tutustuttava valmisteyhteenvetoon.

---

## Johtopäätös ja jatkotoimet

**Päätös: Proceed with Guardrails (CTD-PAH); muut ennusteet Hold / tutkimuskysymys**

**Perustelut:**
- CTD-PAH kuuluu jo hyväksytyn PAH-väestön piiriin, ja mekanismi on sama. Näyttöä on satunnaistetusta lumekontrolloidusta tutkimuksesta, alaryhmäanalyyseistä ja järjestelmällisestä katsauksesta (L3). Rekisteröityjä kliinisiä tutkimuksia tai kahta valmistunutta Phase 3 -tutkimusta ei kuitenkaan ole tässä aineistossa, joten L1–L2 ei täyty.
- CHD-PAH ja HIV-PAH ovat tutkimuskysymyksiä (vain havainnollista tai epäsuoraa näyttöä). Keuhkojen valtimo-laskimomuodostuma ja hiuksiin tai kehitykseen liittyvät ennusteet ovat Hold-tasolla, koska mekanistinen perustelu puuttuu tai on heikko.

**Jatkoon tarvitaan:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankinta Fimeasta (kriittinen tietoaukko, estää turvallisuusseulonnan).
- Vaikutusmekanismin (MOA) täydentäminen DrugBankista.
- Tutkimusasetelmien vahvistus (tyypit on päätelty otsikoista) ja CTD-alaryhmien koon arviointi.
- Suomen myyntilupatilanteen selvitys.
- Turvallisuusseurantasuunnitelma erityisryhmille, erityisesti CHD-PAH:n oikovirtausriski.

<!-- review:begin fi-lic-20261106-treprostinil-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Suomen myyntilupatilanteen selvitys, koska ainoa lupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-treprostinil-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Valmisteella on tällä hetkellä vain peruutettu myyntilupa, joten voimassa olevaa valmistetta ei ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”koska ainoa lupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Trepulmix (EMEA/H/C/005207) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-20 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Tyvaso (treprostinil) prescribing information, United Therapeutics Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbc31ab1-a80f-4b50-a3b1-39910b0fb609) |
| 2026-12-25 | Trepulmix-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Trepulmix — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/trepulmix-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

