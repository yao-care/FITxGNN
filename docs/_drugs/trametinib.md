---
layout: default
title: Trametinib
parent: Pelkkä mallin ennuste (L5)
nav_order: 449
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Trametinib: ennustettu uusi käyttöaihe Choroideremia (sijalla 1). Käytännössä merkityksellisin vaihtoehto: e… (näytön taso L5). Alkuperäinen käyttöaihe: Melanooma"
monitor_inn: "TRAMETINIB"
predicted_indications: ["choroideremia"]
---

# Trametinib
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

## Trametinibi: choroideremia – ennuste ei ole biologisesti perusteltu
{: .text-alpha }

## Yhden lauseen yhteenveto

Trametinibi on MEK1/2-estäjä, jota käytetään melanooman hoitoon. TxGNN-malli ennustaa sen tehoavan **choroideremiaan** (korkein pistemäärä), mutta tälle ennusteelle ei ole kliinistä tai kirjallisuusnäyttöä (**0 kliinistä tutkimusta ja 0 julkaisua**). Vahvin näyttö liittyy sen sijaan toiseksi sijoittuneeseen ennusteeseen, **ei-ihomelanoomaan**, jota tukee **10 kliinistä tutkimusta**. Mitään julkaisua ei ole haettu tälle kohteelle.

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Melanooma |
| Ennustettu uusi käyttöaihe | Choroideremia (sijalla 1). Käytännössä merkityksellisin vaihtoehto: ei-ihomelanooma (sijalla 2) |
| TxGNN-ennustepisteet | 0,9931 (choroideremia) |
| Näytön taso | L5 (choroideremia); L2 (ei-ihomelanooma) |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (choroideremia); Proceed with Guardrails (ei-ihomelanooma) |

## Miksi ennuste on perusteltu (tai ei)?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Trametinib (epävirallinen käännös): ”Trametinibi on mitogeeniaktivoidun solunulkoisen signaalin säätelemän kinaasi 1:n (MEK1) ja MEK2:n aktivaation sekä MEK1- ja MEK2-kinaasiaktiivisuuden palautuva estäjä. MEK-proteiinit ovat solunulkoisen signaalin säätelemän kinaasin (ERK) reitin ylävirran säätelijöitä, ja tämä reitti edistää solujen proliferaatiota.” Englanninkielinen alkuteksti: "Trametinib is a reversible inhibitor of mitogen-activated extracellular signal-regulated kinase 1 (MEK1) and MEK2 activation and of MEK1 and MEK2 kinase activity. MEK proteins are upstream regulators of the extracellular signal-related kinase (ERK) pathway, which promotes cellular proliferation." ([DailyMed: Mekinist (trametinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0002ad27-779d-42ab-83b5-bc65453412a1), versio 2026-05-07; haettu 2026-11-20). Tunnetun tiedon perusteella trametinibi on allosteerinen MEK1/2-estäjä (kohteet MAP2K1 ja MAP2K2), ja sen teho BRAF V600 -mutaatiopositiivisessa melanoomassa on osoitettu yhdistelmänä dabrafenibin kanssa.

**Choroideremia:** Tauti on X-kromosomaalinen verkkokalvon rappeumasairaus, jonka aiheuttaa CHM (REP1) -geenin toiminnan menetys. Sillä ei ole tunnettua yhteyttä MAPK/MEK-reitin riippuvuuteen. Korkea pistemäärä (0,9931) on todennäköisesti verkon etenemisen tuottama artefakti, eikä sitä tule pitää biologisena tukena.

**Ei-ihomelanooma:** Limakalvo-, uvea- ja muiden sijaintien melanoomissa on BRAF- tai NRAS-ohjautuvia MAPK-aktiivisia alaryhmiä, joten MEK:n esto on mekanistisesti uskottavaa. Uveamelanooman taustalla ovat pääosin GNAQ/GNA11-muutokset ja niiden alavirran MAPK-signalointi, mikä tukee MEK-estäjäyhdistelmiä. Hyväksytty ihomelanooman käyttöaihe (BRAF V600, yhdessä dabrafenibin kanssa) antaa läheisen biologisen esikuvan. Näyttö on kuitenkin alatyypeittäin heterogeenista ja enimmäkseen pieniä tai varhaisen vaiheen tutkimuksia.

Muut ennustetut kohteet (epiteloidisoluinen, silmäluomen, kivespussin, amelanoottinen, akraalinen lentiginoosi-, lentigo maligna -, pinnallisesti leviävä ja ilmapallosolumelanooma) ovat melanooman histologisia tai sijaintiin perustuvia muunnelmia. Niiden perustelu nojaa pitkälti yleiseen BRAF/MEK-melanoomabiologiaan.

## Kliininen tutkimusnäyttö

Näyttö koskee ennustetta "ei-ihomelanooma" (choroideremialle ei ole tutkimuksia).

| Tutkimusnumero | Vaihe | Tila | Osallistujia | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT02296112](https://clinicaltrials.gov/study/NCT02296112) | Vaihe 2 | Valmistunut | 9 | Trametinibi melanoomassa, jossa BRAF non-V600 -mutaatio; suoraan relevantti, mutta hyvin pieni aineisto |
| [NCT02872259](https://clinicaltrials.gov/study/NCT02872259) | Vaihe 1/2 | Valmistunut | 74 | BGB324 yhdessä pembrolitsumabin tai dabrafenibin/trametinibin kanssa; trametinibin osuutta vaikea erottaa |
| [NCT04439292](https://clinicaltrials.gov/study/NCT04439292) | Vaihe 2 | Aktiivinen, ei rekrytoi | 44 | NCI-MATCH H: dabrafenibi + trametinibi BRAF V600 -mutaatiokasvaimissa (ei melanoomaa); kasvainriippumaton, tukee mekanismia |
| [NCT02974725](https://clinicaltrials.gov/study/NCT02974725) | Vaihe 1 | Keskeytetty | 241 | LXH254-yhdistelmät (mm. trametinibi) NRAS-mutaatiomelanoomassa ja keuhkosyövässä; trametinibispesifinen signaali epäselvä |
| [NCT05907304](https://clinicaltrials.gov/study/NCT05907304) | Vaihe 1 | Aktiivinen, ei rekrytoi | 86 | Naporafenibi + trametinibi RAS Q61X -kasvaimissa; varhaisen vaiheen turvallisuus- ja tehotieto |
| [NCT03944356](https://clinicaltrials.gov/study/NCT03944356) | Ei sovellettavissa | Valmistunut | 232 | Adjuvanttinen dabrafenibi + trametinibi melanoomassa, havainnointitutkimus; pääosin ihopopulaatio |
| [NCT03340506](https://clinicaltrials.gov/study/NCT03340506) | Vaihe 4 | Rekrytoi | 100 | Pitkäaikaisturvallisuuden jatkotutkimus; ei tehotietoa tälle käyttöaiheelle |
| [NCT02410863](https://clinicaltrials.gov/study/NCT02410863) | Vaihe 2 | Keskeytetty | 10 | Biopsiaohjattu kohdennetun hoidon optimointi; vähän tulkittavaa dataa |
| [NCT02416232](https://clinicaltrials.gov/study/NCT02416232) | Ei sovellettavissa | Ei enää saatavilla | Ei tiedossa | Laajennettu saatavuusohjelma; ei tehonäyttöä |
| [NCT05275374](https://clinicaltrials.gov/study/NCT05275374) | Vaihe 1/2 | Ei vielä rekrytoi | 221 | XP-102 + trametinibi BRAF V600 -kasvaimissa; ei vielä tuloksia |

Lisäksi tutkimus [NCT07440290](https://clinicaltrials.gov/study/NCT07440290) (vaihe 2/3, rekrytoi, 30 osallistujaa) arvioi dabrafenibi–trametinibiyhdistelmää BRAF V600 -mutaatiopositiivisissa syövissä; relevanssiarviota ei ole vielä tehty.

## Kirjallisuusnäyttö

Choroideremialle, ei-ihomelanoomalle ja kivespussin sekä ilmapallosolumelanoomalle ei löytynyt kirjallisuutta. Alla on muille ennustetuille melanoomamuunnelmille haettu kirjallisuus.

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|---------|-----|------|------|---------|
| [40853557](https://pubmed.ncbi.nlm.nih.gov/40853557/) | 2025 | Katsaus | JAMA | Yleiskatsaus ihomelanoomaan; ilmaantuvuus kasvanut selvästi vuodesta 1975 |
| [31361915](https://pubmed.ncbi.nlm.nih.gov/31361915/) | 2020 | Tapausselostus ja katsaus | Clin Exp Dermatol | Kaksi BRAF-mutatoitunutta sidekalvomelanoomaa (epiteloidisolutyyppi); hoitona vemurafenibi |
| [31747798](https://pubmed.ncbi.nlm.nih.gov/31747798/) | 2019 | Tapausselostus ja katsaus | J Investig Med High Impact Case Rep | Kyynelpussin melanooma, 15 japanilaispotilasta |
| [41209431](https://pubmed.ncbi.nlm.nih.gov/41209431/) | 2026 | Tapausselostus | Oncol Lett | Yhdistetty BRAF/MEK-esto BRAF-mutatoituneiden aivometastaasien hoidossa raskauden aikana |
| [37756677](https://pubmed.ncbi.nlm.nih.gov/37756677/) | 2025 | Tapausselostus | Retinal Cases Brief Rep | Suonikalvon etäpesäkkeen ja subretinaalisen nesteen nopea ja täydellinen väistyminen kohdennetun yhdistelmähoidon jälkeen |
| [41310270](https://pubmed.ncbi.nlm.nih.gov/41310270/) | 2025 | Tapausselostus | Child's Nerv Syst | Harvinainen lapsen keskushermoston amelanoottinen melanooma; kuvantamisen sudenkuopat |
| [42583475](https://pubmed.ncbi.nlm.nih.gov/42583475/) | 2026 | Tapausselostus | Ann Med Surg | Varhain metastasoitunut BRAF V600E -melanooma ilman tunnettua primaarikasvainta |

## Myyntitiedot Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/002643 | Mekinist | trametinib | Melanoma | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-trametinib-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Mekinist-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/002643), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Melanooma
> Trametinibi on tarkoitettu joko ainoana lääkkeenä tai yhdessä dabrafenibin kanssa BRAF V600 - mutaatiopositiivisen melanooman hoitoon aikuisille ja vähintään 12-vuotiaille nuorille, joiden tauti on metastasoitunut tai jos kasvain ei ole kirurgisesti poistettavissa (ks. kohdat 4.4 ja 5.1).

Lähde: [Mekinist — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/mekinist-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/002643; valmistetiedot päivitetty 22/05/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-trametinib-1 -->

## Sytotoksisuus

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Kohdennettu hoito (MEK-estäjä) |
| Luuydinsuppression riski | Tarkempia tietoja ei ole saatavilla; ks. valmisteyhteenveto |
| Oksettavuusluokitus | Ks. valmisteyhteenveto |
| Seurantaparametrit | Ks. valmisteyhteenveto |
| Käsittelysuojaus | Ks. valmisteyhteenveto |

## Turvallisuusnäkökohdat

**Lääkkeiden yhteisvaikutukset:** Yhteensä 17 kirjattua merkintää, joista 15 on luokiteltu keskivaikeiksi (Moderate). Keskivaikeat yhteisvaikutukset koskevat seuraavia lääkeaineita: fostamatinibi, elagolix, apalutamidi, brigatinibi, dabrafenibi, enkorafenibi, isavukonatsoni, lasmiditaani, midostauriini, sarekykliini, entsalutamidi, erdafitinibi, gilteritinibi, idelalisibi ja tukatinibi. Kaksi muuta merkintää kuvaa lääkeaineen farmakologisia kohteita (MAP2K1 ja MAP2K2).

Muuta turvallisuustietoa varten katso valmisteyhteenveto.

## Johtopäätös ja seuraavat vaiheet

**Päätös:**
- **Choroideremia: Hold**
- **Ei-ihomelanooma: Proceed with Guardrails**

**Perustelut:**
- Choroideremian ennuste on todennäköisesti tilastollinen artefakti: näyttöä ei ole, eikä tunnettua MEK-yhteyttä. Ei-ihomelanoomalle on useita vaiheen 1–2 tutkimuksia ja mekanistisesti uskottava peruste, mutta tutkimukset ovat pieniä ja heterogeenisia.

<!-- review:begin fi-lic-20261106-trametinib-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Ei-ihomelanoomalle on useita vaiheen 1–2 tutkimuksia ja mekanistisesti uskottava peruste, mutta tutkimukset ovat pieniä ja heterogeenisia. Suomessa trametinibin ainoa myyntilupa on peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-trametinib-1 -->

**Jatkotoimiin tarvitaan:**
- Valmisteyhteenvedon varoitusten ja vasta-aiheiden selvitys (Fimean verkkosivusto), koska turvallisuusseulontaa ei voi viedä loppuun ilman niitä
- Vaikutusmekanismitiedon täydentäminen (esim. DrugBank)
- Suomen myyntilupatilanteen ja saatavuuden selvitys
- Alatyyppikohtainen tehonäyttö (mutaatiostatuksen mukaan valikoidut potilaat) ei-ihomelanoomassa
- Lääkeyhteisvaikutusten arviointi, erityisesti BRAF-estäjien ja CYP-entsyymeihin vaikuttavien lääkkeiden osalta

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Suomessa trametinibin ainoa myyntilupa on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Mekinist (EMEA/H/C/002643) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-20 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Mekinist (trametinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0002ad27-779d-42ab-83b5-bc65453412a1) |
| 2026-12-25 | Mekinist-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Mekinist — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/mekinist-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

