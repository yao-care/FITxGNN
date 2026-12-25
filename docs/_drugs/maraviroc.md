---
layout: default
title: Maraviroc
parent: Pelkkä mallin ennuste (L5)
nav_order: 277
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Maraviroc: ennustettu uusi käyttöaihe Monirauhasneoplasia (multiple endocrine neoplasia) (näytön taso L5). Alkuperäinen käyttöaihe: HIV-infektiot"
monitor_inn: "MARAVIROC"
predicted_indications: ["multiple endocrine neoplasia", "acne (disease)", "primary cutaneous T-cell lymphoma", "pediatric systemic lupus erythematosus", "primary cutaneous T-cell non-Hodgkin lymphoma", "primary cutaneous B-cell lymphoma", "candidiasis", "complement component 4a deficiency", "cytomegalovirus infection", "HER2 positive breast carcinoma"]
---

# Maraviroc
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

## Maraviroki: HIV-infektiosta monirauhasneoplasiaan
{: .text-alpha }

## Yhteenveto

Maraviroki on CCR5-reseptorin salpaaja, jota on alun perin käytetty HIV-infektion hoitoon.
TxGNN-malli ennustaa sen voivan tehota **monirauhasneoplasiaan (multiple endocrine neoplasia)**, mutta ennusteen tueksi ei ole toistaiseksi **yhtään kliinistä tutkimusta eikä julkaisua**.
Ennuste perustuu pelkästään laskennalliseen mallinnukseen.

---

## Pikakatsaus

| Kohde | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | HIV-infektiot |
| Ennustettu uusi käyttöaihe | Monirauhasneoplasia (multiple endocrine neoplasia) |
| TxGNN-ennusteen pistemäärä | 0,9982 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on perusteltu?

Maraviroki on CCR5-kemokiinireseptorin antagonisti. Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohtien ”Mechanism of Action” ja ”Microbiology” mukaan valmisteesta Maraviroc (epävirallinen käännös): ”Maraviroki on HIV-1:n vastainen viruslääke. […] Maraviroki kuuluu CCR5-koreseptorin antagonisteiksi kutsuttuun terapeuttiseen ryhmään. Maraviroki sitoutuu selektiivisesti solukalvolla olevaan ihmisen kemokiinireseptoriin CCR5 ja estää HIV-1:n gp120:n ja CCR5:n välisen vuorovaikutuksen, joka on välttämätön CCR5-trooppisen HIV-1:n pääsylle soluihin.” Englanninkielinen alkuteksti: "Maraviroc is an HIV-1 antiviral drug. […] Maraviroc is a member of a therapeutic class called CCR5 co-receptor antagonists. Maraviroc selectively binds to the human chemokine receptor CCR5 present on the cell membrane, preventing the interaction of HIV-1 gp120 and CCR5 necessary for CCR5-tropic HIV-1 to enter cells." ([DailyMed: Selzentry (maraviroc) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3c52dddd-0457-41cd-99e0-d30d4fd00ec5), versio 2023-11-10; haettu 2026-11-19).

Annettujen tietojen perusteella ei löydy tuettua mekanistista yhteyttä HIV-infektion ja monirauhasneoplasian välille. Korkea TxGNN-mallin (syväoppiminen) pistemäärä (0,9982) on ainoastaan laskennallinen ennuste, joka voi heijastaa mallin oppimia samankaltaisuuksia sairauksien välillä, ei biologista näyttöä.

### Muut ennustetut käyttöaiheet

Mallin muista ennusteista kaksi on mekanismin kannalta mielenkiintoisempia:

| Sija | Käyttöaihe | Pistemäärä | Näytön taso | Huomio |
|------|------|------|------|------|
| 3 | Primaarinen ihon T-solulymfooma | 0,9972 | L5 | Kemokiinireseptorit osallistuvat T-solujen kulkeutumiseen; ainoa julkaisu on yleiskatsaus ACKR1:stä, ei maravirokispesifinen |
| 10 | HER2-positiivinen rintasyöpä | 0,9922 | L4 | CCL5–CCR5-akseli voi välittää trastutsumabiresistenssiä (prekliininen tutkimus); CCR5:n salpaus on teoriassa mahdollinen tapa kumota resistenssi |

Muiden ennusteiden (aknen, lapsuusiän lupuksen, ihon B-solulymfooman, kandidiaasin, komplementti 4a -puutoksen ja sytomegaloviruksen) tueksi ei ole maravirokia koskevaa suoraa näyttöä.

---

## Kliiniset tutkimukset

Toistaiseksi ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Ensisijaiselle ennusteelle (monirauhasneoplasia) ei ole saatavilla kirjallisuutta.

Muita ennusteita koskevat julkaisut ovat epäsuoria:

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [37006247](https://pubmed.ncbi.nlm.nih.gov/37006247/) | 2023 | Katsaus | Frontiers in Immunology | ACKR1:n kohdentaminen syövässä ja muissa sairauksissa; ei maravirokispesifinen (ihon T-solulymfoomat) |
| [32404410](https://pubmed.ncbi.nlm.nih.gov/32404410/) | 2020 | Prekliininen | Molecular Cancer Therapeutics | Autokriininen CCL5 välittää trastutsumabiresistenssiä ERK-reitin kautta HER2-positiivisessa rintasyövässä |
| [25397464](https://pubmed.ncbi.nlm.nih.gov/25397464/) | 2014 | Kohorttitutkimus | Journal of the International AIDS Society | Synnynnäinen immuniteetti ja liukoiset markkerit hoidettua HIV:tä sairastavilla; epäsuora (CMV) |
| [21671545](https://pubmed.ncbi.nlm.nih.gov/21671545/) | 2011 | Katsaus | American Family Physician | HIV-lääkityksen yleiset haittavaikutukset; ei osoita hyötyä kandidiaasiin |

---

## Myyntilupatiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000811 | Celsentri | maraviroc | HIV Infections | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-maraviroc-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Celsentri-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000811), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> CELSENTRI-kalvopäällysteiset tabletit on tarkoitettu yhdistelmähoitoon muiden antiretroviraalisten lääkevalmisteiden kanssa jo aiemmin hoitoa saaneille aikuisille, ja vähintään 30 kg painaville lapsille ja nuorille, joilla on todettu vain CCR5-hakuisen HIV-1:n aiheuttama infektio (ks. kohdat 4.2 ja 5.1).

Lähde: [Celsentri — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/celsentri-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000811; valmistetiedot päivitetty 12/01/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-maraviroc-1 -->

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoitus- ja vasta-aihetietoja ei ollut saatavilla. Tutustu turvallisuustietoihin valmisteyhteenvedosta.

**Mahdolliset vasta-aiheet (tietämyskaavio PrimeKG, ei valmisteyhteenvedosta):** mm. maksasairaus, lääkeaineen aiheuttama maksavaurio, krooninen munuaissairaus ja loppuvaiheen munuaisten vajaatoiminta, sepelvaltimotauti, sydäninfarkti ja sydänlihaksen iskemia, ortostaattinen hypotensio, krooninen hepatiitti B- ja hepatiitti C -infektio sekä hemoglobinopatia.

**Lääkeyhteisvaikutukset:** Tietoja on yhteensä 93 yhteisvaikutuksesta. Tärkein löydös:
- **Merkittävä (Major):** klaritromysiini
- **Kohtalaisia (Moderate):** mm. aprepitantti, deksametasoni, simetidiini, kobisistaatti, flukonatsolia muistuttavat atsolit (klotrimatsoli, mikonatsoli), naltreksoni, prometatsiini ja rolapitantti

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu pelkästään TxGNN-malliin (taso L5), eikä tueksi ole kliinisiä tutkimuksia tai kirjallisuutta.
- HER2-positiivisen rintasyövän CCL5–CCR5-akseli on kiinnostavin tutkimushypoteesi (L4), mutta se on vasta prekliinisellä tasolla.

<!-- review:begin fi-lic-20261106-maraviroc-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ennuste perustuu pelkästään TxGNN-malliin (taso L5), eikä tueksi ole kliinisiä tutkimuksia tai kirjallisuutta. Lisäksi Celsentrin myyntilupa Suomessa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-maraviroc-1 -->

**Jatkotoimet:**
- Hankkia valmisteyhteenvedon turvallisuustiedot (varoitukset ja vasta-aiheet) Fimean sivuilta; tämä on edellytys turvallisuusarvioinnille.
- Täydentää vaikutusmekanismitiedot (esim. DrugBankista).
- Tehdä kohdennettu kirjallisuushaku monirauhasneoplasiasta ja CCR5-reitistä.
- Selvittää HER2-positiivisen rintasyövän tutkimushypoteesi prekliinisin kokein ennen kliinistä arviointia.
- Arvioida lääkkeen saatavuus Suomessa.

<!-- review:begin fi-lic-20261106-maraviroc-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Arvioida lääkkeen saatavuus Suomessa, koska myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-maraviroc-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi Celsentrin myyntilupa Suomessa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”koska myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Celsentri (EMEA/H/C/000811) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Selzentry (maraviroc) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3c52dddd-0457-41cd-99e0-d30d4fd00ec5) |
| 2026-12-25 | Celsentri-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Celsentri — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/celsentri-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

