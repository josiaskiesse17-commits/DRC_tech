# Data Inventory Methodology & Source-Search Log

**Working directory:** C:\Users\pc\Documents\LAU\DRC_tech  
**Research date:** 2026-12-13  
**Working directory:** C:\Users\pc\Documents\LAU\DRC_tech  
**Register file:** C:\Users\pc\Documents\LAU\DRC_tech/DRC_evidence_register.csv (66 records)

---

## Methodology

### Purpose
This document describes how the DRC digital technology evidence register was compiled, how geographic data was sourced, and how the atlas presents verified evidence.

### Evidence Hierarchy
1. **Primary sources** — original DRC government, regulator, statistics-agency, university, organization, and funder documents downloaded and read in full.
2. **Secondary sources** — used only to find leads; claims traced to primary evidence where possible and labeled as such.
3. **Estimates/modelled figures** — explicitly labeled; not treated as measurements.

### Verification Status Definitions
- **Directly verified** — full source document downloaded and text extracted; figures confirmed against the primary document.
- **Secondary-source report** — figure reported by a secondary outlet (news, aggregator) citing a primary source; primary document not directly opened.
- **Estimated** — figure is a model output, projection, or imputed value explicitly labeled as such by the publisher.
- **Unverified** — source could not be accessed or claim could not be confirmed.

### Geographic Precision Rule
No town-level figure is inferred from a province-level figure. Records with "Town" geographic precision are based on sources that explicitly name a town. Records with "Province" precision are based on ARPTC Tableau 3 provincial breakdowns. Records with "National" precision are based on national-level data only.

### Missing Data Convention
"not found in the sources searched" is used, not "does not exist." Missing values are left blank, never invented.

---

## Source-Search Log

| Search # | Date | Query / target | Result | Sources found | Sources accessible |
|----------|------|----------------|--------|---------------|-------------------|
| S1 | 2026-12-13 | ARPTC observatory reports (T4-25, T1-26, T2-26, BILAN 2022-2023) | 4 reports located | 4 | 3 PDFs opened; T2-26 PDF returned HTTP 404 |
| S2 | 2026-12-13 | ITU IDI 2026 report and dataset | 1 report | 1 | PDF opened; DRC row in Table 1 confirmed |
| S3 | 2026-12-13 | ITU via World Bank WDI API | 3 indicators | 1 API | JSON responses received |
| S4 | 2026-12-13 | GSMA DRC Digital Economy Report | 1 report | 1 | PDF opened; text extracted |
| S5 | 2026-12-13 | World Bank DE4A DRC 2020 | 1 report | 1 | PDF opened; text extracted |
| S6 | 2026-12-13 | StatOrigin ITU archive for DRC | 1 archive page | 1 | Page fetched; ITU citations confirmed |
| S7 | 2026-12-13 | UN DESA EGDI 2026 (EKAP portal) | 1 country page | 1 | Page fetched |
| S8 | 2026-12-13 | WIPO GII 2026 (DRC ranking) | 1 ranking PDF + results page | 2 | PDF opened; text extracted |
| S9 | 2026-12-13 | Portulans NRI 2025 | 1 full report | 1 | PDF opened; exclusion language confirmed |
| S10 | 2026-12-13 | ARPTC Internet observatory S2-2023 | URL returns HTTP 404 | 1 attempted | Not accessible |
| S11 | 2026-12-13 | ITU Dakar UMC presentation (ARPTC contribution) | HTML error page | 1 attempted | Not accessible |
| S12 | 2026-12-13 | INS publications and archivage | Pages load but no ICT indicators | 2 attempted | No ICT-specific indicators published; NADA microdata access restricted |
| S13 | 2026-12-13 | DRC digital strategy, PNN, government projects | Multiple sources | 4 | FEC article, Vatican News, Digital Congo, Bankable accessed |
| S14 | 2026-12-13 | World Bank / AFDB / Mission 300 energy and digital projects | Multiple sources | 3 | Mission 300 progress report, World Bank compact PDF, MRHE page accessed |
| S15 | 2026-12-13 | DRC tech hubs, incubators, innovation centres | Multiple sources | 7 | FEC, Numerico.cd, The Pulse, Silikin Village, MAYELAB, Bankable accessed |
| S16 | 2026-12-13 | DRC startups, funding rounds | StartupList Africa, TechCabal, Y Combinator, Bankable | 6 | StartupList Africa, TechCabal, Y Combinator, LinkedIn, Bankable accessed |
| S17 | 2026-12-13 | DRC universities, digital skills, research centres | UNIKIN, MINESU, CRIA | 4 | UNIKIN publications, MINESU curriculum PDF, CRIA social media accessed |
| S18 | 2026-12-13 | DRC electricity access, SNEL performance | SNEL, MRHE, ACP, IFRI, Digital Congo, Mission 300 | 6 | SNEL indicators PDF, MRHE compact page, ACP article, IFRI report accessed |
| S19 | 2026-12-13 | DRC cybersecurity, data protection, Code du numérique | ARE, Journal Officiel, Africa Data Protection, APC | 4 | ARE PDF, droitnumerique.cd, africadataprotection.org guide accessed |

**Documents searched but not accessible:** ARPTC T2-26 PDF, ARPTC Internet observatory S2-2023, ITU Dakar presentation, INS ICT publications.

---

## Geographic Data Sources

| Dataset | Source | Date/Version | License | Use |
|---------|--------|--------------|---------|-----|
| DRC Province Boundaries (ADM1) | geoBoundaries / HDX | 2017-2019 | ODC-ODbL | Province polygons on map |
| DRC Major Cities (179 cities) | HDX / OCHA Field Information Services Section (SHP, parsed from DBF) | 2018-09-06 | Public Domain / CC0 | City reference points only |
| OpenStreetMap tiles | OpenStreetMap contributors | Live | ODbL | Basemap |
| Leaflet.js | Leaflet contributors | 1.9.4 | BSD 2-Clause | Map library |

**City gazetteer notes:** Coordinates were read from the `latitude` and `longitude` attribute fields in the DBF component of the ESRI Shapefile package. The dataset contains 179 city records with name, province, and coordinates. These are gazetteer reference points only — they are not technology data and do not indicate that digital infrastructure exists in each city.

---

## Data Counts Reconciliation

The DRC evidence register contains **66 total records** across all geographic levels:

| Geographic Level | Record Count | Verification Breakdown |
|-----------------|--------------|----------------------|
| National | 55 indicators | 47 directly verified, 6 secondary-source report, 2 unverified |
| Province | 6 indicators | 6 directly verified |
| Town / Site | 2 indicators | 2 directly verified |
| National category | 3 items | contextual data (not indicators) |
| **Total** | **66** | |

**Note:** The 47 directly verified national indicators count refers only to the national-level subset. A CSV-to-JSON match demonstrates data-transfer consistency, not that every underlying fact is true. Each figure remains subject to the limitations of its original source.

---

## Data Limitations

### Geographic Coverage
- **No town-level indicator data:** No source in the register provides town-level digital technology indicators (mobile penetration, internet use, etc.). Town markers show only project locations with verified coordinates.
- **Province coverage:** Only 6 of 26 provinces have indicator data.
- **Fixed broadband data:** Unavailable (ARPTC S2-2023 internet observatory is inaccessible — HTTP 404).

### Conflicting Figures
The following indicators have conflicting values across sources. They are kept separate and **not averaged**:

| Indicator | Source A | Source B | Reason |
|-----------|----------|----------|--------|
| Electricity access rate | 21.5% (ACP/Presidency, 2025) | ~22.1% (World Bank), 7.4% (ARE) | Different denominators, methodologies, reference years |
| Mobile money agents | 4,570 (UNCDF, data to Dec 2022) | 722,801 registered / 47% active (BCC 2023) | Different definitions, dates, scopes |
| National mobile subscriptions | 73,928,980 (ARPTC Tableau 1) | 74,079,901 (ARPTC Tableau 3 provincial sum) | 150,921 difference; unexplained by ARPTC |

### Important Interpretive Notes

**Subscription penetration vs. unique people:** Mobile penetration figures (e.g., Kinshasa 135.2%, Haut-Katanga 163.3%) represent **mobile subscriptions per 100 inhabitants**, not unique people. A value over 100% means the number of SIM subscriptions exceeds the population count, which occurs when individuals hold multiple SIMs. This does **not** mean that more than 100% of people personally own mobile phones. The provincial population denominator is from ARPTC reporting and its source is **not independently cited**.

**No town-level indicator data:** No source in the sources searched provides town-level digital technology indicators. Statements such as "no town-level data" mean "no town-level data was found in the sources searched" — they do not assert that such data does not exist anywhere.

**Population denominator:** The ARPTC provincial population figures sum to 98,370,000, which differs from the national BCC estimate of 112,232,330. The source of the provincial population figures is not cited in the ARPTC report.

---

## Files in This Package

| File | Description |
|------|-------------|
| DRC_evidence_register.csv | 66 records, 34 fields |
| generate_evidence_register.py | Python script used to generate the CSV |
| DRC_EVIDENCE_REGISTER_METHODOLOGY.md | This document |
