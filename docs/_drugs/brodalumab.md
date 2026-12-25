---
layout: default
title: Brodalumab
parent: Pelkkä mallin ennuste (L5)
nav_order: 85
evidence_level: L5
indication_count: 10
monitor_inn: "BRODALUMAB"
predicted_indications: ["strongyloidiasis", "eye disease", "vitamin deficiency disorder", "von Hippel anomaly", "optic perineuritis", "chronic relapsing inflammatory optic neuropathy", "isolated optic neuritis", "recurrent idiopathic neuroretinitis", "nodular episcleritis", "episcleritis periodica fugax"]
last_modified_at: 2026-12-25
description: "Brodalumab: ennustettu uusi käyttöaihe Suolistomatotauti (strongyloidiasis) (näytön taso L5). Alkuperäinen käyttöaihe: Psoriasis"
---

# Brodalumab
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **10** kpl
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

## Brodalumabi: IL-17-reseptorin salpaaja → suolistomatotauti (strongyloidiasis)
{: .text-alpha }

## Yhteenveto

Brodalumabi on IL-17-reseptori A:n salpaaja, jota on käytetty psoriaasin hoitoon. TxGNN-malli ennustaa sen mahdolliseksi käyttöaiheeksi suolistomatotaudin (strongyloidiasis). Tälle ennusteelle ei ole kliinisiä tutkimuksia eikä julkaisuja, joten näyttö on pelkästään mallipohjaista.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Psoriasis |
| Ennustettu uusi käyttöaihe | Suolistomatotauti (strongyloidiasis) |
| TxGNN-ennustepistemäärä | 0,9984 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

## Miksi ennuste on perusteltu?

Brodalumabi salpaa IL-17-reseptori A:n, jolloin useiden IL-17-perheen sytokiinien signalointi estyy. Tätä mekanismia hyödynnetään tulehduksellisissa ihosairauksissa. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Brodalumab (epävirallinen käännös): ”Brodalumabi on ihmisen monoklonaalinen IgG2-vasta-aine, joka sitoutuu selektiivisesti ihmisen IL-17RA:han ja estää sen vuorovaikutukset sytokiinien IL-17A, IL-17F, IL-17C, IL-17A/F-heterodimeerin ja IL-25:n kanssa. IL-17RA on solun pinnalla ilmentyvä proteiini, ja se on välttämätön osa reseptorikomplekseja, joita useat IL-17-perheen sytokiinit käyttävät.” Englanninkielinen alkuteksti: "Brodalumab is a human monoclonal IgG2 antibody that selectively binds to human IL-17RA and inhibits its interactions with cytokines IL-17A, IL-17F, IL-17C, IL-17A/F heterodimer, and IL-25. IL-17RA is a protein expressed on the cell surface and is a required component of receptor complexes utilized by multiple IL-17 family cytokines." ([DailyMed: Siliq (brodalumab) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a550c33-456a-4833-814e-8591aea7c688), versio 2026-05-28; haettu 2026-11-19).

Strongyloidiaasin ja IL-17-salpauksen välillä ei ole osoitettua suoraa mekanistista yhteyttä. IL-17-signalointi osallistuu jossain määrin limakalvojen immuunipuolustukseen ja loisinfektioiden torjuntaan, mutta Strongyloides-infektion hallinta perustuu pääosin Th2-vasteeseen. IL-17-salpauksen ei odoteta auttavan, ja se voisi teoriassa heikentää isännän puolustusta. Korkea pistemäärä on siis laskennallinen ennuste, jota mikään kliininen tai kirjallisuusnäyttö ei tue.

## Kliininen tutkimusnäyttö

Tälle käyttöaiheelle ei ole tällä hetkellä rekisteröityjä kliinisiä tutkimuksia.

## Kirjallisuusnäyttö

Aiheesta ei ole tällä hetkellä saatavilla kirjallisuutta.

## Tietoa Suomen markkinoista

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/003959 | Kyntheum | brodalumab | Psoriasis | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-brodalumab-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Kyntheum-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/003959), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Kyntheum on tarkoitettu keskivaikean tai vaikean läiskäpsoriaasin hoitoon aikuisille, joille harkitaan systeemistä hoitoa.

Lähde: [Kyntheum — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/kyntheum-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/003959; valmistetiedot päivitetty 27/08/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-brodalumab-1 -->

## Turvallisuusnäkökohdat

- **Yhteisvaikutukset:** Yhteisvaikutuksia on kirjattu yhteensä 68. Merkittäviksi (Major) luokiteltuja ovat mm. adalimumabi, barisitinibi, sertolitsumabipegoli ja elävä BCG-rokote (Tice-kanta). Kohtalaisia (Moderate) ovat mm. roflumilasti, anakinra, kanakinumabi, alemtutsumabi ja useat rokotteet (mm. pernarokote ja elävät koleraantigeenit). Sinkkivalmisteiden yhteisvaikutukset on luokiteltu vähäisiksi (Minor).
- **Huomio:** Lääkkeeseen liittyviä vasta-aiheita on kirjattu tulehdukselliset suolistosairaudet, mukaan lukien Crohnin tauti. Tämä ei ole peräisin valmisteyhteenvedon tekstistä, joten tiedot on tarkistettava valmisteyhteenvedosta.

Muilta osin turvallisuustiedot on tarkistettava valmisteyhteenvedosta.

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold (odota)**

**Perustelu:**
Ennusteelle ei ole kliinisiä tutkimuksia eikä julkaisuja, ja mekanistinen yhteys on heikko tai jopa vastakkainen: IL-17-salpaus voisi heikentää isännän puolustusta. Näytön taso on L5.

**Etenemiseksi tarvitaan:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden jäsentäminen (Fimea)
- Yksityiskohtainen vaikutusmekanismitieto
- Prekliininen näyttö IL-17-reseptorisalpauksen vaikutuksesta Strongyloides-infektioon ja riskiarvio infektioherkkyyden kannalta

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Siliq (brodalumab) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a550c33-456a-4833-814e-8591aea7c688) |
| 2026-12-25 | Kyntheum-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Kyntheum — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/kyntheum-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

