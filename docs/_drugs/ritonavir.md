---
layout: default
title: Ritonavir
parent: Pelkkä mallin ennuste (L5)
nav_order: 383
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "RITONAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Ritonavir: ennustettu uusi käyttöaihe Kissan hankinnainen immuunikatooireyhtymä (feline acquired immunodeficiency syndrome) (näytön taso L5). Alkuperäinen käyttöaihe: HIV Infections"
---

# Ritonavir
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

## Ritonavir: Kissan hankinnainen immuunikatooireyhtymä (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Yhden lauseen yhteenveto

Ritonaviiri on HIV-proteaasin estäjä ja CYP3A4-entsyymin estäjä, jota on käytetty HIV-infektion ja (yhdistelmävalmisteessa) COVID-19-infektion hoitoon.
TxGNN-malli ennustaa sen voivan tehota **kissan hankinnaiseen immuunikatoon (FIV)** ja **apinan immuunikatovirusinfektioon (SIV)**. Näyttö on kuitenkin vähäistä: **kliinisiä tutkimuksia ei ole**, ja SIV:n osalta on vain **10 julkaisua**, jotka ovat pääosin eläin- ja soluviljelytutkimuksia.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | HIV Infections |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 5/5) |
| Ennustettu uusi käyttöaihe | Kissan hankinnainen immuunikatooireyhtymä (feline acquired immunodeficiency syndrome) |
| TxGNN-ennustepisteet | 0,9992 |
| Näytön taso | L5 (pääkohde); SIV-infektiolla L4 |
| Myyntilupien määrä | 5 (voimassa: 5) |
| Suositeltu päätös | Hold (pitäminen odotustilassa) |

Huomio: ennustettu kohde on eläintauti, joten kyseessä ei ole ihmisen uusi käyttöaihe. Toiseksi sijoittuva SIV-infektio on puolestaan HIV:n eläinmalli. Kolmantena on harvinainen perinnöllinen neurokehityshäiriö, jolle ei löydy uskottavaa mekanistista yhteyttä.

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohtien ”Mechanism of Action” ja ”Microbiology” mukaan valmisteesta Ritonavir (epävirallinen käännös): ”Ritonaviiri on antiretroviraalinen lääke. […] Ritonaviiri on HIV-1-proteaasin peptidomimeettinen estäjä. HIV-proteaasin estyminen tekee entsyymistä kyvyttömän käsittelemään Gag-Pol-polyproteiiniesiastetta, mikä johtaa ei-infektiivisten, kypsymättömien HIV-partikkelien muodostumiseen.” Englanninkielinen alkuteksti: "Ritonavir is an antiretroviral drug. […] Ritonavir is a peptidomimetic inhibitor of the HIV-1 protease. Inhibition of HIV protease renders the enzyme incapable of processing the Gag-Pol polyprotein precursor which leads to production of non-infectious immature HIV particles." ([DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3), versio 2026-07-23; haettu 2026-11-19). Tunnetun tiedon perusteella ritonaviiri estää HIV-1-proteaasia ja CYP3A4-entsyymiä, minkä vuoksi sitä käytetään myös farmakokineettisenä tehostajana yhdistelmähoidoissa.

**FIV (kissan immuunikato):** FIV on HIV:n sukulainen lentivirus, ja sen proteaasilla on joitakin rakenteellisia yhtäläisyyksiä HIV-1-proteaasin kanssa, joten mekanistinen perustelu on uskottava. FIV-proteaasin substraattispesifisyys ja estäjäherkkyys kuitenkin eroavat HIV-1:stä, eikä tehoa voi olettaa. Korkea pistemäärä on pelkkä laskennallinen ennuste. Eläinlääkinnällisiä teho- tai turvallisuustietoja ei ole.

**SIV (apinan immuunikatovirus):** SIV on HIV:n läheinen sukulainen. Laboratoriokokeessa ritonaviiri esti SIVmac239:n kasvua (EC50 noin 13 nM) vastaavasti kuin HIV-1:n (noin 25 nM). Ritonaviiri on myös osa makakimalleissa käytettyjä yhdistelmähoitoja. Näyttö on kuitenkin esikliinistä ja epäsuoraa: ritonaviirin osuutta ei voi erottaa muiden lääkkeiden vaikutuksesta.

**Neurokehityshäiriö:** Ritonaviirin tunnetuilla vaikutuksilla ei ole nähtävää yhteyttä tämän harvinaisen geneettisen sairauden patofysiologiaan. Korkea pistemäärä voi johtua tietoverkon artefakteista.

---

## Kliiniset tutkimukset

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Alla on SIV-infektion (ennuste 2) julkaisut. Pääkohteelle (FIV) ei ole kirjallisuutta. Tiivistelmät ovat katkaistuja, joten tutkimusasetelmia ei ole varmennettu.

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [12709355](https://pubmed.ncbi.nlm.nih.gov/12709355/) | 2003 | In vitro | Antimicrob Agents Chemother | Ritonaviiri esti SIVmac239:ää (EC50 13 nM) vastaavasti kuin HIV-1:tä (25 nM) |
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro | Antiviral Therapy | HIV-2:n, SIV:n ja SHIV:n herkkyys HIV-1-lääkkeille |
| [16973590](https://pubmed.ncbi.nlm.nih.gov/16973590/) | 2006 | Eläintutkimus (makaki) | J Virol | Nopea viruksen väheneminen nelilääkkeisessä antiretroviraalihoidossa |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | Eläintutkimus (makaki) | PLoS Pathog | Tehostettu ART-hoito johti pitkäaikaiseen viruksen hallintaan ja pienensi viruksen reservuaaria |
| [25033210](https://pubmed.ncbi.nlm.nih.gov/25033210/) | 2014 | Eläintutkimus (makaki) | PLoS One | ART ja HDAC-estäjä SAHA SIV-infektoiduilla makakeilla |
| [12951220](https://pubmed.ncbi.nlm.nih.gov/12951220/) | 2003 | Eläintutkimus (apina) | J Virol Methods | Suun kautta annettu HAART (AZT, 3TC, lopinaviiri/ritonaviiri) vaikutti CD8-solujen osajoukkoon |
| [34903055](https://pubmed.ncbi.nlm.nih.gov/34903055/) | 2021 | Katsaus/eläintutkimus | mBio | Lentivirusinfektiot säilyvät aivoissa tehokkaasta ART-hoidosta huolimatta |
| [17350308](https://pubmed.ncbi.nlm.nih.gov/17350308/) | 2007 | Menetelmätutkimus | Microbes Infect | HIV-1-proteaasigeeniä sisältävä SHIV-pr proteaasinestäjien tehon testaamiseen makakeilla |

Muut kaksi haussa mukana ollutta julkaisua (PMID 11364629 ja 9875393) liittyvät aiheeseen vain sivuten, eikä niitä ole listattu.

---

## Tiedot Suomen markkinoilta

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000127 | Norvir | ritonavir | HIV Infections | Voimassa |
| EMEA/H/C/000368 | Kaletra | lopinavir; ritonavir | HIV Infections | Voimassa |
| EMEA/H/C/004025 | Lopinavir/Ritonavir Viatris (previously Ritonavir Mylan) | lopinavir; ritonavir | HIV Infections | Voimassa |
| EMEA/H/C/004549 | Ritonavir Viatris (previously Ritonavir Mylan) | ritonavir | HIV Infections | Voimassa |
| EMEA/H/C/005973 | Paxlovid | nirmatrelvir; ritonavir | COVID-19 virus infection | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lic-20261201s-ritonavir-1 -->

> **Tarkistuskorjaus (2026-12-01)**: Alun perin tässä luki: ”Tilanne Suomessa / Vain peruutettuja myyntilupia” Kiinteät myyntilupien määrät ja tilat poistettiin (tarkistus 2026-12-01), koska ne muuttuvat EMA:n viikoittain päivittyvien tietojen mukana; ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Kansallisia myyntilupia (Fimea) ei ole näissä tiedoissa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261201s-ritonavir-1 -->

---

<!-- review:begin fi-lsmpc-20261225-ritonavir-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Norvir-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000127), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Ritonaviiri on tarkoitettu käytettäväksi samanaikaisesti käytettävien proteaasinestäjien farmakokinetiikan tehostajana osana antiretroviraalista yhdistelmähoitoa potilaille, joilla on ihmisen immuunikatovirus 1 (HIV‑1) -infektio (aikuiset ja vähintään 2 vuoden ikäiset lapset (ks. kohdat 4.2, 4.4, 5.1, 5.2).

Lähde: [Norvir — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/norvir-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000127; valmistetiedot päivitetty 07/01/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-ritonavir-1 -->

## Turvallisuusnäkökohdat

Pakkausselosteen varoituksia ja vasta-aiheita ei ollut saatavilla, joten niihin on tutustuttava valmisteyhteenvedosta.

**Tietämysverkon (PrimeKG) mukaiset mahdolliset vasta-aihesuhteet** (ei perustu valmisteen myyntipäällysteksteihin):
- Sydän ja verenkierto: pitkä QT-oireyhtymä (myös familiaalinen), torsades de pointes, äkillinen sydänpysähdys, sydämen johtumishäiriöt, AV-katkos, sydänlihassairaudet (myös hypertrofinen kardiomyopatia), sydänlihaksen iskemia, sepelvaltimotauti
- Maksa ja sappi: maksasairaus, kirroosi, sappirakkosairaus, krooninen hepatiitti B, hyperbilirubinemia (myös Gilbertin oireyhtymä)
- Aineenvaihdunta: diabetes, diabeettinen ketoasidoosi, hyperglykemia, hypertriglyseridemia, familiaalinen yhdistetty hyperlipidemia, kaliumin puutos, kihti
- Muut: haimatulehdus, hemofilia

**Lääkeyhteisvaikutukset:** Tietokannasta löytyi yhteensä 100 yhteisvaikutusta. Merkittävimpiä (vaikeusaste "Major"):
- loperamidi
- triamsinoloni
- budesonidi

Keskivaikeita (Moderate) ovat mm. asarboosi, hydrokortisoni, metformiini, deksametasoni, klaritromysiini, metronidatsoli, bupropioni, aprepitantti, kanagliflotsiini ja betametasoni. Ritonaviirin laaja yhteisvaikutusprofiili edellyttää huolellista arviointia kaikessa tutkimuskäytössä.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (pääkohde FIV ja neurokehityshäiriö); SIV-infektio: tutkimuskysymys (Research Question)**

**Perustelut:**
- Ennusteet perustuvat laskennalliseen malliin ilman kliinisiä tutkimuksia. FIV:lle ei ole lainkaan kirjallisuutta, ja SIV-näyttö on epäsuoraa esikliinistä tietoa. SIV on lisäksi HIV:n eläinmalli, ei uusi ihmisen käyttöaihe.
- Neurokehityshäiriöllä ei ole tunnistettavaa mekanistista yhteyttä.

<!-- review:begin fi-lic-20261106-ritonavir-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Neurokehityshäiriöllä ei ole tunnistettavaa mekanistista yhteyttä. / Ritonaviirilla ei ole tällä hetkellä voimassa olevia myyntilupia Suomessa.” Poistettu: ilmoitettu myyntilupien määrä tai tila ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-ritonavir-1 -->

**Jatkotoimiin tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (estää tällä hetkellä turvallisuusseulonnan)
- Yksityiskohtaiset vaikutusmekanismitiedot (DrugBank)
- FIV-proteaasin ritonaviiriherkkyyttä koskevat in vitro -tiedot ja eläinlääkinnällinen turvallisuusarvio
- SIV-tutkimusten täydet tekstit, jotta ritonaviirin osuus voidaan erottaa muista yhdistelmähoidon lääkkeistä

<!-- review:begin fi-lic-20261106-ritonavir-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”SIV-tutkimusten täydet tekstit, jotta ritonaviirin osuus voidaan erottaa muista yhdistelmähoidon lääkkeistä / Selvitys myyntilupien peruuntumisen syistä ja nykyisestä saatavuudesta” Poistettu: väite oli ristiriidassa myyntilupatietojen kanssa (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-ritonavir-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Ritonaviirilla ei ole tällä hetkellä voimassa olevia myyntilupia Suomessa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Selvitys myyntilupien peruuntumisen syistä ja nykyisestä saatavuudesta” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 5 myyntilupaa (Norvir (EMEA/H/C/000127), Ritonavir Viatris (EMEA/H/C/004549), Kaletra (EMEA/H/C/000368), Lopinavir/Ritonavir Viatris (EMEA/H/C/004025), Paxlovid (EMEA/H/C/005973)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3) |
| 2026-12-01 | „&#124; Tilanne Suomessa &#124; Vain peruutettuja myyntilupia &#124;“ → „(poistettu)“ | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Norvir-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Norvir — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/norvir-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

