# Data Inventory: Digital Access & Infrastructure Mapping in DRC Towns

**Research basis:** All entries drawn from primary sources downloaded and fully extracted (ARPTC T4-25/T1-26 PDFs; ITU IDI 2025 PDF; ITU via World Bank WDI API; GSMA DRC report PDF; World Bank DE4A report PDF). Verified facts only — no inferred town-level data.

**Key finding:** The finest verified geographic unit across ALL accessible sources is **province** (26 provinces, via ARPTC) or national/urban-rural category (via ITU/GSMA). No source provides town, territory, site, or grid-cell level data. Any claim of town-level digital access in DRC would require unpublished operator site data or geolocated household survey microdata.

---

## Dataset Inventory

| # | Dataset | Finest verified geographic unit | Year | Method | Sample / coverage | Source | Measures | Known gaps |
|---|---------|------|------|--------|-------------------|--------|----------|------------|
| 1 | ARPTC Observatoire du marché de la téléphonie mobile — T4-2025 | Province (26 provinces) | Q4 2025 (Dec 2025) | Operator declarations to regulator, consolidated by ARPTC | All 4 MNOs (Vodacom, Airtel, Orange, Africell); national + provincial subscriptions, penetration, revenue, traffic, ARPU | ARPTC (arptc.gouv.cd) | Subscriptions (mobile/internet/mobile money), revenue, traffic volumes (voice/SMS/data), ARPU, market shares | Not unique people (SIMs ≠ persons); population denominator is BCC estimate (112.2M, May 2025) not a census; no QoS, no device/smartphone ownership, no digital skills, no actual usage quality; no town/territory/site data |
| 2 | ARPTC Observatoire du marché de la téléphonie mobile — T1-2026 | Province (26 provinces) | Q1 2026 (Mar 2026) | Same as #1 | Same 4 MNOs; national + provincial | ARPTC | Same indicator set as #1 | Same gaps as #1 |
| 3 | ARPTC Bilan annuel indicateurs clés (2022–2023) | National only | 2022–2023 | Operator declarations | All 4 MNOs; annual aggregates | ARPTC | Subscriptions, penetration, revenue, ARPU, traffic, forecasts 2024–2027 | No provincial breakdown; outdated (does not reflect 2025–2026); no town data |
| 4 | ITU ICT Development Index (IDI) 2025 | National only | Reference year 2023 | ITU methodology; national submissions + imputation where missing | DRC as single economy; 10 indicators across 2 pillars (universal connectivity + meaningful connectivity) | ITU | Infrastructure availability (3G/4G coverage %), subscriptions, affordability basket prices, device ownership %, individuals using Internet | Several DRC values flagged † (estimated); 2-year data lag; no subnational breakdown; no usage quality, skills, or safety (excluded from index) |
| 5 | ITU via World Bank WDI (IT.NET.USER.ZS, IT.CEL.SETS.P2, IT.NET.BBND.P2) | National only | 2020–2024 (2025 null) | ITU national submissions distributed via WDI API | DRC national | ITU / World Bank | Mobile-cellular subscriptions per 100; individuals using Internet %; fixed broadband subscriptions per 100 | No subnational; no mobile internet vs general internet split; no traffic, revenue, QoS, device ownership |
| 6 | GSMA "Driving Digital Transformation in the DRC" | National; urban / peri-urban / rural area categories | Sept 2025 (data to ~2024/25) | GSMA Intelligence modelling + operator site data + GHSL population data | National population coverage by technology; urban/peri-urban/rural splits | GSMA | Infrastructure availability (coverage % by technology and area type); unique subscriber estimates (modelled); unique mobile internet users (modelled) | Coverage figures are area-category aggregates, NOT town-level; unique-user figures are model estimates not counts; no town, territory, or site data |
| 7 | World Bank DRC Digital Economy Assessment (DE4A) | National only | 2020 | Diagnostic framework; stakeholder interviews + secondary data | DRC national | World Bank | Policy/regulatory assessment; penetration estimates (~9% internet, ~38.7% mobile c.2020); broadband cost | Substantially outdated (2020); no subnational data; penetration figures predate 2021–2026 growth documented by ARPTC |

---

## Sample Indicator Table — Town-Level Mapping Feasibility

| Indicator | Latest verified value | Geographic unit verified | Can map at town level? | Basis / reason |
|-----------|----------------------|------------------------|------------------------|----------------|
| Total mobile subscriptions | 74,969,343 (Q1 2026) | National; province | **No** | ARPTC publishes national and 26-province totals only; no town breakdown of subscriptions |
| Mobile penetration (% of population) | 66.8% (Q1 2026) | National; province | **No** | Derived from subscriptions ÷ BCC population estimate; no town-level population or subscription data exists |
| Mobile internet subscriptions | 38,221,003 (Q1 2026) | National; province | **No** | ARPTC provincial table exists (T4-25); no town-level data |
| 3G population coverage | 68% national; 86% urban / 75% peri-urban / 36% rural | National; area-category | **No** | GSMA area-category aggregate from site data + GHSL; not town-resolved |
| 4G population coverage | 57% national; 62% urban / 16% peri-urban / 24% rural | National; area-category | **No** | Same as above; category ≠ town |
| Sector revenue | $632M (Q1 2026) | National; province | **No** | ARPTC provincial revenue table exists; no town revenue |

**Verdict:** None of the six indicators above can be genuinely mapped at town level using verified sources. The finest verified geographic unit is **province** (ARPTC) or national/urban-rural category (GSMA/ITU).

---

## What Would Be Required for Town-Level Mapping

| What you want to measure | Data needed | Is it publicly available for DRC? | Notes |
|-------------------------|-------------|-----------------------------------|-------|
| Infrastructure availability (cell tower locations, technology per site, backhaul) | Operator site/radar data | **No** | Held by MNOs and ARPTC internally; not published |
| Subscriptions by town | Town-level subscriber counts from operator declarations | **No** | ARPTC publishes only national + provincial |
| Unique people reached / actual usage | Geolocated household survey with ICT module, or operator active-user data by location | **No** | INS NADA microdata access is "sur demande"; no public ICT-specific microdata found |
| Service quality (QoS, speeds, latency) | Drive-test or crowdsourced data (e.g., nPerf, Ookla) by town | **No** | Not found in verified sources for DRC |

**Do not** convert province-level figures into town-level facts, and do not infer coverage for towns where no data exists.
