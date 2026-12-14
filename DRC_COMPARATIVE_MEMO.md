# DRC Comparative Case-Study Memo
## Candidate Country Selection and Comparative Analysis Framework

**Working directory:** C:\Users\pc\Documents\LAU\DRC_tech
**Register file:** DRC_comparative_case_study_register.csv (16 records, 34 fields)
**Memo date:** 2026-12-14

---

## PART 1: Candidate Country Selection

### Selection Criteria

Candidate countries were selected based on similarity to DRC across six dimensions:

| Criterion | DRC Profile | Rationale for Inclusion |
|-----------|-------------|------------------------|
| Income level | Low income (GNI per capita ~$450-590) | Comparable fiscal constraints and affordability challenges |
| Population | ~112 million | Large domestic market; scale challenges for infrastructure |
| Territory | ~2.34 million km² | Geographic dispersion increases deployment costs |
| Rural population | ~53% | Last-mile connectivity and rural electrification are binding constraints |
| Conflict/fragility | Conflict-affected (east); fragile institutions | Security and governance challenges affect rollout |
| Electricity access | ~21.5% (2025) | Power is a binding constraint for network operation |
| Starting connectivity | Mobile penetration 66.8% (Q1 2026); internet 19.7% (2024) | Very low base; rapid growth possible |
| Institutional capacity | Weak regulator; limited state capacity | Regulatory reform and implementation challenges |

### Candidate Countries Considered (7)

| Country | Income | Population | Territory | Rural % | Conflict | Electricity | Starting Connectivity | Institutional Capacity | Selected? |
|---------|--------|------------|-----------|---------|----------|-------------|----------------------|----------------------|-----------|
| Ethiopia | Low | ~120M | Large | High | Yes (Tigray, Amhara, Oromia) | ~50% | Very low | Weak/modest | Yes |
| Nigeria | Lower-middle | ~220M | Large | Moderate | Yes (NE) | ~55% | Moderate (52% broadband) | Modest | Yes |
| Tanzania | Low | ~65M | Large | High (~70%) | No | ~43% hamlets | Moderate (81% mobile broadband coverage) | Modest | Yes |
| Uganda | Lower-middle | ~47M | Moderate | High | Yes (North, past) | ~57% | Moderate | Modest | Yes |
| Rwanda | Lower-middle | ~14M | Small | High | Post-conflict | ~58% | Moderate (31% mobile internet) | Strong | Yes |
| Kenya | Lower-middle | ~55M | Moderate | Moderate | No | ~75% | High | Modest/Strong | No (too advanced) |
| Bangladesh | Lower-middle | ~170M | Moderate | High | Past | ~75% | Moderate | Modest | No (different continent, different context) |

### Countries Selected for Deeper Research (5)

**Ethiopia, Nigeria, Tanzania, Uganda, Rwanda**

Rationale: These five span the range of DRC-relevant conditions:
- **Ethiopia**: Most similar on population, income, rural %, conflict, state-led telecom→liberalization
- **Nigeria**: Largest African economy; conflict; privatized telecom; vibrant startup ecosystem; right-of-way reform
- **Tanzania**: Mobile money leader; rural electrification via REA; UCSAF universal access fund; competitive MNO market
- **Uganda**: Conflict-affected north; mobile money leader; PAYG solar pioneer; DCE last-mile model
- **Rwanda**: Post-conflict governance; digital ambition; Irembo e-government; institutional capacity (positive outlier)

---

## PART 2: Comparative Case-Study Register

The register (DRC_comparative_case_study_register.csv) contains 16 initiative-level records across the 5 countries:

| Country | Records | Topic Areas Covered |
|---------|---------|-------------------|
| Ethiopia | 4 | Connectivity (2), Digital public services (1), Electricity-fiber sharing (1), Affordable devices (1 proposed) |
| Nigeria | 3 | Connectivity (2), Startups/innovation (1) |
| Tanzania | 3 | Connectivity (1), Digital public services (1), Electricity (1) |
| Uganda | 3 | Digital public services (1), Affordable devices (1), Digital skills (1) |
| Rwanda | 3 | Digital public services (1), Connectivity (1), Digital skills (1) |

All 16 records are directly verified against primary sources (World Bank, GSMA, NCC, IFC, UNCDF, World Bank, MINICT, etc.). Each record includes: starting conditions, responsible organizations, dates, financing, targets, delivered outcomes, target-vs-outcome gaps, evidence of causal impact, indicator definitions, and limitations.

---

## PART 3: Comparative Matrix

| # | Problem Addressed | Initiative (Country) | Evidence of Results | Conditions That Helped | Conditions That Limited | Differs from DRC? | Adaptable to DRC? | Needs Modification? | Do Not Transfer Without More Evidence? |
|---|-------------------|---------------------|--------------------|----------------------|----------------------|-------------------|-------------------|---------------------|--------------------------------------|
| 1 | Monopoly telecom; low coverage | Safaricom Ethiopia second license (ETH) | Subscriptions 44.2M→87.6M; 4G 6%→40%+; data prices -70% | Competitive auction; regulator established; infrastructure sharing | EthioTel dominance; ARPU ~$1; no fresh investment; app blocking | DRC also has 4 MNOs but weak regulator | Yes — license auction model | Yes — ensure level playing field | Yes — prevent incumbent app blocking |
| 2 | Mobile money deregulation | telebirr / M-PESA Ethiopia (ETH) | 53M telebirr accounts; 10.8M M-PESA accounts | Non-bank operator model; deregulation | EthioTel blocking Safaricom mPesa | DRC has mobile money but weak interoperability | Yes — non-bank mobile money | Yes — enforce interoperability | Yes — prevent anti-competitive blocking |
| 3 | Electricity-fiber sharing | EEP/EEU fiber and pole leasing (ETH) | 22,000 km fiber; 10,000+ km leased; 7% pole use | State utilities as infrastructure partners | Only 7% poles used; last-mile gaps | DRC has SNEL fiber but underutilized | Yes — utility fiber sharing | Yes — mandate pole access | Yes — verify pole ownership data first |
| 4 | Device affordability | Customs duty reduction proposal (ETH) | Not implemented | GSMA recommendation | Not acted upon | Similar affordability barrier in DRC | Yes — but pilot first | Yes — revenue impact study | Yes — do not implement without fiscal analysis |
| 5 | Broadband penetration targets | Nigeria NCC National Broadband Plan (NGA) | 52% penetration (2025); 179.6M voice subs; $1B operator investment | CNII designation; tariff adjustment; right-of-way reform | 70% target missed; NIN-SIM dropped 59.8M SIMs; vandalism | DRC has weaker regulator | Yes — regulatory targets | Yes — avoid NIN-SIM style drops | Yes — monitor for unintended subscription drops |
| 6 | Startup ecosystem | Nigeria Startup Act + Digital Nigeria Training Portal (NGA) | $1.2B startup funding (2022); portal created; hubs incubated | Legal framework; training portal | Critics say Act "stalled"; no verified post-Act outcomes | DRC has weaker startup ecosystem | Yes — startup law framework | Yes — ensure implementation | Yes — do not assume Act = results without enforcement |
| 7 | Fiber infrastructure | $2B SPV + right-of-way reform (NGA) | Proposed only; no outcomes | SPV model; N145/meter fee cap | Not implemented; vandalism persists | DRC has no fiber SPV | Yes — SPV concept | Yes — adapt fee cap to DRC context | Yes — secure financing first |
| 8 | Rural connectivity fund | UCSAF + NICTBB (TZA) | 81% mobile broadband coverage (from 1% in 2006); 27,912 km fiber | 1% MNO revenue levy; government backbone | UCSAF limited funds; rural gaps persist; usage gap doubled | DRC HAS FDSU (est. by Law 20/017 of 2020, Decree 22/51 of 30 Dec 2022; 3% levy on operator turnover; presented to operators 21 July 2023; presidential instruction to operationalize 9 Sep 2023) but no projects implemented as of April 2024; minister stated collections began January 2026 | Yes — universal access fund concept exists in DRC as FDSU | Yes — ensure sustainable funding and operationalize FDSU | Yes — verify FDSU project implementation before scaling |
| 9 | Mobile money interoperability | Bank of Tanzania regulation (TZA) | 35.28M subscribers; 32% interoperable P2P; ~50% GDP transaction value | Interoperability regulation; agent network | Gender gap; device cost; trust concerns | DRC has partial bilateral mobile money interoperability (Orange-Vodacom wallet-to-wallet; Airtel DRC website shows Orange Money/M-Pesa interop) and agent networks exist (4,570 agents per UNCDF data to Dec 2022), but agent interoperability is NOT available and system-wide interoperability is not mandated | Yes — interoperability exists partially in DRC | Yes — mandate system-wide interoperability | Yes — verify cross-network transaction reliability first |
| 10 | Rural electrification | REA program (TZA) | 43% hamlets connected; 82.1% target achievement; 40% business earnings increase | Grid + off-grid + mini-grid mix; concession model | Regional variations; land disputes; compensation delays | DRC electricity access 21.5% of national population in 2025 (Presidential statement 8 Dec 2025, via ACP 9 Dec 2025); Kinshasa 60.8%, 22 provinces <5% (SNEL 2022 via World Bank compact 2026) | Yes — concession model | Yes — adapt to DRC provinces | Yes — verify land tenure first |
| 11 | Mobile money market | MTN/Airtel dual MNO model (UGA) | 51.1M registered; 34.6M active; >5% GDP contribution | Dual MNO; 667,000 agents; regulatory framework | Taxation; KYC issues; grid power for sites | DRC has mobile money but lower usage | Yes — dual MNO model | Yes — strengthen agent regulation | Yes — address electricity for sites first |
| 12 | PAYG solar + mobile money | Fenix ReadyPay Solar + MTN (UGA) | 13,000 systems (2014); 100,000+ MM transactions; kerosene -66%→10% | Lease-to-own; mobile money payments; remote locking | Small scale; grant-funded; upfront deposit barrier | DRC has low electricity access | Yes — PAYG solar model | Yes — integrate with mobile money | Yes — pilot before scaling |
| 13 | Last-mile digital inclusion | UNCDF DCE model (UGA) | National DFS 26%→56%; rural <30%; 68% women phone buyers | Local entrepreneur model; Sida funding | Rural gap persists; sustainability unclear | DRC has similar rural gaps | Yes — DCE model | Yes — adapt to DRC languages | Yes — verify sustainability post-grant |
| 14 | E-government single window | Irembo PPP (RWA) | 89 e-services (2018); 98% ID coverage; top 10 African e-gov | PPP BOT model; USSD for feature phones; foundational ID | 54% use agents; 35% pay cash; only 1,500 direct users | DRC HAS RDC-Pass digital ID (launched 13 June 2026, 20-year PPP with Trident, $97.1M) but in pilot phase (Kinshasa only, 50 agents trained Sep 2026); no verified live usage across services yet | Yes — PPP e-government | Yes — start with high-volume services | Yes — build foundational ID usage first; RDC-Pass active use not yet documented |
| 15 | Broadband policy | National Broadband Policy (RWA) | 10x bandwidth growth; fiber to all districts; 31% mobile internet | Policy framework; fiber-electrification integration; IXP | 30% adoption despite availability; high prices | DRC has no broadband policy | Yes — national broadband policy | Yes — include affordability targets | Yes — pair with demand-side measures |
| 16 | Digital skills policy | National Digital Talent Policy (RWA) | Policy adopted; no verified outcome metrics | Policy framework; cyber standards | No verified skills numbers; implementation unclear | DRC has no digital skills policy | Yes — skills policy | Yes — include outcome metrics | Yes — evaluate before scaling |

---

## PART 4: Key Cross-Cutting Observations

### 1. Infrastructure sharing is a recurring enabler
Ethiopia (EEP/EEU fiber and poles), Tanzania (NICTBB), and Rwanda (fiber-electrification integration) all show that sharing electricity/transport infrastructure reduces telecom deployment costs. DRC's SNEL fiber (620 km, 2020 data) is underutilized — this is an immediate opportunity.

### 2. Mobile money requires interoperability and agent networks
Tanzania (32% interoperable P2P), Uganda (667,000 agents), and Ethiopia (telebirr 53M accounts) demonstrate that mobile money scale depends on regulatory interoperability and last-mile agent networks. DRC has 34.3M mobile money subscriptions (30.6% penetration, Q4 2025, ARPTC) with **partial** bilateral interoperability (wallet-to-wallet only between Orange and Vodacom; Airtel Money interoperable with Orange Money and M-Pesa per Airtel DRC website). Agent networks exist but two conflicting figures are in circulation: **4,570 agents** per UNCDF Payment Infrastructure Assessment DRC (April 2025, data to December 2022), and **722,801 registered agents with 47% active (339,921 active)** per BCC Rapport Annuel 2023 (end of 2023). The two sources differ in definition, date, and scope — UNCDF covers payment infrastructure agents broadly with data to Dec 2022, while BCC counts mobile money agents registered at end-2023 with active/inactive split. They cannot be reconciled; neither is presented as the definitive current count. Agent interoperability is NOT available and system-wide interoperability is not yet mandated. Cross-network transfers face delays of up to 24 hours and high fees.

### 3. Rural connectivity needs targeted subsidies
Ethiopia (UCSAF-like model not yet implemented), Tanzania (UCSAF), and Uganda (DCE model) all show that rural connectivity requires targeted public intervention. DRC **does have** a universal service fund institution — the Fonds de Développement du Service Universel (FDSU) — created by Law No. 20/017 of 25 November 2020 and Decree No. 22/51 of 30 December 2022, funded by a 3% levy on telecom operator turnover, presented to operators on 21 July 2023, and placed under presidential instruction to operationalize on 9 September 2023. As of April 2024 the FDSU had not implemented any projects (LONDA 2023 report, published April 2024). On 8 August 2026 the FDSU signed its first subsidy agreements (conventions de subvention) with Vodacom (US$1,120,688), Orange (US$1,120,000), Africell (US$1,013,310), and Airtel (US$929,000), totaling US$4,182,998 for 40 pilot sites in underserved areas (FDSU announcement, 8 August 2026; Agence Ecofin, 11 August 2026). These are **agreements/commitments** — no source confirms the sites were built, operating, or the money disbursed as of late 2026 (Data Landscapers, Nov 2026: "How much of the fund's subsidy has been paid out to the operators has not been found"). The institution exists but operational maturity, reach, and measured outcomes remain minimal to date.

### 4. Electricity is a binding constraint for telecom
Uganda (only 22% of telecom sites on grid; PAYG solar), Tanzania (REA electrification), and Ethiopia (EEP/EEU sharing) all demonstrate that electricity access and telecom coverage are mutually reinforcing. DRC electricity access figures by source (do not average — measures, denominators, geographies, and reference years differ):

| Measure | Value | Denominator | Geography | Reference year | Source | Methodology where available |
|---------|-------|-------------|-----------|----------------|--------|----------------------------|
| Electricity access rate | 21.5% | Total population (~112M) | National | 2025 | President Félix Antoine Tshisekedi's statement to Congress, 8 Dec 2025 (reported by ACP, 9 Dec 2025) | Presidential statement; denominator not detailed |
| Electricity access rate | ~22.1% | Total population | National | ~2024 | World Bank (cited in memo) | Not detailed; not in audited register |
| Electricity access rate | 7.4% | Total population | National | Not specified | ARE (cited in memo) | Not detailed; not in audited register |

The audited register records the 21.5% figure (ACP, 9 Dec 2025) as the primary DRC figure. The World Bank (~22.1%) and ARE (7.4%) figures are mentioned in prior drafts but are not in the audited register; their denominators, methodologies, and reference years are not verified here and they are not averaged with the 21.5% figure. Provincial disparities under the 21.5% figure are severe: Kinshasa 60.8%, Haut-Katanga/Kongo Central/Sud-Kivu 10–30%, 22 provinces <5% (SNEL Rapport annuel 2022, cited in World Bank DRC Energy Compact, 2026).

### 5. Foundational ID enables digital services
Rwanda's 98% ID coverage underpins Irembo e-government. DRC **does have** a foundational digital ID system — RDC-Pass — but existence, launch, enrollment, active use, coverage, integration into public services, and the legal national identity card are distinct matters:

*   **Existence and launch:** RDC-Pass was launched on 13 June 2026 under a 20-year public-private partnership with Trident Digital Tech. President Félix Antoine Tshisekedi officially launched the platform at a state ceremony in Kinshasa (Biometric Update, 15 June 2026; Globenewswire/Trident, 18 June 2026).
*   **Rollout phase:** The system is in pilot phase. Fifty enrollment agents were trained in Kinshasa on 15 September 2026 (Biometric Update, 21 Sep 2026; oeildafrique.com, 17 Sep 2026). The rollout is Kinshasa-first, with progressive expansion to provinces planned (Tridentity.cd).
*   **Enrollment:** No verified enrollment count has been published as of late 2026.
*   **Active use:** As of November 2026, no source documents a live check against the ID across services, no ministry service is reachable through RDC-Pass, and no user or transaction count has been published (Data Landscapers maturity assessment, Nov-Dec 2026).
*   **Integration into public services:** No source names a ministry service that users can reach through RDC-Pass, or says how many services it will carry (Data Landscapers, Nov 2026).
*   **Legal national identity card:** RDC-Pass is an authentication tool, **not** a national identity card, and does not replace the ONIP-issued biometric national ID. ONIP resumed issuing biometric national ID cards in April 2024 in 4 Kinshasa communes; mass enrollment had not reached provinces such as Tshopo by September 2026 (Data Landscapers, Nov-Dec 2026).

**RDC-Pass financing — amounts kept separate:**
| Amount | What it represents | Source and date | Status |
|--------|-------------------|-----------------|--------|
| US$97.1 million | Project value / contract valuation (Ministry of Planning estimate) | Ecofin Agency (13 June 2026); Biometric Update (15 June 2026); Globenewswire/Trident (18 June 2026) | Contract valuation, not verified as disbursed |
| US$2.6 million | Financing raised by Trident Digital Tech for initial rollout and commercialization | Bankable (18 Sep 2025); Biometric Update (15 June 2026) | Financing raised, not verified as disbursed |
| Disbursed/spent | Not found | Data Landscapers (Nov 2026): "How much of the fund's subsidy has been paid out to the operators has not been found" | No verified disbursement or expenditure |

The system exists and has launched, but has no verified national adoption, active use, coverage beyond the Kinshasa pilot, or integration into public services yet. No amount is verified as "investment spent."

### 6. Regulation matters but implementation is the bottleneck
Nigeria (NCC reforms unlocked investment but 70% target missed), Ethiopia (competition established but level playing field incomplete), and Rwanda (policy strong but adoption 30%) all show that good regulation/policy is necessary but not sufficient — implementation, enforcement, and demand-side measures are equally important.

---

## PART 5: Evidence Limitations

- All 16 records are directly verified against primary sources, but most are single-country case studies; cross-country comparison requires controlling for context.
- Several initiatives are recent (2024-2026) with limited longitudinal data.
- "Target vs outcome gap" analysis relies on self-reported targets; independent evaluations are scarce.
- No record establishes causal impact with counterfactual evidence; all causal claims are associative.
- Startup funding figures (Nigeria $1.2B 2022; Ethiopia Safaricom $3B) are from different years and methodologies — not directly comparable.
- Electricity access figures conflict across sources (DRC: 21.5% national population in 2025 per Presidential statement via ACP, 9 Dec 2025; conflicting World Bank and ARE figures exist but are not in the audited register — do not average).
- DRC institutional facts (universal service fund FDSU, mobile money interoperability, digital ID RDC-Pass) exist but with limited operational maturity, reach, and measured outcomes — existence ≠ active use at scale.

---

## PART 5A: Audit of Corrected Cross-Cutting Claims

| # | Original Claim | Corrected Wording | Supporting Evidence (source, date, locator) | Unresolved Questions |
|---|---------------|-------------------|---------------------------------------------|---------------------|
| 1 | "DRC's ARPTC has no universal access fund equivalent" | DRC **does have** a universal service fund institution — the Fonds de Développement du Service Universel (FDSU) — created by Law No. 20/017 of 25 Nov 2020 and Decree No. 22/51 of 30 Dec 2022, funded by a 3% levy on telecom operator turnover, presented to operators 21 July 2023, presidential instruction to operationalize 9 Sep 2023. Institution exists but no projects implemented as of April 2024 (LONDA 2023 report). On 8 Aug 2026 FDSU signed first subsidy agreements totaling US$4,182,998 for 40 pilot sites (Vodacom $1,120,688; Orange $1,120,000; Africell $1,013,310; Airtel $929,000). These are agreements/commitments — no source confirms sites built, operating, or money disbursed as of late 2026. | Decree 22/51 (leganet.cd, 30 Dec 2022); ACP (21 July 2023); Agence Ecofin (9 Sep 2023); LONDA 2023 report (Paradigm Initiative, April 2024); FDSU announcement (8 Aug 2026, fdsu.cd); Agence Ecofin (11 Aug 2026); Data Landscapers (Nov 2026) | Is FDSU collecting and disbursing funds as of late 2026? How many projects funded? What is the disbursement rate? Are the 40 pilot sites built and operating? |
| 2 | "DRC's mobile money (30.6% penetration) lacks both [interoperability and agent networks]" | DRC has 34.3M mobile money subscriptions (30.6% penetration, Q4 2025, ARPTC) with **partial** bilateral interoperability (wallet-to-wallet only Orange↔Vodacom; Airtel Money interoperable with Orange Money and M-Pesa per Airtel DRC website). Agent networks exist but two conflicting figures are in circulation: **4,570 agents** per UNCDF Payment Infrastructure Assessment DRC (April 2025, data to Dec 2022), and **722,801 registered agents with 47% active (339,921 active)** per BCC Rapport Annuel 2023 (end of 2023). Sources differ in definition, date, and scope — cannot be reconciled; neither presented as definitive current count. Agent interoperability is NOT available; system-wide interoperability not mandated. | ARPTC T4-25 report (April 2026); Airtel DRC website (airtel.cd/airtelmoney/interopearbilite); UNCDF Payment Infrastructure Assessment DRC (April 2025, data to Dec 2022); BCC Rapport Annuel 2023 (resources.bcc.cd) | What is the current agent count (2025-2026)? Is system-wide interoperability being regulated? What are cross-network transaction success rates? |
| 3 | "DRC has no foundational ID system — this is a prerequisite for digital public services" | DRC **does have** a foundational digital ID system — RDC-Pass — launched 13 June 2026 under a 20-year PPP with Trident Digital Tech. Existence, launch, enrollment, active use, coverage, integration into public services, and the legal national identity card are distinct: launched 13 June 2026; pilot phase (Kinshasa, 50 agents trained 15 Sep 2026); no verified enrollment count; no live check against ID across services; no ministry service reachable through RDC-Pass; no user/transaction count published; RDC-Pass is an authentication tool, not a national ID card; does not replace ONIP biometric national ID. | Globenewswire/Trident (18 June 2026); Biometric Update (15 June 2026; 21 Sep 2026); ID Tech Wire (4 Dec 2026); Data Landscapers maturity assessment (Nov-Dec 2026); oeildafrique.com (17 Sep 2026) | When will mass enrollment begin? Will RDC-Pass replace or complement ONIP national ID? What is the cost to citizens? Where are biometric data hosted? |
| 4 | (New) RDC-Pass financing amounts conflated | Financing amounts kept separate: **US$97.1 million** = project value/contract valuation (Ministry of Planning estimate, Ecofin Agency 13 June 2026; Biometric Update 15 June 2026; Globenewswire/Trident 18 June 2026) — not verified as disbursed. **US$2.6 million** = financing raised by Trident Digital Tech for initial rollout/commercialization (Bankable, 18 Sep 2025; Biometric Update 15 June 2026) — not verified as disbursed. **Disbursed/spent** = not found (Data Landscapers, Nov 2026). No amount verified as "investment spent." | Ecofin Agency (13 June 2026); Biometric Update (15 June 2026); Globenewswire/Trident (18 June 2026); Bankable (18 Sep 2025); Data Landscapers (Nov 2026) | Has any of the US$97.1M or US$2.6M been disbursed? What is the actual expenditure to date? |
| 5 | "DRC's 21.5% electricity access is a fundamental constraint" | DRC electricity access rate is **21.5% of the national population** in 2025, up from 9% in 2019, per President Félix Antoine Tshisekedi's statement to Congress on 8 December 2025 (reported by ACP, 9 December 2025). Denominator: total population (~112M). Geography: national. Reference year: 2025. Conflicting figures: ~22.1% (World Bank) and 7.4% (ARE) mentioned in prior drafts but NOT in audited register; denominators, methodologies, and reference years not verified; not averaged. Provincial disparities under 21.5% figure: Kinshasa 60.8%, Haut-Katanga/Kongo Central/Sud-Kivu 10–30%, 22 provinces <5% (SNEL Rapport annuel 2022, cited in World Bank DRC Energy Compact, 2026). | ACP (9 Dec 2025); World Bank DRC Energy Compact (2026); SNEL performance indicators (31 Dec 2025) | What is the current (2026) access rate? Are the World Bank (22.1%) and ARE (7.4%) figures verifiable? What is rural vs urban breakdown? |

---

## PART 6: Files in This Package

| File | Description |
|------|-------------|
| DRC_comparative_case_study_register.csv | 16 initiative-level records, 34 fields, 5 countries |
| generate_case_study_register.py | Reproducible Python script |
| DRC_COMPARATIVE_MEMO.md | This document: selection criteria, comparative matrix, observations |

**No final recommendations are made.** This memo is designed to support subsequent options analysis for DRC startups, universities, researchers, and government.
