---
layout: default
title: Delamanid
parent: Pelkkä mallin ennuste (L5)
nav_order: 136
evidence_level: L5
indication_count: 1
monitor_inn: "DELAMANID"
predicted_indications: ["allergic urticaria"]
last_modified_at: 2026-11-24
description: "Delamanid: ennustettu uusi käyttöaihe Allerginen nokkosihottuma (allergic urticaria) (näytön taso L5). Alkuperäinen käyttöaihe: Tuberculosis, Multidrug-Resistant"
---

# Delamanid
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **1** kpl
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

## Delamanidi: tuberkuloosilääke → allerginen nokkosihottuma (allergic urticaria)
{: .text-alpha }

## Yhteenveto

Delamanidi on monilääkeresistentin tuberkuloosin hoitoon tarkoitettu mykobakteerilääke. TxGNN-malli ennustaa sen mahdolliseksi käyttöaiheeksi **allergisen nokkosihottuman (allergic urticaria)**, mutta ennusteen tueksi ei ole kliinisiä tutkimuksia eikä suoraan delamanidia koskevaa kirjallisuutta. Ennustetta on pidettävä todennäköisesti virheellisenä positiivisena löydöksenä.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Tuberculosis, Multidrug-Resistant |
| Ennustettu uusi käyttöaihe | Allerginen nokkosihottuma (allergic urticaria) |
| TxGNN-ennustepistemäärä | 0,9956 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odotetaan) |

## Miksi ennuste voisi olla perusteltu?

ChEMBL-tietokantaan (EMBL-EBI) on kirjattu valmisteen Delamanid vaikutusmekanismiksi (epävirallinen käännös): ”Mycobacterium tuberculosis H37Rv:n estäjä”. Englanninkielinen alkuteksti: "Mycobacterium tuberculosis H37Rv inhibitor" ([ChEMBL CHEMBL218650 (delamanid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL218650), CC BY-SA 3.0; haettu 2026-11-20). Tiedetään, että delamanidi on mykobakteerien vastainen lääke, jota käytetään monilääkeresistentin tuberkuloosin hoidossa.

Tiedoista ei löydy uskottavaa mekanistista yhteyttä allergiseen nokkosihottumaan. Delamanidilla ei tunneta roolia IgE-välitteisissä tai syöttösolujen reiteissä. Alkuperäinen käyttöaihe (infektio) ja ennustettu käyttöaihe (allerginen ihoreaktio) ovat patofysiologisesti kaukana toisistaan. Korkea pistemäärä kuvaa mallin sisäistä ennustetta, ei kliinistä näyttöä.

## Kliininen tutkimusnäyttö

Tähän käyttöaiheeseen ei ole tällä hetkellä rekisteröityjä kliinisiä tutkimuksia.

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [38800261](https://pubmed.ncbi.nlm.nih.gov/38800261/) | 2024 | Tapausselostus ja kirjallisuuskatsaus | Cureus | Piperasilliini-tatsobaktaamin aiheuttama nokkosihottuma ja angioedeema. Julkaisu ei koske delamanidia, joten se ei tue ennustetta. |

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/002552 | Deltyba | Delamanid | Tuberculosis, Multidrug-Resistant | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

## Turvallisuusnäkökohdat

Turvallisuustiedot on tarkistettava valmisteyhteenvedosta. Lääkkeiden yhteisvaikutuksia ei löytynyt tätä raporttia varten kootuista tiedoista.

## Johtopäätös ja seuraavat askeleet

**Päätös: Hold (odotetaan)**

**Perustelut:**
- Ennusteelle ei ole kliinistä eikä suoraan relevanttia kirjallisuusnäyttöä, eikä mekanistista yhteyttä ole. Ainoa löydetty julkaisu koskee eri lääkettä. Näytön taso on L5.

**Etenemiseksi tarvitaan:**
- Delamanidin vaikutusmekanismin tiedot
- Valmisteyhteenvedon varoitukset ja vasta-aiheet
- Suoraan delamanidia ja nokkosihottumaa koskevaa prekliinistä tai kliinistä näyttöä. Ilman sitä jatkotutkimusta ei suositella.

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera); mallin ennusteita, näytön tasoja ja johtopäätöksiä ei kirjoitettu uudelleen.

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-20 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella ChEMBL-tietokannasta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [ChEMBL CHEMBL218650 (delamanid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL218650) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

