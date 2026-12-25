---
layout: default
title: Daptomycin
parent: Pelkkä mallin ennuste (L5)
nav_order: 126
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "DAPTOMYCIN"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis", "gout", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia-amelogenesis imperfecta syndrome"]
description: "Daptomycin: ennustettu uusi käyttöaihe Osteoarthritis (näytön taso L5). Alkuperäinen käyttöaihe: Gram-Positive Bacterial Infections"
---

# Daptomycin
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

## Daptomycin: Osteoarthritis
{: .text-alpha }

## Yhteenveto

Daptomysiini on syklinen lipopeptidiantibiootti, jota on alun perin käytetty Gram-positiivisten bakteerien aiheuttamien infektioiden, bakteremian, pehmytkudosinfektioiden ja bakteeriendokardiitin hoitoon.
TxGNN-malli ennustaa sen voivan olla tehokas **nivelrikon** hoidossa, mutta ennusteelle ei ole kliinistä näyttöä: **kliinisiä tutkimuksia ei ole lainkaan**, ja löydetty kirjallisuus (**10 julkaisua**) koskee pääosin luu- ja niveltulehduksia, ei nivelrikkoa. Ennuste on siten pääosin mallin tuottama.

---

## Pikakatsaus

| Kohta | Sisältö |
|------|------|
| Alkuperäinen käyttöaihe | Gram-Positive Bacterial Infections;Bacteremia;Soft Tissue Infections;Endocarditis, Bacterial; Soft Tissue Infections;Skin Diseases, Bacterial |
| Ennustettu uusi käyttöaihe | Osteoarthritis |
| TxGNN-ennusteen pistemäärä | 0.9986 |
| Näytön taso | L5 |
| Markkinatilanne Suomessa | Markkinoilla (voimassa olevia lupia: 2/2) |
| Myyntilupien määrä | 2 (voimassa: 2) |
| Suositeltu päätös | Hold (odotetaan) |

---

## Miksi ennuste on perusteltu?

Yhdysvaltain FDA:n hyväksymän valmistetiedon (Prescribing Information) kohtien ”Mechanism of Action” ja ”Microbiology” mukaan valmisteesta Daptomycin (epävirallinen käännös): ”Daptomysiini on antibakteerinen lääke. […] Daptomysiini sitoutuu bakteerien solukalvoihin ja aiheuttaa kalvopotentiaalin nopean depolarisaation. Tämä kalvopotentiaalin menetys estää DNA:n, RNA:n ja proteiinien synteesiä, mikä johtaa bakteerisolun kuolemaan.” Englanninkielinen alkuteksti: "Daptomycin is an antibacterial drug. […] Daptomycin binds to bacterial cell membranes and causes a rapid depolarization of membrane potential. This loss of membrane potential causes inhibition of DNA, RNA, and protein synthesis, which results in bacterial cell death." ([DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8), versio 2022-01-25; haettu 2026-11-20). Tunnetun tiedon perusteella daptomysiini on syklinen lipopeptidiantibiootti, jonka teho Gram-positiivisia bakteereja vastaan on osoitettu, mutta sen mekanistista soveltuvuutta nivelrikkoon ei ole osoitettu.

Nivelrikon osalta ei ole havaittavissa suoraa yhteyttä daptomysiinin ja rappeumaperäisen nivelrikon välillä. Löydetty kirjallisuus käsittelee daptomysiinin käyttöä luu- ja niveli-infektioissa (mukaan lukien tekonivelinfektiot), mikä on antibakteerista käyttöä alkuperäisen käyttöaiheen piirissä, ei nivelrikon hoitoa. Korkea TxGNN-pistemäärä heijastaa todennäköisesti osteoartikulaaristen infektioiden ja nivelrikon semanttista läheisyyttä. Tulehdusta lievittävää tai rustoa suojaavaa mekanismia ei ole osoitettu.

Mielenkiintoisempi tutkimussuunta on **nivelreuma** (TxGNN-pisteet 0,9984). Prekliininen tutkimus (PMID 39571268, 2025) viittaa siihen, että daptomysiini lievittää kollageenin aiheuttamaa niveltulehdusta hiirimallissa vaimentamalla tulehdussytokiineja ja NF-κB-signalointia. Tuore johdannaisia koskeva tutkimus (2025) tukee samaa suuntaa. Näyttö on kuitenkin vain eläin- ja solumalleista, ja tuloksia ei ole replikoitu eikä ihmistutkimuksia ole.

---

## Kliininen tutkimusnäyttö

Tällä hetkellä ei ole rekisteröityjä aiheeseen liittyviä kliinisiä tutkimuksia.

---

## Kirjallisuusnäyttö

Alla on nivelrikkoon liittyvät keskeisimmät julkaisut. Yksikään ei tutki daptomysiinin tehoa nivelrikkoon itseensä.

| PMID | Vuosi | Tyyppi | Lehti | Keskeiset havainnot |
|------|-----|------|------|---------|
| [17999973](https://pubmed.ncbi.nlm.nih.gov/17999973/) | 2008 | Kohorttitutkimus | J Antimicrob Chemother | Daptomysiinin ja tavanomaisen hoidon tulokset S. aureus -bakteremiaan liittyvissä luu- ja niveli-infektioissa |
| [23519823](https://pubmed.ncbi.nlm.nih.gov/23519823/) | 2013 | Kohorttitutkimus | Int Orthop | Suuriannoksisen daptomysiinin ja rifampisiinin yhdistelmän turvallisuus ja teho Gram-positiivisissa luu- ja niveli-infektioissa |
| [22511636](https://pubmed.ncbi.nlm.nih.gov/22511636/) | 2012 | Kohorttitutkimus | J Antimicrob Chemother | Daptomysiinin kliininen kokemus polvi- ja lonkkatekonivelinfektioissa |
| [26235888](https://pubmed.ncbi.nlm.nih.gov/26235888/) | 2015 | Kohorttitutkimus | Int J Antimicrob Agents | Suuriannoksisen daptomysiinin (>6 mg/kg) teho ja turvallisuus monimutkaisissa luu- ja niveli-infektioissa |
| [21477701](https://pubmed.ncbi.nlm.nih.gov/21477701/) | 2010 | Rekisteri | Med Clin (Barc) | EU-CORE-rekisterin tulokset daptomysiinin käytöstä Espanjassa |
| [23312602](https://pubmed.ncbi.nlm.nih.gov/23312602/) | 2013 | Kysely | Int J Antimicrob Agents | Tekonivelinfektioiden nykyhoitokäytännöt infektiolääkäreiden keskuudessa |
| [22854340](https://pubmed.ncbi.nlm.nih.gov/22854340/) | 2012 | In vitro | J Antibiot | Tekonivelinfektioiden S. aureus- ja S. epidermidis -kantojen herkkyys antibiooteille |
| [25650692](https://pubmed.ncbi.nlm.nih.gov/25650692/) | 2015 | Kohorttitutkimus | Surg Infect | Luu- ja niveli-infektioista eristettyjen stafylokokkien mikrobiologinen profiili |
| [32206362](https://pubmed.ncbi.nlm.nih.gov/32206362/) | 2020 | Tapausselostus | Case Rep Orthop | Krooninen Corynebacterium striatum -septinen niveltulehdus nivelrikkodiagnoosin saaneella potilaalla |
| [41853106](https://pubmed.ncbi.nlm.nih.gov/41853106/) | 2026 | Tapausselostus | ASM Case Rep | Corynebacterium propinquum -septinen niveltulehdus natiivinivelessä |

---

## Muut ennustetut käyttöaiheet

| Sija | Sairaus | TxGNN-pisteet | Näytön taso | Huomio |
|------|------|------|------|------|
| 2 | Nivelreuma | 0.9984 | L5 | Prekliininen näyttö (hiiren kollageeniartriittimalli, NF-κB); ei ihmistutkimuksia; tutkimuskysymys |
| 3 | Nivelrikkoalttius | 0.9979 | L5 | Geneettinen alttiusentiteetti, ei hoidettava tila; kirjallisuus ei liity aiheeseen |
| 4 | Kihti | 0.9979 | L5 | Ainoa löydös on haittatapahtuma: daptomysiinin aiheuttama rabdomyolyysi ja siihen liittynyt akuutti kihtinivelrikko; viittaa mahdolliseen haittaan |
| 5–10 | Pseudoakondroplasia, Hunter-Thompsonin tyypin akromesomeelinen dysplasia, brakyolmia, brakydaktyylia-syndaktyliaoireyhtymä, kolobomatoottinen mikroftalmia-rizomeelinen dysplasia -oireyhtymä, brakyolmia-amelogenesis imperfecta -oireyhtymä | 99,62–0.9975 | L5 | Harvinaisia geneettisiä oireyhtymiä; ei tutkimuksia, kirjallisuutta eikä mekanistista perustetta |

---

## Myyntiluvat Suomessa

<!-- licenses:begin -->

| Myyntiluvan numero | Valmisteen nimi (EMA) | Vaikuttavat aineet (EMA, englanniksi) | Terapeuttinen alue (EMA, englanniksi) | Tila |
|------|------|------|------|------|
| EMEA/H/C/000637 | Cubicin | daptomycin | Gram-Positive Bacterial Infections; Bacteremia; Soft Tissue Infections; Endocarditis, Bacterial | Voimassa |
| EMEA/H/C/004310 | Daptomycin Hospira | daptomycin | Soft Tissue Infections; Skin Diseases, Bacterial | Voimassa |

Lähde: EMA – Medicines output (keskitetysti myyntiluvan saaneet ihmisille tarkoitetut lääkkeet); valmisteen nimi, vaikuttavat aineet ja terapeuttinen alue alkuperäisinä englanninkielisinä. Kansalliset myyntiluvat (Fimea) ja eläinlääkkeet eivät sisälly näihin tietoihin.

<!-- licenses:end -->

---

<!-- review:begin fi-lsmpc-20261225-daptomycin-1 -->

## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)

Seuraava teksti on lainattu sanatarkasti Cubicin-valmisteen suomenkielisen valmisteyhteenvedon kohdasta 4.1 Käyttöaiheet (EMA-tuotenumero EMEA/H/C/000637), sellaisena kuin European Medicines Agency (EPAR product information) on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta — ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä valmisteilla voi olla eri hyväksytty käyttöaihe.

> Cubicin on tarkoitettu seuraavien infektioiden hoitoon (ks. kohdat 4.4 ja 5.1):
> - Aikuisten ja pediatristen (1–17-vuotiaiden) potilaiden komplisoituneet iho- ja pehmytkudosinfektiot.
> - Aikuispotilaiden Staphylococcus aureus -peräinen oikeanpuoleinen infektiivinen endokardiitti.

Lähde: [Cubicin — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/cubicin-epar-product-information_fi.pdf), kohta 4.1 Käyttöaiheet; EMA-tuotenumero EMEA/H/C/000637; valmistetiedot päivitetty 07/11/2025; haettu 2026-12-25.

<!-- review:end fi-lsmpc-20261225-daptomycin-1 -->

## Turvallisuusnäkökohdat

**Tietämyskuvaajan vasta-aiheet** (TxGNN/PrimeKG-tietämyskuvaajan lääke–sairaus-yhteydet, ei valmisteyhteenvedon teksti):
- Lihassairaudet: myopatia, lihassairaus, luurankolihasten sairaus, familiaalinen periodinen halvaus
- Ruoansulatuskanava: ripulisairaus, Clostridium difficile -koliitti, vastasyntyneen nekrotisoiva enterokoliitti
- Keuhkot: eosinofiilinen keuhkokuume, keuhkojen eosinofilia
- Hermosto: perifeerinen neuropatia, ääreishermoston sairaus

**Lääkeyhteisvaikutukset** (12 kirjattua):
- Kohtalaiset (10): pikosulfaatti, rosuvastatiini, simvastatiini, jobenguaani (I-131), ibuprofeeni, diklofenaakki, etinyyliestradioli, selekoksibi, siklosporiini, mykofenolihappo
- Lievät (2): dikumaroli, varfariini

**Huomioita ennustettuun käyttöön:**
- Daptomysiinin tunnettu lihasvaikutusriski (myopatia, rabdomyolyysi) on merkittävä huoli pitkäaikaisessa käytössä kroonisissa nivelsairauksissa.
- Statiinien ja tulehduskipulääkkeiden (ibuprofeeni, diklofenaakki, selekoksibi) yhteisvaikutukset ovat erityisen olennaisia, koska nivelsairauksia sairastavat käyttävät usein tulehduskipulääkkeitä.
- Rabdomyolyysi voi nostaa virtsahappopitoisuutta ja laukaista kihtikohtauksen.

Valmisteyhteenvedon varoitukset ja vasta-aiheet puuttuvat tästä aineistosta, joten ne on tarkistettava valmisteyhteenvedosta.

---

## Johtopäätös ja jatkotoimet

**Päätös: Hold (odotetaan)**

**Perustelut:**
- Nivelrikon osalta ennusteella ei ole kliinistä eikä mekanistista tukea: löydetty kirjallisuus koskee nivelinfektioita, ei nivelrikkoa. Näytön taso on L4 ja päätös Hold. Nivelreuma on lupaavampi mutta pelkästään prekliininen tutkimuskysymys.

<!-- review:begin fi-lic-20261106-daptomycin-1 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Nivelreuma on lupaavampi mutta pelkästään prekliininen tutkimuskysymys. Lisäksi daptomysiinillä ei ole tällä hetkellä voimassa olevaa myyntilupaa Suomessa.” Poistettu: ilmoitettu myyntilupien määrä tai tila ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-daptomycin-1 -->

**Etenemiseksi tarvitaan:**
- Valmisteyhteenvedon varoitukset ja vasta-aiheet (kriittinen puute, estää turvallisuusarvioinnin)
- Yksityiskohtaiset vaikutusmekanismitiedot
- Nivelreuman prekliinisten löydösten (NF-κB, kollageeniartriittimalli) itsenäinen toistaminen
- Farmakokineettinen ja turvallisuusarvio kroonista käyttöä varten, erityisesti lihastoksisuuden (myopatia, rabdomyolyysi) osalta
- Laskimoon annettavan lääkkeen soveltuvuus krooniseen nivelsairauteen sekä antoreitin yhteensopivuuden arviointi

<!-- review:begin fi-lic-20261106-daptomycin-2 -->

> **Tarkistuskorjaus (2026-11-06)**: Alun perin tässä luki: ”Laskimoon annettavan lääkkeen soveltuvuus krooniseen nivelsairauteen sekä antoreitin yhteensopivuuden arviointi / Markkinatilanteen selvitys, koska kaikki Suomen myyntiluvat on peruutettu” Poistettu: väite, että myyntiluvat olisivat peruttuja, lakanneita tai mitättömiä, ei vastannut myyntilupatietoja (EMA:n keskitetysti myönnetyt myyntiluvat, tilanne 2026-11-06). Ajantasaiset myyntilupien määrät ja tilat ovat pikakatsauksessa ja markkinatietojen taulukossa. Lähde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end fi-lic-20261106-daptomycin-2 -->

<!-- review:begin log -->

## Tarkistusloki

Alla on tämän sivun tarkistusloki: väitteet, jotka on tarkistettu virallisista myyntilupatiedoista (EMA:n keskitetysti myönnetyt myyntiluvat). Korjaukset koskevat vain perustietoja; mallin ennusteita, näytön tasoja ja johtopäätöksiä ei ole kirjoitettu uudelleen. Lause, jonka mukaan vaikutusmekanismitietoja ei ollut saatavilla, korvattiin otteella mainitusta virallisesta valmistetiedosta tai tietokannasta (epävirallisen käännöksen kera).

| Tarkistuspäivä | Kohta | Toimenpide | Lähde |
|------|------|------|------|
| 2026-11-06 | Poistettu: ”Lisäksi daptomysiinillä ei ole tällä hetkellä voimassa olevaa myyntilupaa Suomessa” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Poistettu: ”Markkinatilanteen selvitys, koska kaikki Suomen myyntiluvat on peruutettu” | Korjattu (päivitetty 2026-11-24; aiempi versio tallessa lokissa) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Taulukko: 2 myyntilupaa (Cubicin (EMEA/H/C/000637), Daptomycin Hospira (EMEA/H/C/004310)) ovat voimassa, ei peruutettuja | Korvattu ohjelmallisesti tuotetulla myyntilupataulukolla (aiemmin: Korjattu) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-20 | Lause ”vaikutusmekanismitietoja ei ole saatavilla” korvattu otteella yhdysvaltalaisesta valmistetiedosta | Lause puuttuvista vaikutusmekanismitiedoista korvattu lähteellisellä otteella | [DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8) |
| 2026-12-25 | Cubicin-valmisteen suomenkielisen valmisteyhteenvedon kohta 4.1 Käyttöaiheet lisätty lainauksena | Lähteistetty osio lisätty | [Cubicin — valmisteyhteenveto (EMA)](https://www.ema.europa.eu/fi/documents/product-information/cubicin-epar-product-information_fi.pdf) |

<!-- review:end log -->

## Vastuuvapauslauseke

Tämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.
Kliininen validointi vaaditaan ennen kliinistä käyttöä.

---

