---
layout: default
title: Oritavancin
parent: Pelkkä mallin ennuste (L5)
nav_order: 318
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "ORITAVANCIN"
predicted_indications: ["Bacteroidaceae infectious disease", "ophthalmic herpes zoster", "Mycoplasma pneumoniae pneumonia"]
description: "Oritavancin: ennustettu uusi käyttöaihe Bacteroidaceae infectious disease (näytön taso L5). Alkuperäinen käyttöaihe: Soft Tissue Infections"
---

# Oritavancin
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

## Oritavancin: Bacteroidaceae infectious disease
{: .text-alpha }

## Yhden lauseen yhteenveto

Oritavantsiini on lipoglykopeptidiantibiootti, jota on alun perin käytetty ihon ja pehmytkudosten bakteeri-infektioiden hoitoon.
TxGNN-malli ennustaa sen voivan tehota **Bacteroidaceae-infektioon**, mutta ennusteen tueksi ei ole löytynyt **yhtään kliinistä tutkimusta eikä julkaisua**.
Ennuste perustuu pelkästään mallin laskemaan pisteytykseen.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Soft Tissue Infections;Skin Diseases, Bacterial |
| Ennustettu uusi käyttöaihe | Bacteroidaceae infectious disease |
| TxGNN-ennustepisteet | 0.9948 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on (tai ei ole) perusteltu?

Oritavantsiini on lipoglykopeptidi, joka estää bakteerin soluseinän synteesiä (transglykosylaatio ja transpeptidaatio) ja häiritsee solukalvon eheyttä. Nämä mekanismit tehoavat pääasiassa gram-positiivisiin bakteereihin, mikä sopii yhteen alkuperäisen käyttöaiheen (ihon ja pehmytkudosten infektiot) kanssa. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohtien ”Mechanism of Action” ja ”Microbiology” mukaan valmisteesta Oritavancin (epävirallinen käännös): ”Oritavansiini on antibakteerinen lääke. […] Oritavansiinilla on kolme vaikutusmekanismia: (i) soluseinän biosynteesin transglykosylaatiovaiheen (polymerisaation) estäminen sitoutumalla peptidoglykaanin esiasteiden runkopeptidiin; (ii) soluseinän biosynteesin transpeptidaatiovaiheen (ristisidosten muodostumisen) estäminen sitoutumalla soluseinän peptidisiltasegmentteihin; ja (iii) bakteerikalvon eheyden rikkoutuminen, mikä johtaa depolarisaatioon, läpäiseväksi muuttumiseen ja solukuolemaan. Nämä useat mekanismit edistävät oritavansiinin pitoisuudesta riippuvaista bakterisidista vaikutusta.” Englanninkielinen alkuteksti: "Oritavancin is an antibacterial drug. […] Oritavancin has three mechanisms of action: (i) inhibition of the transglycosylation (polymerization) step of cell wall biosynthesis by binding to the stem peptide of peptidoglycan precursors; (ii) inhibition of the transpeptidation (crosslinking) step of cell wall biosynthesis by binding to the peptide bridging segments of the cell wall; and (iii) disruption of bacterial membrane integrity, leading to depolarization, permeabilization, and cell death. These multiple mechanisms contribute to the concentration-dependent bactericidal activity of oritavancin." ([DailyMed: Orbactiv (oritavancin) prescribing information, Melinta Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff09a726-9f9b-4e30-b509-396781293220), versio 2026-09-15; haettu 2026-11-19).

Bacteroidaceae-heimon bakteerit (esim. *Bacteroides*-lajit) ovat gram-negatiivisia anaerobeja, joilla on ulkokalvo. Glykopeptidit eivät yleensä läpäise sitä, joten biologinen yhteys on heikko, vaikka TxGNN-pisteet ovat korkeat (0,9948). Pisteet ovat pelkkä mallin ennuste, eikä sitä tue mikään kliininen tai kirjallinen näyttö.

Muut mallin korkealle pisteyttämät ennusteet ovat vielä heikommin perusteltuja:
- **Silmän herpes zoster** (pisteet 0.9903): Oritavantsiinilla ei ole tunnettua antiviraalista vaikutusta, ja hoito perustuu viruslääkkeisiin. Korkeat pisteet johtuvat todennäköisesti tietämysgraafin rakenteesta.
- **Mycoplasma pneumoniae -keuhkokuume** (pisteet 0.9901): Mykoplasmoilta puuttuu soluseinä, joten soluseinää estävät lääkkeet eivät todennäköisesti tehoa. Hoitona käytetään makrolideja, tetrasykliinejä tai fluorokinoloneja.

---

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Tällä hetkellä ei ole saatavilla aiheeseen liittyvää kirjallisuutta.

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/003785 | Tenkasi (previously Orbactiv) | oritavancin (diphosphate) | Soft Tissue Infections; Skin Diseases, Bacterial | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-oritavancin-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Tenkasi (previously Orbactiv)-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/003785), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Tenkasi on tarkoitettu akuuttien bakteerin aiheuttamien iho- ja pehmytkudosinfektioiden hoitoon aikuisille ja vähintään 3 kuukauden ikäisille pediatrisille potilaille (ks. kohdat 4.2, 4.4 ja 5.1).
> Viralliset ohjeet bakteerilääkkeiden asianmukaisesta käytöstä on huomioitava.

Lähde: [Tenkasi (previously Orbactiv) — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/tenkasi-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/003785; valmistetiedot päivitetty 10/11/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-oritavancin-1 -->

## Turvallisuusnäkökohdat

**Lääkeyhteisvaikutukset:** Tietokannasta löytyi yhteensä 38 yhteisvaikutusta. Merkittävin on:
- **Hepariini**: vakava (Major) yhteisvaikutus.

Keskivaikeita (Moderate) yhteisvaikutuksia on raportoitu mm. seuraavien lääkkeiden kanssa: varfariini, tikagrelori, kobisistaatti, fostamatinibi, etinyyliestradioli, hydrokodoni, abemasiklibi, akalabrutinibi, alpelisibi, brigatinibi, kabotsantinibi ja krisotinibi. Bortetsomibin kanssa yhteisvaikutus on lievä (Minor).

Muista turvallisuustiedoista (varoitukset, vasta-aiheet) katso valmisteyhteenveto.

---

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu vain mallin pisteytykseen (L5), eikä kliinisiä tutkimuksia tai kirjallisuutta ole. Mekanistinen yhteys on biologisesti heikko, koska glykopeptidit eivät yleensä läpäise gram-negatiivisten anaerobien ulkokalvoa.

<!-- review:begin fi-lic-20261106-oritavancin-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Mekanistinen yhteys on biologisesti heikko, koska glykopeptidit eivät yleensä läpäise gram-negatiivisten anaerobien ulkokalvoa. Lisäksi Suomessa ei ole voimassa olevaa myyntilupaa.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-oritavancin-1 -->

**Jatkoa varten tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet turvallisuusarvioinnin tekemiseksi
- Tarkka vaikutusmekanismitieto
- *In vitro* -herkkyystutkimukset oritavantsiinin tehosta *Bacteroides*-lajeja vastaan
- Selvitys lääkkeen markkinatilanteen palautumisesta tai uudesta myyntiluvasta Suomessa

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi Suomessa ei ole voimassa olevaa myyntilupaa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Tenkasi (EMEA/H/C/003785) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Orbactiv (oritavancin) prescribing information, Melinta Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff09a726-9f9b-4e30-b509-396781293220) |
| 2026-12-25 | Tenkasi (previously Orbactiv)-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Tenkasi (previously Orbactiv) — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/tenkasi-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

