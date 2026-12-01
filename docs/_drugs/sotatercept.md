---
layout: default
title: Sotatercept
parent: Pelkkä mallin ennuste (L5)
nav_order: 410
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "SOTATERCEPT"
predicted_indications: ["acute lymphoblastic leukemia (disease)", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "drug-induced osteoporosis", "diabetic cataract", "HER2 positive breast carcinoma", "transitional cell carcinoma", "prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma", "infiltrating bladder urothelial carcinoma sarcomatoid variant"]
description: "Sotatercept: ennustettu uusi käyttöaihe Acute lymphoblastic leukemia (disease) (näytön taso L5). Alkuperäinen käyttöaihe: Hypertension, Pulmonary"
---

# Sotatercept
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

## Sotatercept: Acute lymphoblastic leukemia (disease)
{: .text-alpha }

## Yhteenveto

Sotatercepti on aktiviini-reseptori tyyppi IIA:n Fc-fuusioproteiini, jota on käytetty alun perin keuhkoverenpainetaudin (pulmonaalihypertensio) hoitoon.
TxGNN-malli ennustaa sen voivan tehota **akuuttiin lymfoblastileukemiaan**.
Ennusteen tueksi ei ole tässä raportissa käytettävissä **yhtään kliinistä tutkimusta eikä julkaisua**, joten näyttö perustuu pelkästään mallin ennusteeseen.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Hypertension, Pulmonary |
| Ennustettu uusi käyttöaihe | Acute lymphoblastic leukemia (disease) |
| TxGNN-ennustepisteet | 0.9978 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Sotatercept (epävirallinen käännös): ”Sotaterseptti-csrk, rekombinantti aktiviinireseptorin tyyppi IIA-Fc (ActRIIA-Fc) -fuusioproteiini, on aktiviinisignaloinnin estäjä, joka sitoutuu aktiviini A:han ja muihin TGF- β -superperheen ligandeihin. Tämän seurauksena sotaterseptti-csrk parantaa proliferaatiota edistävän (ActRIIA/Smad2/3-välitteinen) ja proliferaatiota estävän (BMPRII/Smad1/5/8-välitteinen) signaloinnin välistä tasapainoa ja muuntelee siten verisuonten proliferaatiota.” Englanninkielinen alkuteksti: "Sotatercept-csrk, a recombinant activin receptor type IIA-Fc (ActRIIA-Fc) fusion protein, is an activin signaling inhibitor that binds to activin A and other TGF- β superfamily ligands. As a result, sotatercept-csrk improves the balance between the pro-proliferative (ActRIIA/Smad2/3-mediated) and anti-proliferative (BMPRII/Smad1/5/8-mediated) signaling to modulate vascular proliferation." ([DailyMed: Winrevair (sotatercept-csrk) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21693ee2-cd23-4137-ac67-066bb3a4a9b7), versio 2026-09-21; haettu 2026-11-19). Sotatercepti tunnetaan aktiviini-reseptori tyyppi IIA:n Fc-fuusioproteiinina, joka sitoo aktiviini- ja GDF-ligandeja. Sen teho keuhkoverenpainetaudissa liittyy tähän signaalireitin muokkaukseen.

Yhteys akuuttiin lymfoblastileukemiaan on tällä hetkellä spekulatiivinen. Mahdollinen selitys voisi liittyä aktiviini- ja TGF-beeta-signalointiin luuytimen mikroympäristössä, mutta tätä ei tue mikään käytettävissä oleva tutkimus- tai kirjallisuusnäyttö. Korkea ennustepistemäärä on pelkkä mallin tuottama ennuste, eikä alkuperäisen ja uuden käyttöaiheen samankaltaisuutta ole vielä arvioitu.

## Muut ennustetut käyttöaiheet

Mallin muut kärkiennusteet ovat samalla tavoin vailla kliinistä tai kirjallisuusnäyttöä (kaikki taso L5, päätös Hold):

| Sija | Käyttöaihe | Pisteet | Huomio |
|------|------|------|------|
| 2 | Vaikea ei-proliferatiivinen diabeettinen retinopatia | 0.9977 | Mahdollinen yhteys verkkokalvon verisuonten uudelleenmuovautumiseen on hypoteesi |
| 3 | Diabeettinen retinopatia | 0.9972 | Silmäturvallisuus on arvioitava ensin (verenvuodot, telangiektasiat) |
| 4 | Lääkeaineen aiheuttama osteoporoosi | 0.9965 | Aktiviinisignalointi vaikuttaa luuaineenvaihduntaan, ihmisvaikutus varmistamatta |
| 5 | Diabeettinen kaihi | 0.9949 | Mekanistista perustetta ei voida muodostaa |
| 6 | HER2-positiivinen rintasyöpä | 0.9943 | Spekulatiivinen; vaikutus kasvainbiologiaan voi olla ennakoimaton |
| 7 | Transitionaalisoluinen karsinooma | 0.9939 | TGF-beeta-reitti liittyy virtsarakon syövän etenemiseen, suoraa näyttöä ei ole |
| 8 | Eturauhasen virtsaputken uroteelikarsinooma | 0.9936 | Todennäköisesti graafin läheisyyden tuottama artefakti |
| 9 | Munuaisaltaan sarkomatoidi transitionaalisoluinen karsinooma | 0.9936 | Harvinainen muoto, ontologialähtöinen ennuste |
| 10 | Infiltroiva rakon sarkomatoidi uroteelikarsinooma | 0.9934 | Harvinainen muoto, todennäköinen graafiartefakti |

## Kliinisen tutkimuksen näyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

## Kirjallisuusnäyttö

Tällä hetkellä ei ole saatavilla aiheeseen liittyvää kirjallisuutta.

<!-- review:begin fi-lic-20261106-sotatercept-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Tämä myyntilupa on tilaltaan peruutettu, eikä voimassa olevia myyntilupia ole.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-sotatercept-1 -->

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/005647 | Winrevair | sotatercept | Hypertension, Pulmonary | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

## Turvallisuusnäkökohdat

Turvallisuustiedot on tarkistettava valmisteyhteenvedosta. Lääkkeiden yhteisvaikutuksia ei löytynyt käytetyistä tiedoista.

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu yksinomaan TxGNN-mallin pisteisiin (taso L5), eikä kliinisiä tutkimuksia, kirjallisuutta tai varmennettua vaikutusmekanismia ole.

<!-- review:begin fi-lic-20261106-sotatercept-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ennuste perustuu yksinomaan TxGNN-mallin pisteisiin (taso L5), eikä kliinisiä tutkimuksia, kirjallisuutta tai varmennettua vaikutusmekanismia ole. Lisäksi Suomen myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-sotatercept-2 -->

**Eteenpäin siirtymiseksi tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (estää tällä hetkellä turvallisuusseulonnan)
- Yksityiskohtainen vaikutusmekanismitieto (esim. DrugBankista)
- Prekliininen ja kirjallisuuteen perustuva arviointi aktiviini-/TGF-beeta-reitin merkityksestä akuutissa lymfoblastileukemiassa
- Annosteluteiden yhteensopivuuden ja alkuperäisen ja uuden käyttöaiheen samankaltaisuuden arviointi
- Myyntilupatilanteen selvitys Suomessa

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Tämä myyntilupa on tilaltaan peruutettu, eikä voimassa olevia myyntilupia ole” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi Suomen myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Winrevair (sotatercept-csrk) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21693ee2-cd23-4137-ac67-066bb3a4a9b7) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

