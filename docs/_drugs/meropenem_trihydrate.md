---
layout: default
title: Meropenem Trihydrate
parent: Pelkkä mallin ennuste (L5)
nav_order: 328
evidence_level: L5
indication_count: 7
drugbank_id: DB00760
monitor_inn: "Meropenem"
predicted_indications: ["bacterial arthritis", "epiglottitis", "laryngitis", "paratyphoid fever", "Lyme disease", "Ureaplasma urethritis", "gonococcal urethritis"]
last_modified_at: 2026-12-22
description: "Meropenem Trihydrate: ennustettu uusi käyttöaihe Bakteeriperäinen niveltulehdus (bacterial arthritis) (näytön taso L5). Keskitetyt EU-myyntiluvat (EMA): 1 (voimassa: 1)"
---

# Meropenem Trihydrate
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

## Meropenem Trihydrate: Bakteeriperäinen niveltulehdus (bacterial arthritis)
{: .text-alpha }

## Yhteenveto

Meropeneemitrihydraatti on laajakirjoinen karbapeneemiantibiootti. TxGNN-malli ennustaa sen mahdolliseksi uudeksi käyttöaiheeksi **bakteeriperäisen niveltulehduksen (bacterial arthritis)**. Tälle ennusteelle ei ole tässä raportissa kliinisiä tutkimuksia eikä julkaisuja, joten näyttö perustuu toistaiseksi pelkkään mallin ennusteeseen.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Ei kirjattu paikallisiin tietoihin |
| Ennustettu uusi käyttöaihe | Bakteeriperäinen niveltulehdus (bacterial arthritis) |
| TxGNN-ennustepisteet | 0.9992 |
| Näyttötaso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odotetaan lisänäyttöä) |

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohtien ”Mechanism of Action” ja ”Microbiology” mukaan valmisteesta Meropenem Trihydrate (epävirallinen käännös): ”Meropeneemi on antibakteerinen lääke. […] Meropeneemin bakterisidinen vaikutus perustuu soluseinän synteesin estoon. Meropeneemi läpäisee helposti useimpien grampositiivisten ja gramnegatiivisten bakteerien soluseinän ja sitoutuu penisilliiniä sitoviin proteiineihin (PBP), jotka ovat sen kohteita.” Englanninkielinen alkuteksti: "Meropenem is an antibacterial drug. […] The bactericidal activity of meropenem results from the inhibition of cell wall synthesis. Meropenem readily penetrates the cell wall of most gram-positive and gram-negative bacteria to bind penicillin-bindingprotein (PBP) targets." ([DailyMed: meropenem prescribing information, Savior Lifetec Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=31dd2160-7dbd-51fa-e054-00144ff88e88), versio 2026-11-02; haettu 2026-12-22). Tunnetun lääkeluokan perusteella meropeneemi on karbapeneemiantibiootti, jonka teho perustuu bakteerien soluseinän synteesin estoon. Tämä on yleinen mekanismi beetalaktaamiantibiooteille, mutta sitä ei ole tässä aineistossa varmennettu.

Ennusteen mekanistinen perustelu on uskottava: meropeneemi kattaa monia gramnegatiivisia bakteereja, streptokokkeja ja metisilliiniherkkiä stafylokokkeja, jotka voivat aiheuttaa septistä niveltulehdusta. Se ei kata MRSA:ta, mikä on merkittävä rajoite, koska MRSA on tärkeä niveltulehduksen aiheuttaja.

Ennusteen tueksi ei ole löydetty kliinisiä tutkimuksia eikä julkaisuja. Mekanistinen perustelu on siksi toistaiseksi teoreettinen eikä kliinistä tehoa ole osoitettu.

## Kliininen tutkimusnäyttö

Tälle käyttöaiheelle ei ole tällä hetkellä rekisteröityjä kliinisiä tutkimuksia.

## Kirjallisuusnäyttö

Tälle käyttöaiheelle ei ole tällä hetkellä saatavilla aiheeseen liittyvää kirjallisuutta.

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004669 | Vaborem | meropenem trihydrate; vaborbactam | Urinary Tract Infections; Bacteremia; Bacterial Infections; Respiratory Tract Infections; Pneumonia; Pneumoni… | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

Huomio: Vaborem on yhdistelmävalmiste (meropeneemi yhdessä toisen vaikuttavan aineen kanssa), joten sen myyntilupaa ei voi käyttää kuvaamaan meropeneemin yksittäisenä vaikuttavana aineena saamaa hyväksyntää.

## Turvallisuushuomiot

Turvallisuustiedot on tarkistettava valmisteyhteenvedosta. Tässä raportissa käytetyssä aineistossa ei ole saatavilla varoituksia, vasta-aiheita tai yhteisvaikutustietoja.

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold**

**Perustelu:**
Ennusteella on korkea TxGNN-pistemäärä ja uskottava mekanistinen perusta, mutta siitä ei ole yhtään kliinistä tutkimusta eikä julkaisua. Näyttötaso on L5, eikä turvallisuustietoja ole saatavilla.

**Jatkaminen edellyttää:**
- Kirjallisuushaku ja kliinisten tutkimusten kartoitus meropeneemista bakteeriperäisessä niveltulehduksessa
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden selvittäminen
- Vaikutusmekanismin tietojen täydentäminen
- Arvio MRSA:n ja muiden meropeneemille resistenttien taudinaiheuttajien merkityksestä
- Arvio luu- ja nivelkudoksen lääkepitoisuuksista ja annostuksesta

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera); mallin ennusteita, näytön tasoja ja johtopäätöksiä ei kirjoitettu uudelleen.

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-12-22 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: meropenem prescribing information, Savior Lifetec Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=31dd2160-7dbd-51fa-e054-00144ff88e88) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

