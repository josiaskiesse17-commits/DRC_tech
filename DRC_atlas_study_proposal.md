# Proposal: DRC Digital Technology Atlas — Mixed-Methods Study (4 Months)

**Scope constraint:** The DRC covers ~2.34 million km² across 26 provinces with an estimated ~112M population. Four months and university-level resources cannot support a nationally representative sample. This design produces **subnational, purposively sampled evidence** for selected towns only. No national representativeness is claimed or implied.

---

## PART A: SECONDARY-DATA ANALYSIS (Months 1–2)

**Objective:** Compile, harmonize, and gap-map all available secondary evidence before any fieldwork.

### Research questions (secondary)
1. What are the latest nationally and provincially published indicators for mobile subscriptions, penetration, mobile internet, mobile money, sector revenue, ARPU, and traffic volumes (ARPTC observatories, 2022–2026)?
2. What are the ITU/WDI and ITU IDI indicators for DRC, and what years/reference periods do they cover?
3. What is the provincial variation in mobile/internet/mobile-money penetration per ARPTC T4-2025?
4. What is the finest geographic unit for which any primary source publishes data?
5. What indicators are published at national level only (and therefore cannot be downscaled)?

### Inclusion criteria for sources
- **Publisher type:** Congolese government/regulator (ARPTC, INS, BCC, Ministry of Digital), ITU, World Bank WDI, GSMA, peer-reviewed journal using primary data.
- **Geographic coverage:** Must state coverage (national / province / town / site).
- **Temporal coverage:** Publication date and data reference year must be stated.
- **Method transparency:** Numerator definition, denominator, and data collection method must be stated or inferable from the publisher's own document.
- **Accessibility:** Full document must be downloadable and readable (search snippets alone are excluded).
- **Exclusion:** Opinion pieces, consultant slide decks without underlying data, sources that cannot be opened/verified, and any figure that cannot be traced to a stated numerator/denominator.

### Indicator definitions (secondary layer)

| Indicator | Definition | Numerator | Denominator | Source | Geographic level |
|-----------|-----------|-----------|-------------|--------|------------------|
| Total mobile subscriptions | Active SIMs (prepaid + postpaid, 90-day activity) | Count of active SIMs | Population estimate | ARPTC observatory | National, province |
| Mobile penetration | Subscriptions per 100 inhabitants | Active SIMs | BCC population estimate (112,232,330) | ARPTC observatory | National, province |
| Mobile internet subscriptions | Active mobile-internet SIMs | Count | Population estimate | ARPTC observatory | National, province |
| Mobile internet penetration | Mobile-internet subs per 100 inhabitants | Mobile-internet subs | BCC estimate | ARPTC observatory | National, province |
| Mobile money subscriptions | Active mobile-money accounts (90-day inactivity rule) | Count | Population estimate | ARPTC observatory | National, province |
| Sector revenue | Total TTC telecom revenue | USD | — | ARPTC observatory | National, province |
| ARPU global | Average revenue per subscription per month | Revenue / subs / months | — | ARPTC observatory | National |
| Individuals using the Internet | % of individuals who used Internet (any location, last 3 months) | Count of users | Population estimate | ITU via WDI | National (2024) |
| Mobile-cellular subs per 100 | ITU-standard subscription density | Subs | ITU/UN population | ITU via WDI | National (2024) |
| 3G / 4G population coverage | % population within range of network | Population covered | Total population | GSMA/GHSL (modelled); ITU (regulator submission) | National; urban/peri-urban/rural category |
| Data affordability | Data-only mobile basket as % of monthly GNI per capita | Basket price | Monthly GNI p.c. | ITU ICT Price Baskets | National (2025) |

**What secondary analysis cannot do:** Produce town-level indicators. All sources above are national or provincial (ARPTC) or national only (ITU/WDI, GSMA coverage categories). No town-level indicator exists in any verified source.

**Deliverable (end of Month 2):** A source-and-indicator registry, a gap map (which indicators exist at which level and year), and a shortlist of candidate towns for fieldwork.

---

## PART B: NEW FIELDWORK (Months 2–4)

### Research questions (primary)
1. In the selected towns, what is the share of households with at least one internet-capable device, and what share of individuals used the internet in the last 3 months?
2. What is observed 2G/3G/4G signal availability and measured download/upload speed at sampled points in each town?
3. What are the main affordability, skills, and infrastructure barriers to internet use reported by residents?
4. How do field-observed coverage and usage compare to secondary (ARPTC/GSMA) provincial figures for the provinces containing the selected towns?

### Geographic sampling design (purposive, not probabilistic)

**Design principle:** With four months and limited resources, a national probability sample is infeasible. Towns are selected purposively to maximize variation along three axes: (a) province, (b) urban/rural/peri-urban, (c) mined/economic vs. non-mined vs. conflict-affected.

**Proposed town selection (6 towns, illustrative):**
- Kinshasa (urban, capital, highest penetration)
- Lubumbashi / Haut-Katanga (urban, mining, high penetration)
- Goma / Nord-Kivu (urban, conflict-affected)
- Kisangani / Tshopo (regional city, intermediate)
- A rural territory centre in Equateur or Tshuapa (low penetration per ARPTC)
- A peri-urban settlement on the outskirts of Kinshasa or Lubumbashi

**Sampling within each town:** Enumeration areas (EAs) selected purposively (not randomly) to cover central, peripheral, and informal settlements. Within each EA, households selected via random-walk or every-nth dwelling. Target: 30–40 households per town, ~200 households total.

**Explicit statement:** This is a **non-probability, purposive sample**. Results generalize only to the sampled towns/EAs, not to DRC, not to any province, and not to "rural DRC" or "urban DRC" as categories. No sampling weights are produced. Confidence intervals are not valid for national inference.

### Field instruments

**Instrument 1: Household survey (tablet/paper, ~25 minutes)**
- Household roster: age, sex, education, employment of all members
- Device ownership: smartphone, feature phone, computer, tablet (count by type)
- Individual internet use (last 3 months): yes/no, location (home, work, school, cybercafé), device used
- Mobile money use: yes/no, frequency, purpose
- Main SIM operator(s), number of SIMs per person
- Monthly spend on airtime/data (USD and CDF)
- Main barrier to internet use (cost, no device, no signal, no skills, no electricity, language, security)
- Electricity access (grid, solar, generator, none) and hours of supply per day

**Instrument 2: Key informant interview (town level, ~45 minutes)**
- Local authority, telecom agent/representative, cybercafé operator, school head, health worker
- Perceived coverage quality by neighborhood
- Recent network outages, their duration and cause
- Price of 1GB data bundle by operator (observed, not recalled)
- Presence of public Wi-Fi, digital training, e-government access points

**Instrument 3: Infrastructure audit & speed test (enumerator-administered)**
- At 5–10 fixed points per town (market, admin centre, school, clinic, residential centre, outskirts):
  - GPS coordinate
  - Observed network technology (2G/3G/4G/5G/none) from two different operator SIMs
  - Signal strength (bars, dBm if device allows)
  - Download/upload speed (Ookla Speedtest or equivalent, 3 trials per point)
  - Time of day, weather

### Field team and logistics
- 1 principal investigator (university faculty)
- 2–3 research assistants (fluent in French and local languages: Lingala, Swahili, Tshiluba, Kongo as applicable)
- 1 driver, 1 vehicle
- Budget for transport, accommodation, airtime/data for speed tests, participant incentives (mobile airtime top-up)
- Estimated field duration: 6–8 weeks (Months 2–4), with Month 1 for secondary analysis and instrument finalization, Month 4 for analysis and report writing

---

## PART C: VALIDATION AND TRIANGULATION

1. **Secondary-vs-primary comparison:** For each selected town's province, compare field-measured household internet use and observed coverage to ARPTC provincial penetration and GSMA provincial/category coverage. Report divergences explicitly; do not smooth them away.
2. **Operator cross-check:** Compare self-reported main operator and SIM counts against field-observed signal availability from two operators at each audit point.
3. **Speed-test consistency:** Three trials per point; use median, discard outliers >2× median.
4. **Inter-rater reliability:** Two enumerators independently record technology/signal at 10% of audit points; compute agreement.
5. **Recall bias mitigation:** Ask about last-3-month internet use (not last year); ask about monthly spend with reference to specific bundle prices shown on a prompt card.
6. **Negative controls:** Ask about services known to be absent (e.g., 5G) to detect over-reporting.

---

## PART D: ETHICS AND DATA PROTECTION

- **Informed consent:** Written or oral (recorded) consent in French/local language before any survey/interview; participants may withdraw at any time.
- **Anonymity:** No names, phone numbers, or GPS coordinates precise enough to identify a household are stored in the analysis dataset. GPS coordinates are jittered (±100 m) or aggregated to EA level.
- **Data storage:** Encrypted devices; survey data on password-protected server; raw audio of interviews deleted after transcription.
- **Risk:** Security in conflict-affected areas (e.g., Nord-Kivu). Field team avoids high-risk zones; security briefing before travel; check-in protocol.
- **IRB:** Institutional review board approval obtained before fieldwork; research authorization from relevant DRC ministries/provincial authorities.
- **No incentives that coerce:** Airtime top-up of modest value only; no payment for disclosure of sensitive information.

---

## PART E: UNCERTAINTY HANDLING

1. **Sampling uncertainty:** State explicitly that results are not nationally representative; report descriptive statistics (means, proportions) for sampled towns only, with no margin of error generalized beyond the sample.
2. **Measurement uncertainty:** Speed tests vary by time of day and network load; report time-of-day and use median of 3 trials.
3. **Missing data:** Report item non-response rates; do not impute at town level with small n.
4. **Secondary-source uncertainty:** Carry forward known limitations (e.g., ARPTC population denominator is a BCC estimate, not a census; GSMA coverage is modelled; ITU IDI DRC values are estimated †).
5. **Uncertainty display:** In the atlas, each town's indicators are shown with a confidence qualifier (e.g., "observed," "modelled from secondary," "survey estimate, n=35") and a data-quality flag.

---

## PART F: REPRODUCIBILITY PLAN

1. **Protocol:** Full study protocol (instruments, sampling rules, field procedures, analysis plan) published before fieldwork begins.
2. **Code:** All cleaning and analysis scripts (R or Python, version-controlled) released under an open license; raw data (anonymized) released with a data dictionary.
3. **Instrument copies:** Blank survey, interview guide, and audit form archived.
4. **Sampling frame:** List of selected towns, EAs, and rationale for selection documented and reproducible.
5. **Pre-registration:** Study registered (e.g., OSF or university repository) before data collection.
6. **Secondary data:** All source URLs, access dates, and downloaded copies archived; any figure used traces to a specific page/table in a specific document.

---

## PART G: WHAT CAN AND CANNOT BE CREDIBLY CLAIMED AT TOWN LEVEL

### Can credibly claim (for sampled towns only)
- Observed 2G/3G/4G signal presence at specific audit points (with GPS, date, time, operator).
- Measured download/upload speed at those points (median of trials).
- Share of surveyed households in that town owning a smartphone/feature phone (with n and non-response rate).
- Share of surveyed individuals in that town who used the internet in the last 3 months (with n).
- Self-reported main barriers to internet use in that town.
- Comparison of town-level field findings to the ARPTC provincial figure for the province containing the town (noting divergence).

### Cannot credibly claim (under this design)
- National representativeness for DRC, any province, or "urban DRC" / "rural DRC."
- Town-level penetration rates that generalize to all residents of that town (small, non-random n).
- Coverage for an entire town based on 5–10 audit points (coverage is spatially heterogeneous).
- Causality (e.g., "low coverage causes low usage").
- Change over time (single cross-section; no baseline).
- Validity of any town not included in the sample.

### What the atlas will contain
- Town-level profiles for the ~6 sampled towns, each with observed + surveyed indicators, data-quality flags, and explicit limits.
- Provincial context from ARPTC/ITU secondary sources (clearly separated from town-level primary data).
- A gap map showing where no data exists (most of DRC's territory and most towns).

**Bottom line:** This study produces a credible, evidence-based atlas for a small, purposively selected set of towns, grounded in verified secondary sources and transparent primary fieldwork. It deliberately does not—and cannot—claim national representativeness or comprehensive town-level coverage of the DRC within four months.
