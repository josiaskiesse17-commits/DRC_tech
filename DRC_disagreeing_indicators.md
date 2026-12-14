# Disagreeing Indicators in DRC's Digital Landscape — Source Comparison

**Research basis:** All figures below drawn from primary sources downloaded and fully extracted (ARPTC T4-25/T1-26 PDFs; ITU IDI 2025 PDF; ITU via World Bank WDI API; GSMA DRC report PDF). Verified facts are separated from estimates. No claims rely on search snippets.

Source links:
- ARPTC T4-25: https://arptc.gouv.cd/app/uploads/2026/04/ARPTC_RAPPORT-T4-25_10-04-2026.pdf
- ARPTC T1-26: https://arptc.gouv.cd/app/uploads/2026/06/ARPTC_RAPPORT-T1-26_15-06-26-OK.pdf
- ITU IDI 2025: https://www.itu.int/dms_pub/itu-d/opb/ind/D-IND-ICT_MDD-2025-1-PDF-E.pdf
- ITU via World Bank WDI: https://api.worldbank.org/v2/country/COD/indicator/IT.NET.USER.ZS?format=json&date=2020:2025 (and IT.CEL.SETS.P2)
- GSMA DRC report: https://www.gsma.com/about-us/regions/africa/wp-content/uploads/2025/09/GSMA-DRC-DIGITAL-ECONOMY-REPORT-18-SEPTEMBER.pdf

---

## Indicator 1: Internet use / penetration

| Source | Figure | Date | Definition (numerator) | Denominator | Method |
|--------|--------|------|------------------------|-------------|--------|
| ARPTC Observatoire T4-25 / T1-26 | Mobile internet **subscription** penetration: 33.0% (Q4-25), 34.1% (Q1-26); annual 2025 = 32.95% | Q4-25 / Q1-26 | Active mobile-internet subscriptions (SIMs, 90-day activity) | 112,232,330 (Banque Centrale du Congo estimate, May 2025) | Operator declarations consolidated by ARPTC |
| ITU via World Bank WDI (IT.NET.USER.ZS) | Individuals using the Internet: 19.67% | 2024 | % of individuals who used the Internet (from any location) in the last 3 months | UN/World Bank population estimate (ITU/WDI) | National statistical submission to ITU, distributed via WDI |
| GSMA DRC report (Sep 2025) | Unique mobile internet users ≈ 18.1M ≈ 17% of population; mobile internet **connections** ≈ 33M ≈ 35% | ~2024/25 | Model-estimated unique people vs SIM connections | GSMA population estimate | GSMA Intelligence surveys + modelling |
| ITU IDI 2025 (Annex 2) | Individuals using the Internet ≈ 30.5% (flagged † = estimated) | Reference year 2023 | % using Internet | ITU population estimate | ITU national submission; estimate where missing; 2-year data lag |

### Are these contradictory?
**No.** They measure different things:
- ARPTC counts **SIMs/subscriptions** (mobile subscriptions per 100 inhabitants). A value over 100% means SIM subscriptions exceed the population count — this occurs when individuals hold multiple SIMs. This does **not** mean that more than 100% of people personally own mobile phones.
- ITU WDI counts **unique people** who used the Internet in the last 3 months → lower figure (19.7% in 2024).
- GSMA's **unique-user model** (≈17%) aligns with ITU WDI's people-based approach; GSMA's **connections** figure (≈35%) aligns with ARPTC's subscription-based approach.
- ITU IDI's 30.5% (2023, estimated) sits between, reflecting a different year and imputation.

ARPTC itself notes penetration is "subscriptions ÷ population" and that population may be growing faster than the mobile base. So ARPTC's 33–34% and ITU's 19.7% are **not** contradictory: one is SIM penetration, one is individual use, on different denominators and dates.

### Recommendation
- **Market/subscription size (e.g., SIMs in use, data traffic):** use **ARPTC** (33.0% Q4-25 / 34.1% Q1-26 mobile internet subscription penetration).
- **Cross-country comparable "people using Internet":** use **ITU WDI** (19.67%, 2024).
- **Actual people reached (unique users):** use **GSMA unique-user estimate** (≈17%) — label as modelled.
- **Do not** combine ARPTC subscription % with ITU unique-person % as if they measure the same thing.

---

## Indicator 2: Mobile subscriptions / penetration

| Source | Figure | Date | Definition | Denominator | Method |
|--------|--------|------|------------|-------------|--------|
| ARPTC T4-25 / T1-26 | Mobile penetration: 65.9% (Q4-25), 66.8% (Q1-26); 73.93M / 74.97M subscriptions | Q4-25 / Q1-26 | Total active mobile subscriptions (SIMs, incl. prepaid + postpaid) | 112,232,330 (BCC estimate, May 2025) | Operator declarations |
| ITU via World Bank WDI (IT.CEL.SETS.P2) | Mobile-cellular subscriptions per 100 people: 58.53 | 2024 | Mobile-cellular subscriptions per 100 inhabitants | ITU/UN population estimate | ITU national submission via WDI |
| GSMA DRC report | 69.5M subscriptions (Q2 2025), penetration ≈ 62%; unique subscribers ≈ 37M ≈ 1/3 of population (≈33% unique penetration) | Q2 2025 | Subscriptions; and model-estimated unique people | ARPTC (subscriptions); GSMA population (unique) | ARPTC data; GSMA surveys+modelling |

### Are these contradictory?
**Partly, but explainable:**
- **Denominator difference:** ARPTC uses the BCC estimate (112.2M); ITU WDI uses its own UN-based population estimate. A larger denominator (ITU) yields a lower per-100 figure (58.53) even for similar subscription counts.
- **Date difference:** ARPTC Q4-25/Q1-26 vs ITU WDI 2024 vs GSMA Q2-25 — subscriptions grew ~15% YoY, so later dates show higher figures.
- **Subscriptions vs unique people:** ARPTC/ITU count SIMs (~66%/58 per 100); GSMA's unique-subscriber figure is ≈33% of population because many Congolese hold multiple SIMs. Kinshasa alone at 135.2% penetration means SIM subscriptions exceed the population count — this does **not** mean that more than 100% of people personally own mobile phones.

So ARPTC 65.9% and ITU 58.5 per 100 are **not directly contradictory** — different denominators and dates. GSMA's 62% (Q2-25) sits between ARPTC's Q4-25 (65.9%) and ITU's 2024 (58.5), consistent with growth over time.

### Recommendation
- **Congolese regulatory/market analysis:** use **ARPTC** (65.9% Q4-25 / 66.8% Q1-26).
- **Cross-country benchmarking:** use **ITU WDI** (58.53 per 100, 2024) — standardized denominator.
- **People actually reached (unique users):** use **GSMA unique-subscriber estimate** (≈33% of population, ≈37M) — label as modelled.
- **Do not** treat ARPTC's SIM-based penetration as individual coverage.

---

## Indicator 3: 3G / 4G population coverage

| Source | Figure | Date | Definition | Denominator | Method |
|--------|--------|------|------------|-------------|--------|
| GSMA DRC report | 3G coverage 68% national; 4G coverage 57% national (urban 62%, peri-urban 16%, rural 24% for 4G) | ~2024/25 | % of population within range of a mobile broadband network | GSMA/GHSL population grid | Operator site data + GHSL population data (GoYo Analytics); settlement marked covered if ≥50% population covered |
| ITU IDI 2025 | 3G and 4G coverage are IDI "meaningful connectivity" indicators; DRC annex values present but flagged/estimated (†) and text-extraction of the annex column alignment is unreliable | Reference year 2023 | % of population covered by at least a 3G / 4G-LTE network | ITU population estimate | National regulator (ARPTC) submission to ITU; estimates where missing |

### Are these contradictory?
**Not clearly — they differ in date and method, so they may not be measuring the same moment.**
- GSMA (~2024/25) reports higher coverage (3G 68%, 4G 57%) derived from **operator site data overlaid on GHSL population data** — a bottom-up, propagation/population-grid method.
- ITU IDI (reference year 2023) relies on **regulator submissions**, with DRC coverage values flagged as estimates (†). The ITU figure is older by ~1–2 years and methodologically top-down.

A real increase between 2023 and 2024/25 (GSMA notes 4G rose from 42% in 2020 to 57%) could explain the gap; alternatively, the two methods (site-data+GHSL vs regulator submission) may simply disagree. Without the underlying ITU annex values cleanly separable, I cannot declare them truly contradictory — they are **different measurements at different times by different methods**.

### Recommendation
- **Most recent + subnational (urban/peri-urban/rural) coverage:** use **GSMA** (3G 68%, 4G 57%; rural 4G only 24%) — but label as GSMA/GHSL modelled coverage, not ARPTC-certified.
- **Cross-country standardized coverage comparison:** use **ITU IDI**, but note DRC coverage values are estimated (†) and refer to 2023.
- **Do not** cite GSMA's 68%/57% as ARPTC official figures, and do not average them with ITU's 2023 figures.

---

## Summary guidance

| Question | Recommended figure | Source | Caveat |
|----------|-------------------|--------|--------|
| How many mobile SIMs are active? | 74.97M (Q1-26) | ARPTC T1-26 | Subscription count, not people |
| What share of people use the Internet? | 19.67% (2024) | ITU WDI | Unique people, last-3-months use |
| What share of people have mobile internet access (unique)? | ≈17% (≈18.1M) | GSMA | Modelled estimate |
| Mobile penetration for cross-country ranking | 58.53 per 100 (2024) | ITU WDI | Standardized denominator |
| Rural 4G coverage | 24% (rural) | GSMA | Modelled site-data+GHSL |
| Regulator-certified market penetration | 66.8% (Q1-26) | ARPTC T1-26 | BCC population denominator; SIMs not people |

**Cross-cutting warning:** None of these sources publish town-level data (finest verified unit = province, per ARPTC). All national/provincial figures must not be downscaled to towns.
