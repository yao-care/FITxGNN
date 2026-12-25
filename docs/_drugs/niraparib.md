---
layout: default
title: Niraparib
parent: Pelkkä mallin ennuste (L5)
nav_order: 305
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "NIRAPARIB"
predicted_indications: ["epiglottis neoplasm", "cystic neoplasm", "benign neoplasm of hypopharynx", "benign neoplasm of tongue", "benign neoplasm of floor of mouth", "cervical neuroblastoma", "tumor of testis and paratestis", "inner ear neoplasm", "pre-malignant neoplasm", "schwannoma of jugular foramen"]
description: "Niraparib: ennustettu uusi käyttöaihe Epiglottis neoplasm (näytön taso L5). Alkuperäinen käyttöaihe: Fallopian Tube Neoplasms"
---

# Niraparib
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

## Niraparib: Epiglottis neoplasm
{: .text-alpha }

## Yhden lauseen yhteenveto

Niraparibi on PARP-estäjä, jota on käytetty munasarja-, munanjohdin- ja vatsakalvosyövän sekä kastraatioresistentin eturauhassyövän hoitoon. TxGNN-malli ennustaa sen voivan tehota **kystiseen neoplasiaan** (englanniksi *cystic neoplasm*). Tätä tukee **3 kliinistä tutkimusta** (yksi rekrytoiva vaiheen 2 tutkimus, yksi keskeytetty ja yksi peruttu) ja **10 julkaisua**, mutta aineisto koskee pääosin seroosia munasarja- ja kohtusyöpää, ei kystistä neoplasiaa sellaisenaan.

*Huomio:* Raportti käsittelee ensisijaisena ehdokkaana sitä ennustetta, jolle on eniten näyttöä (sijalla 2 oleva kystinen neoplasia). Sijalla 1 oleva ennuste (epiglottiksen neoplasia) ei sisällä tutkimus- tai kirjallisuusnäyttöä.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Fallopian Tube Neoplasms;Peritoneal Neoplasms;Ovarian Neoplasms; Prostatic Neoplasms, Castration-Resistant |
| Ennustettu uusi käyttöaihe | Epiglottis neoplasm |
| TxGNN-ennustepistemäärä | 0.9999 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 2/2) |
| Myyntilupien määrä | 2 (voimassa: 2) |
| Suositeltu päätös | Hold (odota; tutkimuskysymys jatkotarkasteluun) |

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Niraparib (epävirallinen käännös): ”Niraparibi on PARP-entsyymien, mukaan lukien PARP-1:n ja PARP-2:n, estäjä; nämä entsyymit osallistuvat DNA:n korjaukseen. In vitro -tutkimukset ovat osoittaneet, että niraparibin aiheuttamaan sytotoksisuuteen saattaa liittyä PARP:n entsymaattisen aktiivisuuden estyminen ja PARP-DNA-kompleksien lisääntynyt muodostuminen, mikä johtaa DNA-vaurioihin, apoptoosiin ja solukuolemaan.” Englanninkielinen alkuteksti: "Niraparib is an inhibitor of PARP enzymes, including PARP-1 and PARP-2, that play a role in DNA repair. In vitro studies have shown that niraparib-induced cytotoxicity may involve inhibition of PARP enzymatic activity and increased formation of PARP-DNA complexes resulting in DNA damage, apoptosis, and cell death." ([DailyMed: Zejula (niraparib) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7f675e2-159c-490c-b6f4-3f16d9492b7d), versio 2026-07-28; haettu 2026-11-19). Tunnetun tiedon perusteella niraparibi on PARP-estäjä, joka hyödyntää homologisen rekombinaation puutosta (HRD): kun kasvainsolun DNA:n korjausmekanismi on heikentynyt (esim. BRCA1/2-muutokset tai RAD51C-promoottorin metylaatio), PARP:n esto johtaa synteettiseen letaalisuuteen.

Aineiston tutkimukset ja julkaisut koskevat korkea-asteista seroosia munasarjasyöpää ja kohdun limakalvon seroosia syöpää. Ne ovat alkuperäisen käyttöaiheen (munasarjasyöpä) laajennuksia, eivät varsinaista uudelleenkäyttöä kystiseen neoplasiaan. Yhteys kystiseen neoplasiaan yleisesti on epäsuora.

TxGNN-pistemäärä (0,99988) on lähes sama kaikille listatuille neoplasiaennusteille, joten se näyttää heijastavan yleistä "kasvain"-yhteyttä eikä tautispesifistä signaalia. Tulokseen on suhtauduttava varoen.

---

## Kliininen tutkimusnäyttö

| Tutkimusnumero | Vaihe | Tila | Osallistujamäärä | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT04716686](https://clinicaltrials.gov/study/NCT04716686) | Vaihe 2 | Rekrytoi | 83 | Niraparibi-monoterapia ylläpito- ja uusiutuneen kohdun limakalvon seroosin karsinooman hoidossa; tuloksia ei vielä saatavilla |
| [NCT04159155](https://clinicaltrials.gov/study/NCT04159155) | Vaihe 2/3 | Keskeytetty | 11 | Monihaarainen tutkimus seroosin tai p53-mutatoituneen kohdun limakalvon syövän ensilinjan ja ylläpitohoidossa; liian pieni aineisto johtopäätöksiin |
| [NCT05289648](https://clinicaltrials.gov/study/NCT05289648) | Varhainen vaihe 1 | Peruttu | 0 | Leikkausta edeltävä niraparibi korkea-asteisessa kohdun limakalvon syövässä; ei osallistujia, ei näyttöä |

Vaiheen 3 satunnaistettuja tutkimuksia ei ole.

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [31466953](https://pubmed.ncbi.nlm.nih.gov/31466953/) | 2019 | Tapausselostus | BMJ Case Reports | Niraparibi ylläpitohoitona munasarjasyöpäpotilaalla, jolla aivometastaaseja |
| [40473279](https://pubmed.ncbi.nlm.nih.gov/40473279/) | 2025 | Kohortti/protokolla | BMJ Open | Vaiheen 2 tutkimusprotokolla: niraparibi-ylläpito kohdun seroosissa karsinoomassa |
| [41323499](https://pubmed.ncbi.nlm.nih.gov/41323499/) | 2025 | Kohortti | Pathol Oncol Res | Kattava genomiprofilointi (HRD) ohjaa PARP-estäjähoidon suosituksia munasarjasyövässä |
| [42442041](https://pubmed.ncbi.nlm.nih.gov/42442041/) | 2026 | Kohortti | Gynecol Oncol | HRD-testauksen käytännön hyöty BRCA-villityypin korkea-asteisessa seroosissa karsinoomassa; MYC-amplifikaatio mahdollisena korvikemarkkerina |
| [42157333](https://pubmed.ncbi.nlm.nih.gov/42157333/) | 2026 | Kohortti | Clin Epigenetics | HRR-geenien metylaatioon perustuva nomogrammi ennustaa PARP-estäjän tehoa |
| [41520277](https://pubmed.ncbi.nlm.nih.gov/41520277/) | 2026 | Prekliininen | Cancer Biol Ther | Karboplatiinin ja PARP-estäjän yhdistelmän teho sferoideissa ja organoideissa |
| [34321239](https://pubmed.ncbi.nlm.nih.gov/34321239/) | 2021 | Prekliininen | Cancer Research | RAD51C-promoottorin metylaation menetys aiheuttaa PARP-estäjäresistenssin |
| [41465250](https://pubmed.ncbi.nlm.nih.gov/41465250/) | 2025 | Prekliininen | Int J Mol Sci | PARP-estäjien polyfarmakologiset vaikutukset proteomiikassa |
| [41214101](https://pubmed.ncbi.nlm.nih.gov/41214101/) | 2025 | Prekliininen | Sci Rep | Klaudiini-4 säätelee genomin stabiiliutta ja immuunipakoa |
| [40702505](https://pubmed.ncbi.nlm.nih.gov/40702505/) | 2025 | Prekliininen/bioinformatiikka | J Ovarian Res | Syöpäkantasoluihin perustuvat alatyypit ja ennustemalli |

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/004249 | Zejula | niraparib (tosilate monohydrate) | Fallopian Tube Neoplasms; Peritoneal Neoplasms; Ovarian Neoplasms | Voimassa |
| EMEA/H/C/005932 | Akeega | abiraterone acetate; niraparib (tosilate monohydrate) | Prostatic Neoplasms, Castration-Resistant | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-niraparib-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Zejula-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/004249), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Zejula on tarkoitettu käytettäväksi:
> • monoterapiana edennyttä epiteelistä (FIGO-asteet III ja IV) korkean pahanlaatuisuusasteen (high grade) munasarja-, munanjohdin- tai primaaria peritoneaalista syöpää sairastavien aikuispotilaiden ylläpitohoitoon, kun päättyneellä platinapohjaisella ensilinjan solunsalpaajahoidolla on saavutettu edelleen jatkuva (täydellinen tai osittainen) hoitovaste.
> • monoterapiana uusiutunutta platinaherkkää korkean pahanlaatuisuusasteen (high grade) seroosia epiteelistä munasarja-, munanjohdin- tai primaaria peritoneaalista syöpää sairastavien aikuispotilaiden ylläpitohoitoon, kun platinapohjaisella solunsalpaajahoidolla on saavutettu (täydellinen tai osittainen) hoitovaste.

Lähde: [Zejula — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/zejula-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/004249; valmistetiedot päivitetty 10/06/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-niraparib-1 -->

## Sytotoksisuus

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Kohdennettu hoito (PARP-estäjä) |
| Luuytimen suppressioriski | Tämän raportin aineistossa ei tarkkaa tietoa; PARP-estäjille tyypillisesti myelosuppressio (mm. trombosytopenia, anemia, neutropenia) on keskeinen riski |
| Pahoinvointia aiheuttavuus | Katso valmisteyhteenvedon varoitukset ja varotoimet |
| Seurattavat parametrit | Verenkuva (täydellinen), maksa- ja munuaisarvot |
| Käsittelysuojaus | Katso valmisteyhteenvedon varoitukset ja varotoimet |

---

## Turvallisuusnäkökohdat

**Lääkkeiden yhteisvaikutukset:** Yhteisvaikutushaussa löytyi yhteensä 100 yhteisvaikutusta. Merkittäviä (Major) ovat:
- Deferiproni
- Samariumlekidronaami (153Sm)

Kohtalaisia (Moderate) yhteisvaikutuksia ovat mm. asetyylisalisyylihappo, rolapitantti, radiofarmaseuttiset valmisteet (jobenguaani I-131, ibritumomabitiuksetaani, tositumomabi, strontium-89-kloridi), palifermiini sekä useat veren hyytymiseen vaikuttavat lääkkeet (abtsiksimabi, alteplaasi, antitrombiini III, apiksabaani, dipyridamoli, betriksabaani, bivalirudiini, kangrelori, kaplasitsumabi, silostatsoli). Veren hyytymiseen vaikuttavien lääkkeiden osalta kannattaa huomioida verenvuotoriski ja PARP-estäjien aiheuttama trombosytopenia.

Muuten turvallisuustietojen osalta katso valmisteyhteenveto.

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold**

**Perustelut:**
- Kystisen neoplasian osalta näyttö on epäsuoraa: tutkimukset koskevat seroosia munasarja- ja kohdun limakalvon syöpää, ja ne ovat pääosin alkuperäisen käyttöaiheen laajennuksia. Vaiheen 3 satunnaistettua tutkimusta ei ole, ainoa vaiheen 2 tutkimus on yhä käynnissä ilman tuloksia, ja kaksi muuta tutkimusta on keskeytetty tai peruttu. Muiden yhdeksän ennusteen (mm. epiglottiksen, kielen, suunpohjan ja hypofarynxin kasvaimet, kohdunkaulan neuroblastooma, kives- ja lisäkivesten kasvain, sisäkorvan kasvain, esiasteneoplasia, jugulaarisen aukon schwannooma) kohdalla ei ole lainkaan tutkimus- tai kirjallisuusnäyttöä (L5), ja korkea pistemäärä vaikuttaa yleiseltä kasvainluokan signaalilta. Hyvänlaatuisissa kasvaimissa riski–hyötysuhde on lisäksi epäedullinen.

<!-- review:begin fi-lic-20261106-niraparib-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Hyvänlaatuisissa kasvaimissa riski–hyötysuhde on lisäksi epäedullinen. / Suomessa kummatkin myyntiluvat on peruttu.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-niraparib-1 -->

**Jatkoon siirtymiseksi tarvitaan:**
- Valmisteyhteenvedon (Fimea) varoitukset ja vasta-aiheet, jotka ovat estävä tietoaukko turvallisuusseulonnassa
- Yksityiskohtainen vaikutusmekanismitieto (MOA) DrugBankista
- Kystisen neoplasian täsmällinen määrittely ja sen biologisen yhteyden (esim. HRD-status) selvittäminen
- Käynnissä olevan vaiheen 2 tutkimuksen (NCT04716686) tulokset
- Kirjallisuuden relevanssiarvioinnin viimeistely (osa julkaisuista vielä arvioimatta)

<!-- review:begin fi-lic-20261106-niraparib-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Kirjallisuuden relevanssiarvioinnin viimeistely (osa julkaisuista vielä arvioimatta) / Selvitys myyntilupien peruuntumisen syistä ja nykyisestä saatavuudesta Suomessa” Poistettu: väite oli ristiriidassa myyntilupatietojen kanssa (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-niraparib-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Suomessa kummatkin myyntiluvat on peruttu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Selvitys myyntilupien peruuntumisen syistä ja nykyisestä saatavuudesta Suomessa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Zejula (niraparib) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7f675e2-159c-490c-b6f4-3f16d9492b7d) |
| 2026-12-25 | Zejula-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Zejula — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/zejula-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

