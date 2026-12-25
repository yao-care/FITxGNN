---
layout: default
title: Vismodegib
parent: Pelkkä mallin ennuste (L5)
nav_order: 472
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "VISMODEGIB"
predicted_indications: ["medulloblastoma with extensive nodularity", "xeroderma pigmentosum", "annular epidermolytic ichthyosis", "epidermolysis bullosa simplex with mottled pigmentation", "Brenner tumor", "cutaneous adenocystic carcinoma", "prostate leiomyoma", "benign neoplasm of sweat gland"]
description: "Vismodegib: ennustettu uusi käyttöaihe Medulloblastoma with extensive nodularity (näytön taso L5). Alkuperäinen käyttöaihe: Carcinoma, Basal Cell"
---

# Vismodegib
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

## Vismodegib: Medulloblastoma with extensive nodularity
{: .text-alpha }

## Yhden lauseen yhteenveto

Vismodegibi on suun kautta otettava Hedgehog-signalointireitin estäjä, jota on alun perin käytetty tyvisolusyövän (basaliooman) hoitoon. TxGNN-malli ennustaa sen voivan tehota **laajasti nodulaariseen medulloblastoomaan**. Tälle ennusteelle ei kuitenkaan löydy **yhtään kliinistä tutkimusta eikä julkaisua**, joten se perustuu vain mallin laskennalliseen pisteytykseen.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Carcinoma, Basal Cell |
| Ennustettu uusi käyttöaihe | Medulloblastoma with extensive nodularity |
| TxGNN-ennustepistemäärä | 0.9993 |
| Näytön taso | L5 (vain mallin ennuste) |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on järkevä?

Vismodegibi sitoutuu Smoothened-reseptoriin (SMO) ja estää Hedgehog-signalointireitin. Reitin poikkeava aktivoituminen on tyvisolusyövän keskeinen kasvunajuri. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Vismodegib (epävirallinen käännös): ”Vismodegibi on Hedgehog-signalointireitin estäjä. Vismodegibi sitoutuu Smoothened-proteiiniin ja estää sitä. Smoothened on Hedgehog-signaalinvälitykseen osallistuva transmembraaniproteiini.” Englanninkielinen alkuteksti: "Vismodegib is an inhibitor of the Hedgehog pathway. Vismodegib binds to and inhibits Smoothened, a transmembrane protein involved in Hedgehog signal transduction." ([DailyMed: Erivedge (vismodegib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eb368bb6-80e3-4df9-8a85-91df0a2ada6a), versio 2024-12-02; haettu 2026-11-20).

Medulloblastooman SHH-alaryhmä on Hedgehog-ohjautuva. Nodulaariset ja desmoplastiset variantit ovat rikastuneet SHH-aktivaatiolle, joten ennuste on mekanistisesti uskottava. Tyvisolusyövän ja medulloblastooman yhteinen tekijä on siis Hedgehog-reitin yliaktiivisuus.

Yhteys perustuu kuitenkin vain TxGNN-pisteytykseen. Tästä kohteesta ei ole aineistossa kokeellista eikä kliinistä näyttöä. Aiempi lasten medulloblastoomatyö ei myöskään sisälly kootun aineiston tietoihin, joten se pitäisi tarkistaa erikseen.

---

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole tähän käyttöaiheeseen liittyviä rekisteröityjä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Tällä hetkellä ei ole tähän käyttöaiheeseen liittyvää kirjallisuutta.

---

## Tiedot Suomen markkinoilta

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/002602 | Erivedge | vismodegib | Carcinoma, Basal Cell | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-vismodegib-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Erivedge-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/002602), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Erivedge on tarkoitettu aikuisille potilaille, joilla on:
> • oireinen etäpesäkkeinen tyvisolusyöpä
> • paikallisesti levinnyt tyvisolusyöpä, jota ei voida hoitaa leikkauksella eikä sädehoidolla (ks.

Lähde: [Erivedge — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/erivedge-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/002602; valmistetiedot päivitetty 22/01/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-vismodegib-1 -->

## Sytotoksisuus

Vismodegibi on syöpälääke, ja se kuuluu kohdennettuihin hoitoihin (Hedgehog/SMO-estäjä).

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Kohdennettu hoito (Hedgehog-reitin estäjä), ei perinteinen sytostaatti |
| Luuydinsuppression riski | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Oksettavuusluokitus | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Seurattavat parametrit | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Käsittelysuojaus | Noudata sytotoksisten lääkkeiden käsittelyohjeita ja valmisteyhteenvedon ohjeita |

---

## Turvallisuushuomiot

**Lääkeaineyhteisvaikutukset:** Yhteisvaikutuksia on tunnistettu yhteensä 56. Aineistossa oli tarkasteltavana 20, joista:

- **Kohtalainen:** klaritromysiini.
- **Lievät:** mahalaukun happamuutta vähentävät lääkkeet, kuten protonipumpun estäjät (omepratsoli, esomepratsoli, lansopratsoli, pantopratsoli, rabepratsoli, deksylansopratsoli), H2-salpaajat (famotidiini, ranitidiini, simetidiini, nitsatidiini) sekä antasidit (alumiinihydroksidi, kalsiumkarbonaatti, magnesiumyhdisteet, natriumbikarbonaatti, natriumsitraatti, magaldraatti).

Muista turvallisuustiedoista, kuten varoituksista ja vasta-aiheista, katso valmisteyhteenveto. Vismodegibin tiedetään olevan teratogeeninen, ja yleisiä haittavaikutuksia ovat lihaskouristukset, hiustenlähtö ja makuhäiriöt.

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu pelkästään TxGNN-pistemäärään (0,9993), eikä tukena ole kliinisiä tutkimuksia eikä kirjallisuutta (näytön taso L5).
- Turvallisuusprofiili (teratogeenisuus) vaatii huolellista harkintaa.

<!-- review:begin fi-lic-20261106-vismodegib-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Suomessa vismodegibin myyntiluvat on peruutettu, ja turvallisuusprofiili (teratogeenisuus) vaatii huolellista harkintaa.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-vismodegib-1 -->

**Etenemiseksi tarvitaan:**
- Systemaattinen kirjallisuushaku medulloblastoomasta ja vismodegibista, myös lasten aiemmat tutkimukset.
- SHH-alaryhmän molekyylitason varmistus (esim. PTCH1/SMO-mutaatiot).
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden tarkistus Fimean aineistosta.
- Lapsipotilaiden turvallisuuden arviointi (mm. kasvulevyvaikutukset) ja raskauden ehkäisyn riskienhallintasuunnitelma.

**Huomio muista ennusteista:** Samassa ennustelistassa kaksi muuta kohdetta erottuu vahvemman näytön vuoksi:
- **Xeroderma pigmentosum** (näytön taso L4): neljä kirjallisuusviitettä, joista kaksi on vismodegibia koskevia tapausselostuksia, mukaan lukien 8-vuotias lapsi. Vismodegibi hoitaa tällöin kasvaimia (tyvisolusyöpiä), ei taustalla olevaa korjausmekanismin vikaa.
- **Ihosyöpä** (näytön taso L2, suositus Proceed with Guardrails): tuki on pääosin Vaihe 2- ja varhaisvaiheen tutkimuksia sekä hoitosuosituksia, mutta kohde menee suurelta osin päällekkäin alkuperäisen tyvisolusyöpäkäyttöaiheen kanssa, eikä se ole todellista uudelleenkäyttöä. Vaiheen 3 satunnaistettua tutkimusta ei tunnistettu.

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Suomessa vismodegibin myyntiluvat on peruutettu, ja t” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Erivedge (EMEA/H/C/002602) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-20 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Erivedge (vismodegib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eb368bb6-80e3-4df9-8a85-91df0a2ada6a) |
| 2026-12-25 | Erivedge-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Erivedge — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/erivedge-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

