---
layout: default
title: Rilpivirine
parent: Pelkkä mallin ennuste (L5)
nav_order: 377
drugbank_id: DB08864
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "RILPIVIRINE"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Rilpivirine: ennustettu uusi käyttöaihe Feline acquired immunodeficiency syndrome (näytön taso L5). Alkuperäinen käyttöaihe: HIV Infections"
---

# Rilpivirine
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

## Rilpivirine: Feline acquired immunodeficiency syndrome
{: .text-alpha }

## Yhden lauseen yhteenveto

Rilpiviriini on ei-nukleosidirakenteinen käänteiskopioijaentsyymin estäjä (NNRTI), jota on käytetty HIV-infektion hoitoon.
TxGNN-malli ennustaa sen voivan tehota **kissan hankinnaiseen immuunikatoon (FIV)** erittäin korkealla pistemäärällä, mutta ennuste perustuu lähinnä malliin: kliinisiä kokeita on **0** ja suoraan aiheeseen liittyviä julkaisuja **1** (in vitro -tutkimus).

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | HIV Infections |
| Ennustettu uusi käyttöaihe | Feline acquired immunodeficiency syndrome |
| TxGNN-ennustepisteet | 0.9997 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 6/6) |
| Myyntilupien määrä | 6 (voimassa: 6) |
| Suositeltu päätös | Hold (odota) |

## Miksi ennuste on perusteltu?

Rilpiviriini estää HIV-1:n käänteiskopioijaentsyymiä (NNRTI). Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohtien ”Mechanism of Action” ja ”Microbiology” mukaan valmisteesta Rilpivirine (epävirallinen käännös): ”Rilpiviriini on viruslääke. […] Rilpiviriini on ihmisen immuunikatoviruksen tyyppi 1:n (HIV-1) diaryylipyrimidiinirakenteinen ei-nukleosidirakenteinen käänteiskopioijaentsyymin estäjä (NNRTI), joka estää HIV-1:n replikaatiota estämällä ei-kilpailevasti HIV-1:n käänteiskopioijaentsyymiä (RT). Rilpiviriini ei estä ihmisen solujen DNA-polymeraaseja α, β ja γ.” Englanninkielinen alkuteksti: "Rilpivirine is an antiviral drug. […] Rilpivirine is a diarylpyrimidine non-nucleoside reverse transcriptase inhibitor (NNRTI) of human immunodeficiency virus type 1 (HIV-1) and inhibits HIV-1 replication by non-competitive inhibition of HIV-1 reverse transcriptase (RT). Rilpivirine does not inhibit the human cellular DNA polymerases α, β and γ." ([DailyMed: Edurant (rilpivirine hydrochloride) prescribing information, Janssen Products, LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=03880372-2c68-45c6-a53a-f420c49541d6), versio 2025-08-28; haettu 2026-11-19). Tunnetun tiedon perusteella FIV:n käänteiskopioijaentsyymi on sukua HIV:n entsyymille, joten vaikutus on mekanistisesti mahdollinen.

NNRTI-yhdisteiden sitoutumistaskut kuitenkin eroavat lentivirusten välillä, joten tehoa ei voi olettaa. Ainoa löydetty julkaisu (2023) vertaa NNRTI-lääkkeitä biokemiallisesti ja rakenteellisesti FIV:n ja HIV:n entsyymeihin. Se on epäsuoraa, in vitro -tasoista näyttöä. Korkea TxGNN-pistemäärä heijastaa todennäköisesti samankaltaisuutta HIV-mekanismin kanssa eikä riippumatonta validointia.

Kyseessä on eläinlääkinnällinen käyttöaihe, joten se ei ole ihmisille suunnattu uudelleenkäyttömahdollisuus.

## Muut ennustetut käyttöaiheet (lyhyesti)

| Ennuste | Pisteet | Näytön taso | Huomio |
|------|------|------|------|
| Apinoiden immuunikatovirusinfektio (SIV) | 0.9997 | L4 | Prekliinistä makakitutkimusta (pitkävaikutteinen rilpiviriini, usein kabotegraviirin kanssa). Ei ihmisen kliininen kohde. |
| Neurokehityshäiriö (ataksinen kävely, puheen puuttuminen) | 0.9997 | L5 | Ei uskottavaa mekanistista yhteyttä, ei tutkimuksia. Mahdollinen graafiartefakti. |

## Kliininen tutkimusnäyttö

Ensisijaiselle ennusteelle (FIV) ei ole rekisteröityjä kliinisiä kokeita.

Synnynnäistä HIV:tä koskevassa ennusteessa löytyi yksi koe, jonka relevanssi on matala:

| Tutkimusnumero | Vaihe | Tila | Osallistujat | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT04340388](https://clinicaltrials.gov/study/NCT04340388) | Vaihe 4 | Valmistunut | 10 | Dolutegraviiriin siirtymisen vaikutus lihavuuteen ja sydän- ja verisuonitautiriskiin HIV-potilailla. Eri lääke ja eri tulosmuuttuja, joten merkitys on vähäinen. |

## Kirjallisuusnäyttö

Ensisijainen ennuste (FIV):

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [38031646](https://pubmed.ncbi.nlm.nih.gov/38031646/) | 2023 | In vitro -rakennetutkimus | Journal of Veterinary Science | Nevirapiinin, efavirentsin ja rilpiviriinin biokemiallinen ja rakenteellinen vertailu FIV:n ja HIV:n käänteiskopioijaentsyymiä vastaan. |

Muiden ennusteiden tukena olevaa kirjallisuutta (valikoima):

<!-- review:begin fi-lic-20261106-rilpivirine-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Yhteensä myyntilupia on 6, ja kaikki on peruutettu. Kuudes lupa (Eviplera, EMEA/H/C/002312) on myös peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-rilpivirine-1 -->

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [41225339](https://pubmed.ncbi.nlm.nih.gov/41225339/) | 2025 | Systemaattinen katsaus ja meta-analyysi | BMC Infectious Diseases | Kabotegraviirin turvallisuus raskauden aikana. |
| [36411596](https://pubmed.ncbi.nlm.nih.gov/36411596/) | 2023 | Kohortti/farmakokinetiikka | HIV Medicine | Raskaustulokset ja farmakokinetiikka pitkävaikutteisella kabotegraviiri/rilpiviriinilla altistuneilla. |
| [38864586](https://pubmed.ncbi.nlm.nih.gov/38864586/) | 2024 | Kohortti | AIDS | Uusien antiretroviraalilääkkeiden ensimmäisen raskauskolmanneksen altistus ja synnynnäiset poikkeavuudet. |
| [26438501](https://pubmed.ncbi.nlm.nih.gov/26438501/) | 2015 | Prekliininen eläinkoe (makaki) | Antimicrobial Agents and Chemotherapy | Pitkävaikutteisen rilpiviriinin valikoimien resistenttien varianttien vähäinen esiintyvyys SIV-makakeilla. |
| [41370971](https://pubmed.ncbi.nlm.nih.gov/41370971/) | 2026 | Prekliininen eläinkoe (makaki) | EBioMedicine | Pitkävaikutteisen kabotegraviiri/rilpiviriinin arviointi altistuksen jälkeisenä ehkäisynä. |
| [39632836](https://pubmed.ncbi.nlm.nih.gov/39632836/) | 2024 | Prekliininen eläinkoe (SHIV-makaki) | Nature Communications | SHIV-remissio makakeilla varhaisella hoidon aloituksella ja pitkävaikutteisella hoidolla. |
| [38703388](https://pubmed.ncbi.nlm.nih.gov/38703388/) | 2024 | Tapauskertomus | Clinical Infectious Diseases | Pitkävaikutteinen kabotegraviiri/rilpiviriini raskaana olevalla: rilpiviriinipitoisuudet 70–75 % matalammat, ei virologista epäonnistumista. |
| [41268510](https://pubmed.ncbi.nlm.nih.gov/41268510/) | 2025 | Tapauskertomus ja katsaus | Case Reports in Infectious Diseases | Virussuppressio säilyi koko raskauden ajan pitkävaikutteisella kabotegraviiri/rilpiviriinilla. |
| [37568163](https://pubmed.ncbi.nlm.nih.gov/37568163/) | 2023 | Tapauskertomus | AIDS Research and Therapy | Sydämensiirto HIV-potilaalla ja lääkeyhteisvaikutusten hallinta. |

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/002264 | Edurant | rilpivirine hydrochloride | HIV Infections | Voimassa |
| EMEA/H/C/002312 | Eviplera | emtricitabine; rilpivirine hydrochloride; tenofovir disoproxil fumarate | HIV Infections | Voimassa |
| EMEA/H/C/004156 | Odefsey | emtricitabine; rilpivirine hydrochloride; tenofovir alafenamide | HIV Infections | Voimassa |
| EMEA/H/C/004427 | Juluca | dolutegravir sodium; rilpivirine hydrochloride | HIV Infections | Voimassa |
| EMEA/H/C/005060 | Rekambys | rilpivirine | HIV Infections | Voimassa |
| EMEA/H/C/006491 | Emtricitabine / Rilpivirine / Tenofovir Alafenamide Viatris | emtricitabine; rilpivirine hydrochloride; tenofovir alafenamide fumarate | HIV Infections | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

<!-- review:begin fi-lsmpc-20261225-rilpivirine-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Edurant-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/002264), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> EDURANT, yhdistelmänä muiden antiretroviruslääkkeiden kanssa, on tarkoitettu ihmisen tyypin 1 immuunikatovirusinfektion (HIV-1-infektion) hoitoon aikuisille ja vähintään 25 kg:n painoisille pediatrisille potilaille, joilla ei tiedetä olevan mutaatioita, jotka liittyvät resistenssiin ei- nukleosidirakenteisten käänteiskopioijaentsyymin estäjien luokkaan kuuluville lääkkeille (NNRTI- lääkkeille), ja joiden viruskuorma on ≤ 100 000 HIV-1 RNA -kopiota/ml (ks. kohdat 4.4 ja 5.1).
> Genotyyppisen resistenssimäärityksen tulisi ohjata EDURANTin käyttöä (ks. kohdat 4.4 ja 5.1).

Lähde: [Edurant — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/edurant-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/002264; valmistetiedot päivitetty 11/04/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-rilpivirine-1 -->

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoituksia ja vasta-aiheita ei ollut tämän raportin aineistossa saatavilla, joten niihin tulee perehtyä valmisteyhteenvedosta.

- **Tietämyskannan (TxGNN/PrimeKG) vasta-aiheet** (eivät ole valmisteyhteenvedon tekstiä): pitkä QT -oireyhtymä (myös synnynnäinen), torsades de pointes, maksan vajaatoiminta ja maksasairaus, munuaissairaus, krooninen hepatiitti B, rasvamaksa ja NASH, laktaattiasidoosi, Fanconin oireyhtymä, hypofosfatemia, osteomalasia, riisitauti, lihavuus ja sappirakon sairaus.
- **Lääkeyhteisvaikutukset:** haettu 100 yhteisvaikutusta. Merkittävimpiä (Major) ovat mm. famotidiini, ranitidiini, simetidiini, omepratsoli, esomepratsoli, rabepratsoli, deksalansopratsoli (mahahapon eritystä vähentävät lääkkeet), deksametasoni, disapridi ja dolasetroni. Kohtalaisia (Moderate) ovat mm. loperamidi, aprepitantti, klaritromysiini, klotrimatsoli, magnesiumoksidi, alumiinihydroksidi ja kalsiumkarbonaatti.

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennuste perustuu pääosin malliin. Tukena on vain yksi in vitro -tutkimus, kliinisiä kokeita ei ole ja käyttöaihe on eläinlääkinnällinen.

<!-- review:begin fi-lic-20261106-rilpivirine-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Tukena on vain yksi in vitro -tutkimus, kliinisiä kokeita ei ole ja käyttöaihe on eläinlääkinnällinen. Rilpiviriinin myyntiluvat Suomessa on lisäksi peruutettu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-rilpivirine-2 -->

**Eteenpäin siirtyminen edellyttää:**
- Rilpiviriinin vaikutusmekanismitietojen täydentämistä
- Valmisteyhteenvedon turvallisuustietojen hankkimista (Fimea)
- Rilpiviriinin tehon vahvistamista FIV-käänteiskopioijaentsyymiä vastaan (in vitro ja eläinkokeet) sekä eläinlääkinnällisen kehityspolun ja annosmuodon arviointia
- Synnynnäisen HIV:n osalta rilpiviriinispesifistä tietoa vastasyntyneistä ja imeväisistä, sillä nykyinen näyttö koskee pääosin kabotegraviiri/rilpiviriini-yhdistelmää raskauden aikana

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Yhteensä myyntilupia on 6, ja kaikki on peruutettu. Kuudes lupa (Eviplera, EMEA/H/C/002312) on myös peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Rilpiviriinin myyntiluvat Suomessa on lisäksi peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 5 myyntilupaa (Edurant (EMEA/H/C/002264), Rekambys (EMEA/H/C/005060), Juluca (EMEA/H/C/004427), Emtricitabine / Rilpivirine / Tenofovir Alafenamide Viatris (EMEA/H/C/006491), Odefsey (EMEA/H/C/004156)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Edurant (rilpivirine hydrochloride) prescribing information, Janssen Products, LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=03880372-2c68-45c6-a53a-f420c49541d6) |
| 2026-12-25 | Edurant-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Edurant — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/edurant-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

