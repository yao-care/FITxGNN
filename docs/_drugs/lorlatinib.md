---
layout: default
title: Lorlatinib
parent: Pelkkä mallin ennuste (L5)
nav_order: 271
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Lorlatinib: ennustettu uusi käyttöaihe Ientiehytkasvainen fibromatoosi (fibromatosis, gingival) (näytön taso L5). Alkuperäinen käyttöaihe: Ei-pienisoluinen keuhkosyöpä (NSCLC)"
monitor_inn: "LORLATINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "pulmonary sulcus neoplasm", "lung germ cell tumor", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Lorlatinib
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **9** kpl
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

## Lorlatinibi: Ei-pienisoluisen keuhkosyövän hoidosta ehdotettuun uuteen käyttöaiheeseen (ientiehytkasvainen fibromatoosi)
{: .text-alpha }

## Yhden lauseen yhteenveto

Lorlatinibi on ALK/ROS1-tyrosiinikinaasin estäjä, jota on alun perin käytetty ei-pienisoluisen keuhkosyövän (NSCLC) hoitoon.
TxGNN-malli ennustaa sen voivan tehota ensisijaisesti kohteeseen **ientiehytkasvainen fibromatoosi (fibromatosis, gingival)**, mutta ennusteen tueksi ei ole **yhtään kliinistä tutkimusta eikä julkaisua**. Ennuste on puhtaasti laskennallinen.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Ei-pienisoluinen keuhkosyöpä (NSCLC) |
| Ennustettu uusi käyttöaihe | Ientiehytkasvainen fibromatoosi (fibromatosis, gingival) |
| TxGNN-ennusteen pistemäärä | 0,9981 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste voisi olla perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Lorlatinib (epävirallinen käännös): ”Loratinibi on kinaasin estäjä, jolla on in vitro -aktiivisuutta ALK:ta ja ROS1:tä sekä TYK1:tä, FER:ää, FPS:ää, TRKA:ta, TRKB:tä, TRKC:tä, FAK:ta, FAK2:ta ja ACK:ta vastaan. Loratinibilla osoitettiin in vitro -aktiivisuutta useita ALK-entsyymin mutanttimuotoja vastaan, mukaan lukien joitakin mutaatioita, joita on havaittu kasvaimissa taudin edetessä kritsotinibihoidon ja muiden ALK:n estäjien käytön aikana.” Englanninkielinen alkuteksti: "Lorlatinib is a kinase inhibitor with in vitro activity against ALK and ROS1 as well as TYK1, FER, FPS, TRKA, TRKB, TRKC, FAK, FAK2, and ACK. Lorlatinib demonstrated in vitro activity against multiple mutant forms of the ALK enzyme, including some mutations detected in tumors at the time of disease progression on crizotinib and other ALK inhibitors." ([DailyMed: Lorbrena (lorlatinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2b34d62d-e02a-4af3-bc0d-1571dd4ee76d), versio 2026-06-26; haettu 2026-11-19). Tunnetun tiedon perusteella lorlatinibi on kolmannen sukupolven aivoihin läpäisevä ALK/ROS1-tyrosiinikinaasin estäjä, jonka teho ALK-positiivisessa NSCLC:ssä on osoitettu.

Ientenfibromatoosi on hyvänlaatuinen sidekudoksen liikakasvu, eikä aineiston perusteella ole tunnistettu mitään ALK-ohjautuvaa patologiaa, joka yhdistäisi sen lorlatinibin vaikutuskohteeseen. Mekanistista yhteyttä ei ole havaittu. Korkea pistemäärä (0,9981) tulee TxGNN-mallista (syväoppiminen) ja voi heijastaa mallin oppimia samankaltaisuuksia toisiinsa liittyvien sairauksien välillä, ei biologista näyttöä.

Muiden korkeimmalle sijoittuneiden ennusteiden (mm. keuhkon fibrooma, keuhkon hamartooma, keuhkon hilusalueen karsinooma) kohdalla ennusteet liittyvät todennäköisesti lääkkeen hyväksyttyyn keuhkosyöpäkäyttöaiheeseen. Ne eivät ole itsenäisiä uusia käyttöaiheita.

---

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Tällä hetkellä ei ole aiheeseen liittyvää kirjallisuutta ientiehytkasvaimisen fibromatoosin osalta.

Muista ennustetuista kohteista on kirjallisuutta, mutta se ei tue ensisijaista ennustetta:

| Ennustettu kohde | Keskeinen kirjallisuus | Arvio |
|------|------|------|
| Keuhkon hilusalueen karsinooma | [37934724](https://pubmed.ncbi.nlm.nih.gov/37934724/) (2023, tapausselostus): neoadjuvantti lorlatinibi tuotti patologisen täydellisen vasteen ALK-positiivisessa keuhkosyövässä | Yksittäinen tapaus; päällekkäinen nykyisen NSCLC-käyttöaiheen kanssa |
| Hyvänlaatuinen keuhkokasvain | [33207094](https://pubmed.ncbi.nlm.nih.gov/33207094/) (2020, RCT, NEJM), [38819031](https://pubmed.ncbi.nlm.nih.gov/38819031/) (2024) ja [42217582](https://pubmed.ncbi.nlm.nih.gov/42217582/) (2026): vaiheen 3 CROWN-tutkimus, lorlatinibi vs. kritsotinibi | Näyttö koskee jo hyväksyttyä pahanlaatuista käyttöaihetta, ei hyvänlaatuisia kasvaimia |
| Keuhkon itusolukasvain | [37012551](https://pubmed.ncbi.nlm.nih.gov/37012551/) (2023, vaiheen 1 tutkimus): lorlatinibi ALK-ohjautuvassa neuroblastoomassa | Ei koske keuhkon itusolukasvainta; tukee ALK-ohjautuvia syöpiä yleisesti |

---

## Myyntitiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004646 | Lorviqua | Lorlatinib | Carcinoma, Non-Small-Cell Lung | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-lorlatinib-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Lorviqua-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004646), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Lorviqua on tarkoitettu monoterapiana anaplastinen lymfoomakinaasi (ALK) -positiivisen edenneen ei-pienisoluisen keuhkosyövän (NSCLC) hoitoon aikuispotilaille, joita ei ole aikaisemmin hoidettu ALK-estäjällä.
> Lorviqua on tarkoitettu monoterapiana ALK-positiivisen edenneen ei-pienisoluisen keuhkosyövän hoitoon aikuispotilaille, joiden sairaus on edennyt

Lähde: [Lorviqua — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/lorviqua-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004646; valmistetiedot päivitetty 03/07/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-lorlatinib-1 -->

## Sytotoksisuus

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Kohdennettu hoito (ALK/ROS1-tyrosiinikinaasin estäjä) |
| Luuydinsuppression riski | Tarkempia tietoja ei ole saatavilla; katso valmisteyhteenvedon varoitukset ja varotoimet |
| Oksentelua aiheuttavuus | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Seurantakohteet | Veriarvot, maksan ja munuaisten toiminta sekä rasva-arvot (kirjallisuudessa raportoitu hyperlipidemia) |
| Käsittelysuojaus | Katso valmisteyhteenvedon varoitukset ja varotoimet |

---

## Turvallisuusnäkökohdat

- **Lääkeyhteisvaikutukset**: Yhteisvaikutuksia on kirjattu yhteensä 100. Aineistossa luetelluista merkittävimpiä (vakavuusluokka "Major") ovat:
  - deksametasoni
  - klaritromysiini

  Lisäksi kirjattu useita keskivaikeita (Moderate) yhteisvaikutuksia, mm. hydrokortisoni, bupropioni, aprepitantti, morfiini, simetidiini, betametasoni, triamsinoloni sekä useat diabeteslääkkeet (esim. dapagliflotsiini, empagliflotsiini, linagliptiini, glimepiridi).
- **Kirjallisuudesta nousseet turvallisuussignaalit**: hyperlipidemia ja dyslipidemia, lorlatinibiin liittyvä akuutti hengitysvaikeusoireyhtymä (ARDS), Sweetin oireyhtymä sekä keuhkotoksisuus samanaikaisessa käytössä anti-GD2-vasta-aineen kanssa.

Muiden varoitusten ja vasta-aiheiden osalta katso valmisteyhteenveto.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennusteella on korkea laskennallinen pistemäärä, mutta ei kliinistä eikä kirjallista näyttöä, eikä mekanistista yhteyttä ALK/ROS1-estoon.

<!-- review:begin fi-lic-20261106-lorlatinib-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ennusteella on korkea laskennallinen pistemäärä, mutta ei kliinistä eikä kirjallista näyttöä, eikä mekanistista yhteyttä ALK/ROS1-estoon. Myyntilupa Suomessa on lisäksi peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-lorlatinib-1 -->

**Eteenpäin siirtymiseksi tarvitaan:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden hankkiminen ja läpikäynti (estää tällä hetkellä turvallisuusseulonnan)
- Yksityiskohtaiset vaikutusmekanismitiedot (MOA)
- Biologisen perusteen selvittäminen ALK/ROS1-signaloinnin roolista ientiehytkasvaimisessa fibromatoosissa
- Prekliiniset tutkimukset ennen kliinisiä suunnitelmia
- Vaihtoehtoisesti ALK-ohjautuvien syöpien (esim. neuroblastooma) tarkastelu realistisempana uudelleenkäyttösuuntana

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Myyntilupa Suomessa on lisäksi peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Lorviqua (EMEA/H/C/004646) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Lorbrena (lorlatinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2b34d62d-e02a-4af3-bc0d-1571dd4ee76d) |
| 2026-12-25 | Lorviqua-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Lorviqua — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/lorviqua-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

