---
layout: default
title: Caplacizumab
parent: Pelkkä mallin ennuste (L5)
nav_order: 98
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "CAPLACIZUMAB"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "hemophilia", "platelet-type bleeding disorder"]
description: "Caplacizumab: ennustettu uusi käyttöaihe Verihiutaleiden primaarinen vapautumishäiriö (primary release disorder of platelets) (näytön taso L5). Alkuperäinen käyttöaihe: Purpura, Thrombotic Thrombocyt…"
---

# Caplacizumab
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

## Caplacizumab: Verihiutaleiden primaarinen vapautumishäiriö (primary release disorder of platelets)
{: .text-alpha }

## Yhden lauseen yhteenveto

Kaplasitsumabi on anti-vWF-nanovasta-aine, jota käytetään alun perin tromboottisen trombosytopeenisen purppuran (TTP) hoitoon.
TxGNN-malli ennustaa sen sopivan ensisijaisesti indikaatioon **verihiutaleiden primaarinen vapautumishäiriö**, mutta tälle ennusteelle ei ole kliinistä eikä kirjallista näyttöä (**0 kliinistä tutkimusta ja 0 julkaisua**).
Vahva näyttö koskee vain alkuperäistä TTP-käyttöaihetta (7 kliinistä tutkimusta ja 20 julkaisua), joka ei ole varsinaista lääkkeen uudelleenkäyttöä.

---

## Pikayhteenveto

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Purpura, Thrombotic Thrombocytopenic |
| Ennustettu uusi käyttöaihe | Verihiutaleiden primaarinen vapautumishäiriö (primary release disorder of platelets) |
| TxGNN-ennustepisteet | 1,0000 |
| Näytön taso | L5 (uusi käyttöaihe); alkuperäisen TTP-käyttöaiheen näyttö L1 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 1/1) |
| Myyntilupien määrä | 1 (voimassa: 1) |
| Suositeltu päätös | Hold (odota) |

---

## Miksi ennuste on (tai ei ole) perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Caplacizumab (epävirallinen käännös): ”Kaplasitsumabi-yhdp kohdistuu vWF:n A1-domeeniin ja estää vWF:n ja verihiutaleiden välisen vuorovaikutuksen, mikä vähentää sekä vWF-välitteistä verihiutaleiden adheesiota että verihiutaleiden kulutusta.” Englanninkielinen alkuteksti: "Caplacizumab-yhdp targets the A1-domain of vWF, and inhibits the interaction between vWF and platelets, thereby reducing both vWF-mediated platelet adhesion and platelet consumption." ([DailyMed: Cablivi (caplacizumab) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2348f06e-8004-4040-832e-e9e86a39f905), versio 2026-04-24; haettu 2026-11-19). Tunnetun tiedon mukaan kaplasitsumabi on anti-vWF A1 -domeenin nanovasta-aine, joka estää von Willebrand -tekijän ja verihiutaleiden GPIb-reseptorin välisen sitoutumisen. TTP:ssä ADAMTS13-entsyymin puute jättää verenkiertoon ylisuuria vWF-multimeerejä, jotka aiheuttavat verihiutaleiden tarttumista ja mikrotromboosia. Kaplasitsumabi estää tämän suoraan.

Ennustettu indikaatio, verihiutaleiden vapautumishäiriö, on verihiutaleiden sisäinen eritysvika, joka ei ole vWF-välitteinen. vWF–verihiutaleet-sidoksen estäminen voisi pahentaa vuotoa. Korkea TxGNN-pistemäärä perustuu todennäköisesti vain tietoverkon läheisyyteen TTP:hen (trombosytopenia), eikä sille ole mekanistista tai kliinistä tukea.

Muut korkeimmin pisteytetyt ennusteet noudattavat samaa kaavaa:
- **Pseudo-von Willebrandin tauti** (1.0000): ainoa, jolla on teoreettinen mekanistinen peruste (GPIbα:n toimintaa lisäävät mutaatiot), mutta ei kliinistä tai prekliinistä näyttöä, ja vuotoriski on huolestuttava.
- **Glanzmannin trombasteenia, Scottin oireyhtymä, kollageenireseptoridefekti, perinnöllinen trombosytopenia, hemofilia, verihiutaletyyppinen vuotohäiriö:** kaplasitsumabi heikentäisi primaarista hemostaasia ja lisäisi vuotoriskiä, eikä se korjaa taustalla olevaa vikaa.
- **Sikiön ja vastasyntyneen alloimmuunitrombosytopenia:** lääke ei kohdista immuunimekanismiin, ja vuotoriski (aivoverenvuoto) on merkittävä.

---

## Kliininen tutkimusnäyttö

Ennustetulle ensisijaiselle indikaatiolle (verihiutaleiden vapautumishäiriö) ei ole rekisteröityjä kliinisiä tutkimuksia. Alla olevat tutkimukset koskevat alkuperäistä TTP-käyttöaihetta.

| Tutkimustunnus | Vaihe | Tila | Osallistujia | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT02553317](https://clinicaltrials.gov/study/NCT02553317) | Vaihe 3 | Päättynyt | 145 | HERCULES: kaksoissokkoutettu, lumekontrolloitu satunnaistettu tutkimus; keskeinen näyttö verihiutalemäärän nopeammasta normalisoitumisesta |
| [NCT01151423](https://clinicaltrials.gov/study/NCT01151423) | Vaihe 2 | Päättynyt | 75 | TITAN: lumekontrolloitu satunnaistettu tutkimus; lyhensi aikaa verihiutalemäärän normalisoitumiseen |
| [NCT02878603](https://clinicaltrials.gov/study/NCT02878603) | Vaihe 3 | Päättynyt | 104 | Post-HERCULES: pitkäaikaisturvallisuus ja tehokkuus sekä toistuva käyttö |
| [NCT05468320](https://clinicaltrials.gov/study/NCT05468320) | Vaihe 3 | Päättynyt | 51 | Avoin yhden haaran tutkimus: kaplasitsumabi ja immunosuppressio ilman ensilinjan plasmanvaihtoa |
| [NCT04720261](https://clinicaltrials.gov/study/NCT04720261) | Vaihe 2 | Keskeytetty | 58 | ADAMTS13-aktiivisuuteen perustuva yksilöllinen annostelu |
| [NCT04074187](https://clinicaltrials.gov/study/NCT04074187) | Vaihe 2/3 | Päättynyt | 21 | Avoin tutkimus japanilaisilla potilailla; tehokkuus ja turvallisuus alueellisessa väestössä |
| [NCT05263193](https://clinicaltrials.gov/study/NCT05263193) | Ei sovellettavissa | Päättynyt | 4 | Retrospektiivinen lasten tapausaineisto |
| [NCT05785468](https://clinicaltrials.gov/study/NCT05785468) | Ei sovellettavissa | Tuntematon | 1 | Italialainen retrospektiivinen havainnointitutkimus; vähäinen näyttöarvo |

---

## Kirjallisuusnäyttö

Ennustetulle ensisijaiselle indikaatiolle ei ole aiheeseen liittyvää kirjallisuutta. Alla on valikoima TTP:tä koskevia julkaisuja. Hemofilialle listatut 20 julkaisua koskevat kaikki TTP:tä, ne on yhdistetty vain lääkkeen nimen perusteella, eikä niitä tule laskea hemofilian näytöksi.

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|---------|------|------|------|---------|
| [30625070](https://pubmed.ncbi.nlm.nih.gov/30625070/) | 2019 | RCT | N Engl J Med | Kaplasitsumabi hankinnaisen TTP:n hoidossa (HERCULES) |
| [26863353](https://pubmed.ncbi.nlm.nih.gov/26863353/) | 2016 | RCT | N Engl J Med | Kaplasitsumabi hankinnaisessa TTP:ssä (TITAN) |
| [40533296](https://pubmed.ncbi.nlm.nih.gov/40533296/) | 2025 | Ohje | J Thromb Haemost | ISTH:n TTP-hoitosuositusten kohdennettu päivitys 2025 |
| [32914526](https://pubmed.ncbi.nlm.nih.gov/32914526/) | 2020 | Ohje | J Thromb Haemost | ISTH:n TTP:n hoitosuositukset |
| [40235949](https://pubmed.ncbi.nlm.nih.gov/40235949/) | 2025 | Kohorttitutkimus | EClinicalMedicine | Capla 1000+: kansainvälinen retrospektiivinen kaplasitsumabin käyttöä koskeva aineisto |
| [33881463](https://pubmed.ncbi.nlm.nih.gov/33881463/) | 2021 | Yhdistetty analyysi | Blood Adv | Kaplasitsumabi vähensi refraktorista TTP:tä ja kuolleisuutta |
| [36138517](https://pubmed.ncbi.nlm.nih.gov/36138517/) | 2022 | Kohorttitutkimus | J Thromb Haemost | Post-HERCULES: pitkäaikaisseuranta ja toistuvan käytön turvallisuus |
| [37720483](https://pubmed.ncbi.nlm.nih.gov/37720483/) | 2023 | Kohorttitutkimus | Res Pract Thromb Haemost | Milanon rekisteri: tehokas, kaksi merkittävää vuotoa johti hoidon lopettamiseen |
| [40388146](https://pubmed.ncbi.nlm.nih.gov/40388146/) | 2025 | Katsaus | JAMA | Immuunivälitteisen TTP:n katsaus |
| [33540569](https://pubmed.ncbi.nlm.nih.gov/33540569/) | 2021 | Katsaus | J Clin Med | TTP:n patofysiologia, diagnostiikka ja hoito |

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004426 | Cablivi | Caplacizumab | Purpura, Thrombotic Thrombocytopenic | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-caplacizumab-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Cablivi-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004426), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Cablivi on tarkoitettu aikuisille ja vähintään 12-vuotiaille vähintään 40 kg painaville nuorille potilaille hankitun tromboottisen trombosytopeenisen purppura (aTTP) -vaiheen hoitoon yhdessä plasmanvaihdon ja immunosuppression kanssa.

Lähde: [Cablivi — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/cablivi-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004426; valmistetiedot päivitetty 27/05/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-caplacizumab-1 -->

## Turvallisuushuomiot

**Lääkkeiden yhteisvaikutukset:** Yhteisvaikutustietoja löytyi yhteensä 100, ja niistä on listattu 20. Tärkeimmät ovat verenvuotoriskiä lisääviä yhdistelmiä:
- **Merkittävät (Major):** asetyylisalisyylihappo, abtsiksimabi, alteplaasi, fondaparinuuksi, anagrelidi, akalabrutinibi, deferasiroksi, ibritumomabitiuksetaani, tositumomabi (myös I-131), trastutsumabiemtansiini
- **Kohtalaiset (Moderate):** ibuprofeeni, ketorolaakki (myös silmälääkkeenä), selekoksibi, diklofenaakki (paikallinen), fluvoksamiini, deksfenfluramiini, fenfluramiini, sibutramiini

Kaplasitsumabi estää verihiutaleiden tarttumista, joten yhdistäminen muihin hemostaasiin vaikuttaviin lääkkeisiin lisää vuotoriskiä. Vuotoriskin seuranta on keskeistä myös TTP-käytössä (ks. Milanon rekisterin kaksi merkittävää vuotoa).

Muuten turvallisuustiedot ovat valmisteyhteenvedosta: tämän raportin aineistossa ei ole saatavilla varoituksia tai vasta-aiheita, joten ne tulee tarkistaa valmisteyhteenvedosta.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odota)**

**Perustelut:**
- Ennustettu uusi käyttöaihe (verihiutaleiden primaarinen vapautumishäiriö) perustuu pelkästään tietoverkkoennusteeseen (L5), ilman kliinistä tai kirjallista näyttöä. Mekanistisesti lääke todennäköisesti pahentaisi vuototaipumusta. Sama koskee lähes kaikkia muita kymmenen parhaan ennusteen joukon vuotohäiriöitä.
- Alkuperäinen TTP-käyttöaihe on vahvasti tuettu (L1, päätösvaihe S3, suositus Proceed with Guardrails), mutta se ei ole uudelleenkäyttöä.

**Jatkamiseksi tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet Fimean tai EMA:n lähteistä (ilman näitä turvallisuusarviointia ei voi viedä eteenpäin)
- Yksityiskohtaiset vaikutusmekanismitiedot (esim. DrugBankista)
- Prekliininen tai mekanistinen näyttö pseudo-von Willebrandin taudista, ainoasta ennusteesta, jolla on teoreettinen perustelu, sekä vuotoriskin arviointi

<!-- review:begin fi-lic-20261106-caplacizumab-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Prekliininen tai mekanistinen näyttö pseudo-von Willebrandin taudista, ainoasta ennusteesta, jolla on teoreettinen perustelu, sekä vuotoriskin arviointi / Myyntiluvan tilan selvitys: Suomessa on vain peruutettu lupa, mikä tulee täsmentää alueellisen sääntelytilanteen kanssa” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-caplacizumab-1 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Myyntiluvan tilan selvitys: Suomessa on vain peruutettu lupa, mikä tulee täsmentää alueellisen sääntelytilanteen kanssa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: Cablivi (EMEA/H/C/004426) on voimassa, ei peruutettu | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Cablivi (caplacizumab) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2348f06e-8004-4040-832e-e9e86a39f905) |
| 2026-12-25 | Cablivi-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Cablivi — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/cablivi-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

