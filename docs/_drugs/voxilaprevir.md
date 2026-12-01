---
layout: default
title: Voxilaprevir
parent: Pelkkä mallin ennuste (L5)
nav_order: 475
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "voxilaprevir"
predicted_indications: ["hepatitis B virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection", "Omsk hemorrhagic fever", "Kyasanur forest disease", "HIV infectious disease", "chronic hepatitis B virus infection", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome"]
description: "Voxilaprevir: ennustettu uusi käyttöaihe Hepatitis B virus infection (näytön taso L5). Keskitetyt EU-myyntiluvat (EMA): 1 (voimassa: 1)"
---

# Voxilaprevir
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

## Voxilaprevir: Hepatitis B virus infection
{: .text-alpha }

## Yhden lauseen tiivistelmä

Voksilapreviiri on HCV:n NS3/4A-proteaasin estäjä, jota on käytetty kroonisen C-hepatiitin hoidossa (Vosevi-yhdistelmävalmisteen osana). TxGNN-malli ennustaa sen voivan tehota **B-hepatiittivirusinfektioon**, mutta ennusteen tueksi ei ole **yhtään kliinistä tutkimusta** eikä yhtään B-hepatiittia käsittelevää julkaisua. Ennuste perustuu pelkkään tietämysgraafin läheisyyteen.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Ei kirjattu paikallisiin tietoihin |
| Ennustettu uusi käyttöaihe | Hepatitis B virus infection |
| TxGNN-ennustepisteet | 0.9984 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Voxilaprevir vaikutusmekanismiksi (epävirallinen käännös): ”Hepatiitti C -viruksen seriiniproteaasin, NS3/NS4A:n, estäjä”. Englanninkielinen alkuteksti: "Hepatitis C virus serine protease, NS3/NS4A inhibitor" ([ChEMBL CHEMBL3707372 (voxilaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3707372), CC BY-SA 3.0; haettu 2026-11-19). Tunnetun tiedon mukaan se on HCV:n NS3/4A-seriiniproteaasin estäjä, ja sen teho kroonisessa C-hepatiitissa on osoitettu osana sofosbuviiri–velpatasviiri–voksilapreviiri-yhdistelmää.

Mekanistista yhteyttä B-hepatiittiin ei kuitenkaan ole. HBV:llä ei ole NS3/4A:n kaltaista proteaasikohdetta, vaan sen replikaatio perustuu käänteiskopioijaentsyymiin/polymeraasiin ja kapsidiin. Korkea ennustepiste (0,998) heijastaa todennäköisesti hepatiittiin liittyvien solmujen läheisyyttä tietämysgraafissa eikä todellista vaikutusmekanismia.

Muut listan ennusteet (mm. hepatiitti E, hepatiitti A, Omskin verenvuotokuume, Kyasanur-metsätauti, HIV) ovat samoin heikosti perusteltuja: kohdeproteaasit eroavat rakenteeltaan ja katalyysimekanismiltaan HCV:n proteaasista, eikä voksilapreviirin aktiivisuudesta niitä vastaan ole näyttöä.

---

## Kliinisen tutkimuksen näyttö

B-hepatiittiin ei ole tällä hetkellä rekisteröityjä kliinisiä tutkimuksia.

Hepatiitti A -ennusteeseen yhdistetyt seitsemän tutkimusta (esim. [NCT02185794](https://clinicaltrials.gov/study/NCT02185794), [NCT06180590](https://clinicaltrials.gov/study/NCT06180590)) koskevat kaikki C-hepatiittia tai siihen liittyviä tilanteita, eivätkä ne testaa voksilapreviiria HBV:tä vastaan.

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [35248212](https://pubmed.ncbi.nlm.nih.gov/35248212/) | 2022 | Yhden haaran tutkimus (kohortti) | Lancet Gastroenterol Hepatol | Sofosbuviiri–velpatasviiri–voksilapreviiri C-hepatiitin uudelleenhoidossa Ruandassa aiemman DAA-hoidon epäonnistuttua |
| [36535062](https://pubmed.ncbi.nlm.nih.gov/36535062/) | 2022 | Kohortti | J Gastrointestin Liver Dis | Tehokkuus ja turvallisuus romanialaisilla genotyyppi 1b -potilailla, joilla aiempi DAA-hoito ei tehonnut |
| [31041789](https://pubmed.ncbi.nlm.nih.gov/31041789/) | 2019 | Katsaus | Semin Liver Dis | DAA-hoidon epäonnistumisen jälkeinen HCV-uudelleenhoito |
| [31114957](https://pubmed.ncbi.nlm.nih.gov/31114957/) | 2019 | Katsaus | Clin Pharmacokinet | C-hepatiittilääkkeiden farmakokinetiikka ja farmakodynamiikka |
| [30964552](https://pubmed.ncbi.nlm.nih.gov/30964552/) | 2019 | Muu | Hepatology | HCV-proteaasinestäjien resistenssivariantit |

Kaikki haetut julkaisut koskevat C-hepatiitin uudelleenhoitoa, resistenssiä, hinnoittelua tai epidemiologiaa. Yksikään ei arvioi voksilapreviiria B-hepatiittia vastaan.

<!-- review:begin fi-lic-20261106-voxilaprevir-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Myyntilupa on tilassa "peruutettu".” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-voxilaprevir-1 -->

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004350 | Vosevi | sofosbuvir; velpatasvir; voxilaprevi | Hepatitis C, Chronic | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

## Turvallisuusnäkökohdat

**Lääkeyhteisvaikutukset:** Yhteisvaikutuksia on tunnistettu yhteensä 19. Vakavaksi (Major) luokiteltuja ovat:
- rosuvastatiini
- edoksabaani
- siklosporiini

Kohtalaisia (Moderate) yhteisvaikutuksia on mm. seuraavien kanssa: eluksadoliini, obetikolihappo, kobisistaatti, apiksabaani, eltrombopagi, artesunaatti, afatinibi, bosutinibi, kobimetinibi, etinyyliestradioli, idelalisibi, lapatinibi, lenvatinibi, olaparibi, patsopanibi ja teriflunomidi.

Varoituksia ja vasta-aiheita koskevia tietoja varten tulee tutustua valmisteyhteenvetoon.

---

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu pelkkään tietämysgraafin pisteytykseen (L5). HBV:llä ei ole voksilapreviirin kohteena olevaa proteaasia, eikä kliinisiä tutkimuksia tai B-hepatiittia käsitteleviä julkaisuja ole.

<!-- review:begin fi-lic-20261106-voxilaprevir-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”HBV:llä ei ole voksilapreviirin kohteena olevaa proteaasia, eikä kliinisiä tutkimuksia tai B-hepatiittia käsitteleviä julkaisuja ole. Lisäksi Suomen myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-voxilaprevir-2 -->

**Jatkotoimiin tarvitaan:**
- Valmisteyhteenvedon varoitus- ja vasta-aihetiedot (Fimea)
- Vaikutusmekanismin tiedot (DrugBank)
- Prekliiniset in vitro -kokeet voksilapreviirin vaikutuksesta HBV:hen

<!-- review:begin fi-lic-20261106-voxilaprevir-3 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Prekliiniset in vitro -kokeet voksilapreviirin vaikutuksesta HBV:hen / Selvitys valmisteen saatavuudesta Suomessa myyntiluvan peruutuksen jälkeen” Poistettu: väite oli ristiriidassa myyntilupatietojen kanssa (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-voxilaprevir-3 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Myyntilupa on tilassa "peruutettu"” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Lisäksi Suomen myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Selvitys valmisteen saatavuudesta Suomessa myyntiluvan peruutuksen jälkeen” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella (päivitetty 2026-11-20; aiempi versio tallessa lokissa) | [ChEMBL CHEMBL3707372 (voxilaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3707372) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

