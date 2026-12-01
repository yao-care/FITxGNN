---
noindex: true
sitemap: false
layout: default
title: Azilsartan Medoxomil
parent: Pelkkä mallin ennuste (L5)
nav_order: 65
evidence_level: L5
indication_count: 0
last_modified_at: 2026-11-12
predicted_indications: []
---

# Azilsartan Medoxomil
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **0** kpl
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

## Azilsartan-medoksoomiili: Uudelleenkäyttöarviointi — riittämätön tieto jatkamiseen
{: .text-alpha }

## Yhden lauseen yhteenveto

Azilsartan-medoksoomiili (DrugBank: DB08822) on lääkekandidaatti, jota arvioidaan tällä hetkellä sen uudelleenkäyttöpotentiaalin osalta. Evidence Pack -paketissa ei ole **TxGNN-ennusteita** ja siinä on kaksi ratkaisematonta kriittistä tietoaukkoa — toimintamekanismi ja turvallisuusvaroitukset — mikä tekee täydellisen arvioinnin mahdottomaksi tässä vaiheessa.
**Tämä arviointi pidätetään tietojen korjaamisen odottamiseksi.**

---

## Nopea yleiskatsaus

| Kohde | Sisältö |
|-------|---------|
| Alkuperäinen lääkeindikaatio | Ei saatavilla nykyisistä tiedoista |
| Ennustettu uusi lääkeindikaatio | Ei ennusteita luotu |
| TxGNN-ennustepistemäärä | — |
| Näyttötaso | — |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | **Pidätys** |

---

## Miksi arviointia ei voi suorittaa

Nykyisessä Evidence Pack -paketissa ei ole saatavilla toimintamekanismin tietoja — tämä on merkitty **korkean vakavuusasteen tietoauk­kona (DG002)**. Ilman MOA-tietoja ei voi luoda mekanistista perustelua, joka yhdistäisi azilsartan-medoksoomiilia mihin tahansa kandidaattiindikaatioon.

Lisäksi TxGNN-ennuste-pipeline ei ole luonut mitään uudelleenkäyttöehdokkaita tälle lääkkeelle (`predicted_indications` on tyhjä). Ilman vähintään yhtä ennustettua indikaatiota tämän raportin ydinanalyysirunko — mekanistinen uskottavuus, kliiniset tutkimukset, kirjallisuustuki — ei ole tavoitetta arvioida.

Myöskään alkuperäisen indikaation tietoja ei ole Evidence Pack -paketissa, mikä estää terapeuttisen perusvertailun. Kaksi tietoaukkoa estävät tällä hetkellä edistymisen:

| Aukon tunnus | Kohde | Vakavuus | Vaikutus |
|--------------|-------|----------|---------|
| DG001 | Pakkausseloste-varoitukset ja vasta-aiheet | **Estävä** | Ei voi siirtyä S1-turvallisuusseulontaan |
| DG002 | Toimintamekanismi (MOA) | **Korkea** | Ei voi suorittaa mekanistisen relevanssin analyysia |

---

## Turvallisuushuomiot

Katso turvallisuustiedot pakkausselosteesta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Pidätys**

**Perustelut:**
Tälle kandidaatille ei ole luotu TxGNN-uudelleenkäyttöennusteita, ja kaksi kriittistä tietoaukkoa — turvallisuusvaroitukset/vasta-aiheet (Estävän vakavuusasteen) ja toimintamekanismi (Korkean vakavuusasteen) — ovat edelleen ratkaisematta. Merkityksellistä lääkkeen uudelleenkäyttöarviointia ei voida tuottaa tämän Evidence Pack -paketin nykyisestä tilasta.

**Jatkamiseksi tarvitaan seuraavaa:**
- **[Estävä — DG001]** Lataa ja jäsennä pakkausseloste-PDF keskeisten varoitusten ja vasta-aiheisten purkamiseksi
- **[Korkea — DG002]** Hae DrugBank-API:sta toimintamekanismin tiedot DB08822:lle
- **[Vaadittu]** Suorita TxGNN-ennuste-pipeline uudelleen DB08822:lle uudelleenkäyttöehdokkaiden tuottamiseksi
- **[Vaadittu]** Luo Evidence Pack kokonaisuudessaan uudelleen (tavoite v5), kun kaikki lähtötiedot ovat saatavilla, ja lähetä sitten uudelleen arviointia varten

<!-- review:begin fi-lic-20261106-azilsartan_medoxomil-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”**[Estävä — DG001]** Lataa ja jäsennä pakkausseloste-PDF TFDA-verkkosivustolta keskeisten varoitusten ja vasta-aiheisten purkamiseksi” Poistettu: Taiwanin mallipohjasta (TFDA) jäänyt teksti, joka ei koske tätä sivua. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-azilsartan_medoxomil-1 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen.

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”TFDA-verkkosivustolta” | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „&#124; Hyväksyntöjen määrä &#124; 0 &#124;“ → „(poistettu)“ | Korjattu | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |

<!-- review:end log -->

## Vastuuvapauslauseke

<!-- review:begin fi-lic-20261201s-azilsartan_medoxomil-1 -->

> **Tarkistuskorjaus (2026-12-01)**: Alun perin tässä luki: ”Hyväksyntöjen määrä / 0” Kiinteät myyntilupien määrät ja tilat poistettiin (tarkistus 2026-12-01), koska ne muuttuvat EMA:n viikoittain päivittyvien tietojen mukana; ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Kansallisia myyntilupia (Fimea) ei ole näissä tiedoissa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261201s-azilsartan_medoxomil-1 -->

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

