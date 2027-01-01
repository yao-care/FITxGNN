---
layout: default
title: Topotecan
parent: Pelkkä mallin ennuste (L5)
nav_order: 446
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Topotecan: ennustettu uusi käyttöaihe Naisen rintasyöpä (näytön taso L5). Alkuperäinen käyttöaihe: Kohdunkaulan syöpä"
monitor_inn: "TOPOTECAN"
predicted_indications: ["female breast carcinoma", "adult germ cell tumor"]
---

# Topotecan
{: .fs-9 }

Näytön taso: **L5** | Ennustetut käyttöaiheet: **2** kpl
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

## Topotekaani: Naisen rintasyöpä
{: .text-alpha }

## Yhden lauseen yhteenveto

Topotekaani on topoisomeraasi I:n estäjä, jota käytetään solunsalpaajana kohdunkaulan syövän ja pienisoluisen keuhkosyövän hoitoon (aiemmin myös munasarjasyövän hoitoon).
TxGNN-malli ennustaa sen voivan tehota **naisen rintasyöpään**, mutta tukena on vain **3 kliinistä tutkimusta** (kaikki yhdistelmä- tai varhaisvaiheen tutkimuksia) ja kirjallisuutta, joka on pääosin ennakkoklinista tai katsausluonteista.
Tulos on tutkimuskysymys, ei vielä valmis hoitosuositus.

---

## Pikayleiskatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Kohdunkaulan syöpä; pienisoluinen keuhkosyöpä |
| Ennustettu uusi käyttöaihe | Naisen rintasyöpä |
| TxGNN-ennusteen pistemäärä | 0,9992 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 3/3) |
| Myyntilupien määrä | 3 (voimassa: 3) |
| Suositeltu päätös | Hold (odotetaan) |

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohdan ”Mechanism of Action” mukaan valmisteesta Topotecan (epävirallinen käännös): ”Topoisomeraasi I vähentää DNA:n vääntöjännitystä aiheuttamalla palautuvia yksijuosteisia katkoksia. Topotekaani sitoutuu topoisomeraasi I–DNA-kompleksiin ja estää näiden yksijuosteisten katkosten uudelleenliittymisen. Topotekaanin sytotoksisuuden arvellaan johtuvan DNA:n kaksijuosteisista vaurioista, joita syntyy DNA-synteesin aikana, kun replikaatioentsyymit ovat vuorovaikutuksessa topotekaanin, topoisomeraasi I:n ja DNA:n muodostaman kolmiosaisen kompleksin kanssa.” Englanninkielinen alkuteksti: "Topoisomerase I relieves torsional strain in DNA by inducing reversible single-strand breaks. Topotecan binds to the topoisomerase I-DNA complex and prevents re-ligation of these single-strand breaks. The cytotoxicity of topotecan is thought to be due to double-strand DNA damage produced during DNA synthesis, when replication enzymes interact with the ternary complex formed by topotecan, topoisomerase I, and DNA." ([DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579), versio 2023-09-18; haettu 2026-11-19). Tunnetun tiedon perusteella topotekaani on topoisomeraasi I:n estäjä. Se aiheuttaa DNA-vaurioita nopeasti jakautuvissa kasvainsoluissa. Sen teho kohdunkaulan syövässä ja pienisoluisessa keuhkosyövässä on osoitettu, ja mekanistisesti se voi soveltua myös rintasyöpään.

Prekliininen tutkimus (PMID 37987734) viittaa siihen, että MYC-ohjatut ja kolmoisnegatiiviset rintasyövät voivat olla herkkiä TOP1-estolle, koska R-loop-rakenteet kertyvät ja replikaatiostressi kasvaa. Lisäksi topotekaani on BCRP/ABCG2-effluksikuljettajan substraatti. Kuljettaja ilmentyy rintasyövässä ja voi aiheuttaa lääkeresistenssiä.

Kliininen tuki on kuitenkin heikko. Vuoden 1997 jatkuvan infuusion tutkimuksessa ei havaittu merkittävää tehoa edenneessä rintasyövässä. Lisäksi listatuissa tutkimuksissa topotekaanin osuutta ei voida erottaa muiden lääkkeiden vaikutuksesta. Hyvin korkea TxGNN-pistemäärä on pelkkä laskennallinen ennuste.

---

## Kliiniset tutkimukset

| Tutkimusnumero | Vaihe | Tila | Osallistujamäärä | Keskeiset havainnot |
|---------|------|------|------|---------|
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Vaihe 2 | Päättynyt ennenaikaisesti | Ei tiedossa | Suuriannoksinen topotekaani + ifosfamidi/mesna + etoposidi (TIME) ja autologinen kantasolusiirto etäpesäkkeisessä rintasyövässä; topotekaanin osuutta ei voi erottaa |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Vaihe 1 | Päättynyt ennenaikaisesti | 221 | Selinexorin turvallisuus yhdistettynä useisiin solunsalpaajiin; topotekaani vain yksi taustahoidoista |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Vaihe 1 | Rekrytoi | 426 | Uuden lääkeaineen (PHST001) annoskorotus- ja laajennustutkimus pitkälle edenneissä kiinteissä kasvaimissa; topotekaanin rooli epäselvä |

---

## Kirjallisuusnäyttö

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [9413954](https://pubmed.ncbi.nlm.nih.gov/9413954/) | 1997 | Vaiheen 2 tutkimus | Br J Cancer | Jatkuva topotekaani-infuusio edenneessä rinta- ja ei-pienisoluisessa keuhkosyövässä: ei näyttöä tehon lisääntymisestä |
| [11455218](https://pubmed.ncbi.nlm.nih.gov/11455218/) | 2001 | Pilottitutkimus | Onkologie | Topotekaani ensisijaisena solunsalpaajahoitona rintasyövän aivometastaaseissa |
| [9425961](https://pubmed.ncbi.nlm.nih.gov/9425961/) | 1997 | Katsaus | Semin Oncol | Topotekaanin mahdollinen rooli edenneen rintasyövän hoidossa |
| [37987734](https://pubmed.ncbi.nlm.nih.gov/37987734/) | 2023 | Prekliininen | Cancer Res | TOP1-esto MYC-ohjatussa syövässä aiheuttaa R-loop-kertymää ja synteettistä letaliteettia |
| [10472342](https://pubmed.ncbi.nlm.nih.gov/10472342/) | 1999 | Prekliininen (ksenografti) | Anticancer Res | Doksorubisiinin, sisplatiinin, irinotekaanin ja topotekaanin tehon vertailu paksusuolen, keuhkon ja rinnan ksenografteissa |
| [25236865](https://pubmed.ncbi.nlm.nih.gov/25236865/) | 2015 | Katsaus | AAPS J | BCRP/ABCG2-kuljettaja ja sen rooli topotekaaniresistenssissä |
| [10930538](https://pubmed.ncbi.nlm.nih.gov/10930538/) | 2000 | Prekliininen | Biochem Pharmacol | BCRP-ilmentyminen topotekaanille resistenteissä rintasyöpäsoluissa |
| [15836850](https://pubmed.ncbi.nlm.nih.gov/15836850/) | 2005 | Prekliininen | J Surg Res | Kversetiinin vaikutus topotekaanin sytotoksisuuteen MCF-7- ja MDA-MB-231-soluissa |
| [27084985](https://pubmed.ncbi.nlm.nih.gov/27084985/) | 2016 | Katsaus | Aging | Metronominen solunsalpaajahoito kolmoisnegatiivisessa rintasyövässä |
| [9445630](https://pubmed.ncbi.nlm.nih.gov/9445630/) | 1997 | Katsaus | Gynakol Geburtshilfliche Rundsch | Uudet lääkkeet rintasyövän hoidossa |

---

## Suomen markkinatiedot

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000123 | Hycamtin | topotecan | Ovarian Neoplasms; Uterine Cervical Neoplasms; Small Cell Lung Carcinoma | Voimassa |
| EMEA/H/C/001192 | Topotecan Hospira | topotecan | Uterine Cervical Neoplasms; Small Cell Lung Carcinoma | Voimassa |
| EMEA/H/C/002282 | Potactasol | topotecan | Uterine Cervical Neoplasms; Small Cell Lung Carcinoma | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-topotecan-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Hycamtin-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000123), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Topotekaani on tarkoitettu käytettäväksi monoterapiana potilailla, joilla on
> • metastasoitunut munasarjasyöpä, kun ensivaiheen hoitovaihtoehto tai myöhempi hoito on epäonnistunut.

Lähde: [Hycamtin — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/hycamtin-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000123; valmistetiedot päivitetty 20/01/2026; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-topotecan-1 -->

## Sytotoksisuus

| Kohta | Sisältö |
|------|------|
| Sytotoksisuusluokitus | Perinteinen sytotoksinen solunsalpaaja (topoisomeraasi I:n estäjä, kamptotesiinijohdannainen) |
| Luuytimen suppression riski | Korkea (luuytimen suppressio on topotekaanin keskeisin haittavaikutus; tutkimusaineistossa myös trombosytopenia, neutropenia ja anemia) |
| Oksentelua aiheuttavuus | Kohtalainen |
| Seurantakohteet | Täydellinen verenkuva erittelylaskennalla, maksa- ja munuaisarvot; keuhkojen tila (interstitiaalinen keuhkosairaus) |
| Käsittelysuojaus | Noudatettava sytostaattien käsittelyä koskevia ohjeita |

---

## Turvallisuusnäkökohdat

Valmisteyhteenvedon varoitus- ja vasta-aihetietoja ei ollut käytettävissä, joten niihin tulee tutustua valmisteyhteenvedosta.

**Tietämysgraafista johdetut vasta-aiheisiin liittyvät sairaudet** (eivät ole valmisteyhteenvedon tekstiä): trombosytopenia, neutropenia, agranulosytoosi, anemia, makrosyyttinen anemia, interstitiaalinen keuhkosairaus, ripuli, munuaisten vajaatoiminta, keuhkofibroosi ja tulehduksen jälkeinen keuhkofibroosi.

**Lääkeyhteisvaikutukset** (yhteensä 100 kirjattua; esimerkkejä):
- **Merkittävä (Major):** deferiproni, samarium (153Sm) leksidronaami
- **Kohtalainen (Moderate):** eliglustaatti, rolapitantti, jobenguaani (I-131), palifermiini, strontiumkloridi Sr-89, ibritumomabitiuksetaani
- **Lievä (Minor):** levofloksasiini, kofeiini

<!-- review:begin fi-lang-20270101-topotecan-1 -->

> **Tarkistuskorjaus (2027-01-01)**: Alun perin tässä luki: ”**Merkittävä (Major):** deferipronі, samarium (153Sm) leksidronaami” Korjaus: Tekstissä oli toisenkielisiä sanoja, jotka tulivat mukaan raporttia luotaessa. Vain sanamuotoa on muutettu; tiedot, mallin ennuste, näytön taso ja päätös ovat ennallaan. Lähde: [本站語言設定 FITxGNN/docs/_config.yml 的 lang（頁面正文一律用這個語言）](https://github.com/yao-care/FITxGNN/blob/main/docs/_config.yml); [正文語言判定程式（母 repo yao-care/txgnn 的 .claude/report_lang.py，2027-01-01 起由各站 gate 執行）](https://github.com/yao-care/txgnn).

<!-- review:end fi-lang-20270101-topotecan-1 -->

Useiden lääkkeiden (mm. omepratsoli, ondansetroni, deksametasoni, morfiini) yhteisvaikutuksen vakavuutta ei ole luokiteltu.

---

## Johtopäätös ja seuraavat vaiheet

**Päätös: Hold (odotetaan)**

**Perustelut:**
- Rintasyöpäindikaation tuki on pääosin prekliinistä, ja kliiniset tutkimukset ovat yhdistelmä- tai varhaisvaiheen tutkimuksia, joista topotekaanin oma osuus ei erotu. Vanhin monoterapiatutkimus ei osoittanut merkittävää tehoa.

<!-- review:begin fi-lic-20261106-topotecan-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Vanhin monoterapiatutkimus ei osoittanut merkittävää tehoa. Lisäksi Suomessa ei ole voimassa olevia myyntilupia.” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-topotecan-1 -->

**Jatkoa varten tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (estävä tietoaukko turvallisuusarviointiin)
- Yksityiskohtainen vaikutusmekanismitieto
- Topotekaanin monoterapiaa tai selkeästi eroteltua tehoa arvioivia vaiheen 2 tutkimuksia rintasyövässä, erityisesti kolmoisnegatiivisessa tai MYC-ohjatussa alatyypissä
- Arvio Suomen myyntilupatilanteesta ja saatavuudesta

<!-- review:begin fi-lic-20261106-topotecan-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Arvio Suomen myyntilupatilanteesta (kaikki luvat peruutettu) ja saatavuudesta” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-topotecan-2 -->

---

### Muut ennustetut käyttöaiheet (lyhyesti)

- **Aikuisten sukusolukasvain** (TxGNN 0,9957, L2, Research Question): näyttö tulee pääosin lasten ja nuorten uusiutuneista kiinteistä kasvaimista (neuroblastooma, aivokasvaimet, retinoblastooma). Suoraa aikuisten sukusolukasvaindataa on vain vähän.

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi Suomessa ei ole voimassa olevia myyntilupia” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”(kaikki luvat peruutettu)” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 3 myyntilupaa (Potactasol (EMEA/H/C/002282), Topotecan Hospira (EMEA/H/C/001192), Hycamtin (EMEA/H/C/000123)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579) |
| 2026-12-25 | Hycamtin-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Hycamtin — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/hycamtin-epar-product-information_fi.pdf) |
| 2027-01-01 | **Merkittävä (Major):** deferipronі, samarium (153Sm) leksidronaami | Korjattu | [本站語言設定 FITxGNN/docs/_config.yml 的 lang（頁面正文一律用這個語言）](https://github.com/yao-care/FITxGNN/blob/main/docs/_config.yml); [正文語言判定程式（母 repo yao-care/txgnn 的 .claude/report_lang.py，2027-01-01 起由各站 gate 執行）](https://github.com/yao-care/txgnn) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

