#!/usr/bin/env python3
"""Generate the DRC Digital Options Register CSV."""
import csv
import os

HEADER = [
    "Option ID",
    "Title",
    "Intended actor",
    "Problem or opportunity addressed in DRC",
    "DRC evidence supporting the need (source, date, indicator)",
    "Comparable case-study evidence (country, initiative ID)",
    "What the comparison does and does not show",
    "Proposed activity or pilot",
    "Target users and geography",
    "Location note",
    "Dependencies and prerequisites",
    "Main implementation risks and constraints",
    "Expected near-term output",
    "Measurable outcome indicator",
    "Measurable outcome definition",
    "Measurable outcome unit",
    "Data needed to evaluate",
    "Approximate time horizon (planning estimate)",
    "Cost category",
    "Evidence strength",
    "Evidence uncertainty",
    "Source citations and links",
    "Questions requiring validation with DRC stakeholders",
]

out_dir = "C:/Users/pc/Documents/LAU/DRC_tech"
out_path = os.path.join(out_dir, "DRC_digital_options_register.csv")

rows = []

# Explicit mapping from CSV header to kwarg name used in add() calls
HEADER_TO_KWARG = {
    "Option ID": "Option_ID",
    "Title": "Title",
    "Intended actor": "Intended_actor",
    "Problem or opportunity addressed in DRC": "Problem_or_opportunity_addressed_in_DRC",
    "DRC evidence supporting the need (source, date, indicator)": "DRC_evidence_supporting_the_need",
    "Comparable case-study evidence (country, initiative ID)": "Comparable_case_study_evidence",
    "What the comparison does and does not show": "What_the_comparison_does_and_does_not_show",
    "Proposed activity or pilot": "Proposed_activity_or_pilot",
    "Target users and geography": "Target_users_and_geography",
    "Location note": "Location_note",
    "Dependencies and prerequisites": "Dependencies_and_prerequisites",
    "Main implementation risks and constraints": "Main_implementation_risks_and_constraints",
    "Expected near-term output": "Expected_near_term_output",
    "Measurable outcome indicator": "Measurable_outcome_indicator",
    "Measurable outcome definition": "Measurable_outcome_definition",
    "Measurable outcome unit": "Measurable_outcome_unit",
    "Data needed to evaluate": "Data_needed_to_evaluate",
    "Approximate time horizon (planning estimate)": "Approximate_time_horizon",
    "Cost category": "Cost_category",
    "Evidence strength": "Evidence_strength",
    "Evidence uncertainty": "Evidence_uncertainty",
    "Source citations and links": "Source_citations_and_links",
    "Questions requiring validation with DRC stakeholders": "Questions_requiring_validation",
}

def add(**kwargs):
    row = {}
    for k in HEADER:
        kw_key = HEADER_TO_KWARG.get(k, k)
        row[k] = kwargs.get(kw_key, "")
    rows.append(row)

# ============================================================
# STARTUPS / TECHNOLOGY COMPANIES
# ============================================================

add(
    Option_ID="DRC-OPT-001",
    Title="Rural last-mile digital services agent model",
    Intended_actor="Startup",
    Problem_or_opportunity_addressed_in_DRC="Usage gap (~51% covered but not using) and coverage gap (32%) mean many Congolese have mobile coverage but do not use digital services; rural 3G coverage is only 36%. Agent interoperability is not available and cross-network transfers face delays of up to 24 hours and high fees.",
    DRC_evidence_supporting_the_need="ARPTC T4-25 (April 2026): 34.3M mobile money subscriptions, 30.6% penetration. GSMA DRC report (18 Sep 2025): coverage gap 32%, usage gap ~51%, rural 3G coverage 36%. DRC evidence register records agent count uncertainty: 4,570 agents (UNCDF, data to Dec 2022) vs 722,801 registered / 47% active (BCC Rapport Annuel 2023) — sources cannot be reconciled.",
    Comparable_case_study_evidence="Uganda UNCDF Digital Community Entrepreneur (DCE) model (UGA-CS-003): recruited youth as digital entrepreneurs in Northern/West Nile Uganda; national DFS grew from 26% (2014) to ~56% (2019) adult usage, but rural access remained <30%; women's uptake higher than men's in West Nile.",
    What_the_comparison_does_and_does_not_show="Shows a last-mile entrepreneur model can improve rural distribution and that women's uptake can exceed men's in some contexts. Does not show long-term sustainability post-grant, job creation, or income impact. DRC's conflict-affected eastern provinces and lower electricity access (21.5% vs Uganda ~57%) are different conditions.",
    Proposed_activity_or_pilot="Recruit and train trusted local youth as digital community entrepreneurs in one rural territory to sell phones, airtime, mobile money, and solar products, earning commissions. Pilot in one territory with <5% electricity access (e.g., from SNEL 2022 provincial data: 22 provinces <5%).",
    Target_users_and_geography="Rural residents in one DRC territory with low electricity and mobile coverage; agent entrepreneurs are youth.",
    Location_note="Specific territory is a proposed pilot site only; not drawn from town-level indicator data (none found in sources searched).",
    Dependencies_and_prerequisites="Mobile coverage (even 2G/3G), MNO partnership for agent commissions, electricity for phone charging, local language training, startup capital for inventory.",
    Main_implementation_risks_and_constraints="Low rural purchasing power; sustainability of agent commissions post-pilot; security in conflict-affected areas; no verified agent count in DRC; electricity access 21.5% national.",
    Expected_near_term_output="10-20 active digital community entrepreneurs in one territory; baseline survey of digital service usage.",
    Measurable_outcome_indicator="Number of active digital community entrepreneurs; number of rural customers making first digital transaction.",
    Measurable_outcome_definition="Active entrepreneur = completed at least one transaction in last 30 days; customer = made first mobile money or airtime purchase via agent.",
    Measurable_outcome_unit="Count of entrepreneurs; count of customers.",
    Data_needed_to_evaluate="Baseline rural digital usage survey; agent transaction logs; commission payment records; electricity access by household.",
    Approximate_time_horizon="12-18 months (planning estimate)",
    Cost_category="Low",
    Evidence_strength="Moderate — UGA-CS-003 directly verified but rural access remained <30% despite national growth; DRC agent count data conflicting.",
    Evidence_uncertainty="High — DRC-specific agent economics, rural willingness-to-pay, and security risks unverified.",
    Source_citations_and_links="UGA-CS-003 (UNCDF articles); ARPTC T4-25 (April 2026); GSMA DRC report (18 Sep 2025); BCC Rapport Annuel 2023; SNEL Rapport annuel 2022 (via World Bank DRC Energy Compact 2026).",
    Questions_requiring_validation="What commission level sustains agents? Which MNOs will partner? Is the territory secure for fieldwork? What is actual rural electricity reliability?",
)

add(
    Option_ID="DRC-OPT-002",
    Title="Pay-as-you-go solar + mobile money device financing",
    Intended_actor="Startup",
    Problem_or_opportunity_addressed_in_DRC="Electricity access is 21.5% of national population (2025), with Kinshasa 60.8% and 22 provinces below 5%. Data-only mobile broadband basket price is 18.8% of monthly GNI per capita (2025) — among the world's highest. Device affordability is a barrier to internet use.",
    DRC_evidence_supporting_the_need="ACP/Presidency (9 Dec 2025): electricity access 21.5% in 2025, up from 9% in 2019. SNEL Rapport annuel 2022 (via World Bank DRC Energy Compact 2026): Kinshasa 60.8%, 22 provinces <5%. StatOrigin/ITU (updated 4 Oct 2026): data basket 18.8% of monthly GNI per capita.",
    Comparable_case_study_evidence="Uganda Fenix International ReadyPay Solar + MTN Mobile Money (UGA-CS-002): lease-to-own PAYG solar, payments via MTN Mobile Money SMS codes; 13,000 systems sold in 2014 (exceeded 5,000 forecast); kerosene use dropped from 66% to 10%. Grant-funded pilot, small scale.",
    What_the_comparison_does_and_does_not_show="Shows PAYG solar can be sold via mobile money lease-to-own and displaces kerosene. Does not show long-term adoption, default rates, or scalability beyond pilot (13,000 systems). DRC's lower electricity access and higher data costs are different conditions.",
    Proposed_activity_or_pilot="Pilot a lease-to-own solar home system + entry-level smartphone bundle paid via mobile money in one peri-urban or rural area with <5% electricity access.",
    Target_users_and_geography="Off-grid households and small businesses; focus on women and youth.",
    Location_note="Specific location is a proposed pilot site only; not drawn from town-level indicator data.",
    Dependencies_and_prerequisites="Mobile money agent network, solar equipment supply chain, payment collection via mobile money, remote locking technology, consumer financing risk model.",
    Main_implementation_risks_and_constraints="Upfront deposit barrier for poorest; default risk; device theft; limited rural electricity reliability; data affordability (18.8% of GNI per capita) may limit smartphone utility.",
    Expected_near_term_output="50-100 solar + device bundles deployed; payment collection via mobile money tracked.",
    Measurable_outcome_indicator="Number of active bundles; kerosene displacement (self-reported); mobile money payment success rate.",
    Measurable_outcome_definition="Active bundle = customer making scheduled payments in last 90 days; kerosene displacement = household reports reduced kerosene purchase.",
    Measurable_outcome_unit="Count of bundles; % households reporting reduced kerosene; % successful payments.",
    Data_needed_to_evaluate="Payment default rate; household energy expenditure before/after; device usage hours; data bundle purchases.",
    Approximate_time_horizon="18-24 months (planning estimate)",
    Cost_category="Medium",
    Evidence_strength="Low-to-moderate — UGA-CS-002 directly verified but small scale (13,000 systems), grant-funded, 2014 data; DRC affordability constraints (18.8% of GNI per capita) are more severe.",
    Evidence_uncertainty="High — DRC consumer willingness-to-pay, default rates, and supply chain unverified.",
    Source_citations_and_links="UGA-CS-002 (GSMA M4D Utilities assessment); StatOrigin/ITU (4 Oct 2026); ACP (9 Dec 2025); SNEL Rapport annuel 2022 (via World Bank 2026).",
    Questions_requiring_validation="What upfront deposit is affordable? Which mobile money operators will integrate? What is the device supply chain? How will defaults be handled?",
)

add(
    Option_ID="DRC-OPT-003",
    Title="Mobile money agent interoperability aggregation service",
    Intended_actor="Technology company",
    Problem_or_opportunity_addressed_in_DRC="Agent interoperability is NOT available in DRC; cross-network transfers face delays of up to 24 hours and high fees. Mobile money has 34.3M subscriptions (30.6% penetration, Q4 2025) but agent network data is conflicting (4,570 vs 722,801 registered).",
    DRC_evidence_supporting_the_need="ARPTC T4-25 (April 2026): 34.3M mobile money subscriptions. Comparative memo (corrected): agent interoperability NOT available; system-wide interoperability not mandated; two conflicting agent counts cannot be reconciled.",
    Comparable_case_study_evidence="Tanzania Bank of Tanzania regulation (TZA-CS-002): interoperable mobile money transfers (32% of all P2P transfers interoperable); agent-based cash-in/cash-out network; 35.28M subscribers (end 2021).",
    What_the_comparison_does_and_does_not_show="Shows regulatory interoperability can enable cross-network transfers and agent networks can support inclusion. Does not show agent liquidity management or gender gap resolution (45% men vs 35% women active users in Tanzania).",
    Proposed_activity_or_pilot="Develop an agent-facing aggregation app that allows agents to serve customers across multiple mobile money networks from a single float, with real-time cross-network settlement tracking.",
    Target_users_and_geography="Mobile money agents and their customers in urban and peri-urban areas; start in Kinshasa (135.2% mobile penetration) and one secondary city.",
    Location_note="Kinshasa and one secondary city are proposed pilot sites; not based on town-level agent data (none found).",
    Dependencies_and_prerequisites="MNO APIs for cross-network transfers; regulatory approval from ARPTC; agent liquidity management; trust/security of aggregation platform.",
    Main_implementation_risks_and_constraints="MNOs may not open APIs; regulatory approval uncertain; agent float management risk; fraud risk; conflicting agent count data makes market sizing unreliable.",
    Expected_near_term_output="Aggregation app prototype; pilot with 20-50 agents; cross-network transaction volume tracked.",
    Measurable_outcome_indicator="Number of cross-network transactions via aggregation platform; agent sign-up count; transaction success rate.",
    Measurable_outcome_definition="Cross-network transaction = transfer between different mobile money networks via agent platform.",
    Measurable_outcome_unit="Count of transactions; count of agents; % success rate.",
    Data_needed_to_evaluate="Transaction logs; agent float balances; customer wait times; fee structures.",
    Approximate_time_horizon="12-18 months (planning estimate)",
    Cost_category="Medium",
    Evidence_strength="Moderate — TZA-CS-002 directly verified; DRC agent interoperability gap confirmed by comparative memo.",
    Evidence_uncertainty="High — MNO willingness to open APIs and ARPTC approval timeline unverified; agent count data conflicting.",
    Source_citations_and_links="TZA-CS-002 (GSMA/World Bank); ARPTC T4-25 (April 2026); comparative memo PART 5A row 2; BCC Rapport Annuel 2023.",
    Questions_requiring_validation="Will MNOs provide cross-network APIs? What is ARPTC's position on agent aggregation? What are agent liquidity needs?",
)

add(
    Option_ID="DRC-OPT-004",
    Title="Community Wi-Fi hotspot using underutilized SNEL fiber",
    Intended_actor="Technology company / ISP",
    Problem_or_opportunity_addressed_in_DRC="Fixed broadband data is unavailable (ARPTC S2-2023 internet observatory inaccessible). SNEL has 620 km fiber backbone (2020, World Bank DE4A) that is underutilized. 4G rural coverage is only 24%. Fixed-line internet penetration data does not exist in verified sources.",
    DRC_evidence_supporting_the_need="World Bank DE4A (2020): SCPT fiber backbone 620 km. Comparative memo Part 4: infrastructure sharing is a recurring enabler; SNEL fiber underutilized. ARPTC S2-2023 internet observatory is inaccessible (HTTP 404).",
    Comparable_case_study_evidence="Ethiopia EEP/EEU fiber and pole sharing (ETH-CS-003): electricity utilities lease fiber backbone and poles/ducts to telecom operators; ~22,000 km fiber available; EEP leased over 10,000 km of overlay fiber to operators; only 7% of poles in use.",
    What_the_comparison_does_and_does_not_show="Shows state utilities can lease fiber to reduce telecom deployment costs. Does not show cost savings for end users or last-mile connectivity rates. DRC's SNEL fiber (620 km) is much smaller than Ethiopia's (~22,000 km).",
    Proposed_activity_or_pilot="Deploy community Wi-Fi hotspots at existing SNEL fiber nodes in one provincial capital, reselling wholesale fiber capacity to local users at affordable rates.",
    Target_users_and_geography="Residents, small businesses, and public institutions in one provincial capital with SNEL fiber presence.",
    Location_note="Provincial capital with SNEL fiber is a proposed pilot site; town-level fiber data not available in sources searched.",
    Dependencies_and_prerequisites="SNEL fiber access agreement; backhaul equipment; power at hotspot sites; local ISP partnership; regulatory approval.",
    Main_implementation_risks_and_constraints="SNEL fiber may not reach target towns; power outages at hotspot sites; affordability for end users; no fixed broadband demand data; vandalism/theft of equipment.",
    Expected_near_term_output="3-5 community Wi-Fi hotspots operational; usage and revenue data collected.",
    Measurable_outcome_indicator="Number of hotspots; unique daily users; average revenue per user.",
    Measurable_outcome_definition="Unique daily user = device connected to hotspot at least once in 24 hours; ARPU = monthly revenue / unique users.",
    Measurable_outcome_unit="Count of hotspots; count of users; USD per user per month.",
    Data_needed_to_evaluate="Hotspot usage logs; power outage records; customer willingness-to-pay survey; SNEL fiber node locations.",
    Approximate_time_horizon="12-18 months (planning estimate)",
    Cost_category="Medium",
    Evidence_strength="Low-to-moderate — ETH-CS-003 directly verified but at much larger scale; DRC fixed broadband data is a documented gap.",
    Evidence_uncertainty="High — SNEL fiber node locations and willingness to lease unverified; end-user demand unknown.",
    Source_citations_and_links="ETH-CS-003 (World Bank/EMDE report); World Bank DE4A (2020); ARPTC S2-2023 (inaccessible, documented gap); comparative memo Part 4.",
    Questions_requiring_validation="Where are SNEL fiber nodes? Will SNEL lease capacity? What is end-user willingness to pay for Wi-Fi? What is power reliability at sites?",
)

# ============================================================
# UNIVERSITIES / RESEARCH GROUPS
# ============================================================

add(
    Option_ID="DRC-OPT-005",
    Title="Digital skills certification and measurement programme",
    Intended_actor="University / research group",
    Problem_or_opportunity_addressed_in_DRC="DRC has no verified digital skills data. MINESU Computing Curriculum (Dec 2021) exists but no implementation data, enrollment, or graduate outcomes. ITU IDI 2026 excludes digital skills from its index. CRIA research centre operational but no verified enrollment or graduation numbers.",
    DRC_evidence_supporting_the_need="MINESU Commission Permanente des Etudes (Dec 2021): computing curriculum framework. CRIA/UNIKIN (1 June 2026): operational, offers digital skills training (VoIP, AI, data science, quantum computing) but no verified enrollment/graduation numbers. ITU IDI 2026: digital skills excluded from index.",
    Comparable_case_study_evidence="Rwanda National Digital Talent Policy (RWA-CS-003): policy framework for continuous capacity development; no verified outcome metrics on people trained or employed — shows policy can exist without outcome data, a risk DRC should avoid.",
    What_the_comparison_does_and_does_not_show="Shows a national skills policy can be adopted but outcome measurement is essential. Rwanda's policy has no verified skills numbers — DRC should build measurement in from the start.",
    Proposed_activity_or_pilot="Establish a university-led digital skills certification and measurement programme: baseline skills survey, short courses aligned to MINESU curriculum, and graduate tracking.",
    Target_users_and_geography="UNIKIN and other university students; recent graduates; target Kinshasa initially with provincial expansion proposed.",
    Location_note="Kinshasa is an existing university location (UNIKIN, CRIA); provincial expansion is proposed, not based on town-level skills data.",
    Dependencies_and_prerequisites="University partnership; MINESU curriculum alignment; instructor capacity; certification body; student fees or sponsor funding.",
    Main_implementation_risks_and_constraints="No verified skills baseline; low student ability to pay; employer recognition uncertain; no graduate tracking infrastructure.",
    Expected_near_term_output="Baseline digital skills survey of 200-500 students; 2-3 pilot courses; certification framework draft.",
    Measurable_outcome_indicator="Number of students certified; course completion rate; employer recognition (survey).",
    Measurable_outcome_definition="Certified = passed assessment aligned to MINESU curriculum; completion rate = finished course / enrolled.",
    Measurable_outcome_unit="Count certified; % completion; % employers recognizing certification.",
    Data_needed_to_evaluate="Baseline skills survey; course enrollment/completion; employer survey; graduate employment tracking.",
    Approximate_time_horizon="12-24 months (planning estimate)",
    Cost_category="Low",
    Evidence_strength="Low — DRC digital skills data is a documented gap; Rwanda RWA-CS-003 shows policy without metrics is a risk.",
    Evidence_uncertainty="High — student demand, employer recognition, and sustainability unverified.",
    Source_citations_and_links="MINESU (Dec 2021); CRIA/yaSTeq (1 June 2026); RWA-CS-003; ITU IDI 2026 (skills excluded).",
    Questions_requiring_validation="Will MINESU endorse certification? Will employers recognize it? Can students pay fees? What is the baseline skill level?",
)

add(
    Option_ID="DRC-OPT-006",
    Title="Rural connectivity research lab using TV white spaces",
    Intended_actor="University / research group",
    Problem_or_opportunity_addressed_in_DRC="Coverage gap is 32% and rural 3G coverage is only 36%. TV white spaces spectrum study is pending in Tanzania (TZA-CS-001 limitation). DRC has no town-level coverage data; fixed broadband data is unavailable.",
    DRC_evidence_supporting_the_need="GSMA DRC report (18 Sep 2025): coverage gap 32%, rural 3G coverage 36%. ARPTC T4-25 (April 2026): provincial penetration varies 9.8% (Tshuapa) to 163.3% (Haut-Katanga). ARPTC S2-2023 internet observatory inaccessible.",
    Comparable_case_study_evidence="Tanzania UCSAF/NICTBB (TZA-CS-001): mobile broadband coverage 81% (from 1% in 2006); UCSAF has limited funds; TVWS spectrum study pending. Shows rural coverage can grow but gaps persist.",
    What_the_comparison_does_and_does_not_show="Shows rural coverage can expand substantially over time with targeted funding. Does not show TVWS effectiveness (study pending in Tanzania) or cost per rural subscriber.",
    Proposed_activity_or_pilot="University research lab to test TV white spaces or low-cost TVWS-based rural connectivity in one territory with <5% electricity access, measuring throughput, reliability, and cost per household.",
    Target_users_and_geography="Rural households and schools in one territory with <5% electricity access (SNEL 2022 provincial data).",
    Location_note="Territory is a proposed pilot site; not based on town-level coverage data (none found).",
    Dependencies_and_prerequisites="TVWS spectrum regulatory approval from ARPTC; university research team; equipment; power (solar if needed); community partnership.",
    Main_implementation_risks_and_constraints="Spectrum approval uncertain; equipment cost; power reliability; sustainability after research grant ends; no town-level baseline data.",
    Expected_near_term_output="TVWS trial at 1-2 sites; throughput and reliability data; cost model.",
    Measurable_outcome_indicator="Average throughput (Mbps); uptime (%); cost per household connected.",
    Measurable_outcome_definition="Throughput = sustained download speed; uptime = hours available / total hours; cost per household = total deployment cost / households served.",
    Measurable_outcome_unit="Mbps; % uptime; USD per household.",
    Data_needed_to_evaluate="Throughput logs; outage records; deployment costs; household survey on willingness to pay.",
    Approximate_time_horizon="18-24 months (planning estimate)",
    Cost_category="Medium",
    Evidence_strength="Low — TVWS effectiveness unproven in DRC context; Tanzania TVWS study pending; no DRC town-level baseline.",
    Evidence_uncertainty="High — regulatory approval, technical performance, and cost-effectiveness all unverified.",
    Source_citations_and_links="TZA-CS-001 (GSMA/World Bank); GSMA DRC report (18 Sep 2025); ARPTC T4-25 (April 2026); SNEL Rapport annuel 2022 (via World Bank 2026).",
    Questions_requiring_validation="Will ARPTC approve TVWS spectrum? What is the equipment cost? Can the model be sustainable without ongoing subsidy?",
)

add(
    Option_ID="DRC-OPT-007",
    Title="University-incubator technology transfer linkage programme",
    Intended_actor="University / research group / incubator partnership",
    Problem_or_opportunity_addressed_in_DRC="DRC has 4 hubs (Silikin Village, MAYELAB, Orange Digital Center, plus others) but no provincial reach data and no verified startup survival or revenue data. CRIA research centre operational but no technology transfer metrics. World Bank PTN Component 3 at UNIKIN (2026-2027) creates new programmes but no graduate outcomes yet.",
    DRC_evidence_supporting_the_need="Silikin Village (FEC, 14 Oct 2024): 9,500 m², 193 PMEs/startups hosted, 840 active members, 103 startups in 2025 — but no independent audit. UNIKIN (26 Sep 2026): 4 new programmes (robotics, cybersecurity, AI, data science) starting 2026-2027 — outcomes unknown. WIPO GII 2026: DRC rank 137/139, first inclusion, missing data for 22 indicators.",
    Comparable_case_study_evidence="Nigeria Startup Act + Digital Nigeria Training Portal (NGA-CS-002): legal framework for startup labeling; critics say Act 'appears to have stalled'; no verified post-Act outcomes. Shows legal framework alone is insufficient without implementation.",
    What_the_comparison_does_and_does_not_show="Shows startup support frameworks exist but implementation and outcomes are uncertain. Nigeria's stalled implementation is a cautionary tale for DRC's Startup Act (implementation status unclear per TechCabal 2026).",
    Proposed_activity_or_pilot="Create a university-incubator linkage programme connecting UNIKIN/CRIA students and researchers with Silikin Village/MAYELAB for prototyping, mentorship, and market testing of digital prototypes.",
    Target_users_and_geography="UNIKIN/CRIA students and researchers; hub-based startups in Kinshasa.",
    Location_note="Kinshasa is an existing university and hub location; not based on town-level data.",
    Dependencies_and_prerequisites="University-incubator MOU; student/IP policy; mentor network; small prototyping budget; market access channels.",
    Main_implementation_risks_and_constraints="No verified startup survival data; IP policy unclear; mentorship quality variable; no provincial hub reach; DRC startup ecosystem is small (WIPO GII rank 137/139).",
    Expected_near_term_output="MOU signed; 5-10 student projects prototyped; mentor pool established.",
    Measurable_outcome_indicator="Number of student prototypes; number of mentor-student matches; prototypes tested with users.",
    Measurable_outcome_definition="Prototype = working digital product tested with at least 5 users; match = mentor and student met at least 3 times.",
    Measurable_outcome_unit="Count of prototypes; count of matches; count of user tests.",
    Data_needed_to_evaluate="Prototype documentation; mentor meeting logs; user feedback; follow-on funding or incorporation.",
    Approximate_time_horizon="12-18 months (planning estimate)",
    Cost_category="Low",
    Evidence_strength="Low — DRC hub data is self-reported with no independent audit; startup survival unknown.",
    Evidence_uncertainty="High — student demand, mentor availability, and market access unverified.",
    Source_citations_and_links="Silikin Village/FEC (14 Oct 2024); UNIKIN (26 Sep 2026); CRIA/yaSTeq (1 June 2026); NGA-CS-002; WIPO GII 2026; TechCabal (10 Mar 2026).",
    Questions_requiring_validation="Will UNIKIN/IP policy allow student prototypes? Will hubs provide mentorship? Is there market demand for student prototypes?",
)

# ============================================================
# GOVERNMENT / PUBLIC PROGRAMMES
# ============================================================

add(
    Option_ID="DRC-OPT-008",
    Title="Operationalize FDSU with transparent disbursement tracking",
    Intended_actor="Government (ARPTC/FDSU/Ministry of Postal and Telecommunications)",
    Problem_or_opportunity_addressed_in_DRC="DRC has a universal service fund (FDSU) institution but no projects implemented as of April 2024. 40 pilot site subsidy agreements signed Aug 2026 ($4.18M) but no source confirms sites built, operating, or money disbursed. Rural coverage gaps persist.",
    DRC_evidence_supporting_the_need="FDSU created by Law 20/017 (2020) and Decree 22/51 (30 Dec 2022); 3% levy on operator turnover; presidential instruction 9 Sep 2023. LONDA 2023 report (April 2024): no projects implemented. FDSU announcement (8 Aug 2026): 40 pilot site agreements signed. Data Landscapers (Nov 2026): subsidy disbursement not found.",
    Comparable_case_study_evidence="Tanzania UCSAF + NICTBB (TZA-CS-001): mobile broadband coverage 81% (from 1% in 2006) but UCSAF has limited funds; rural gaps persist. Shows universal access funds can expand coverage but require sustainable funding.",
    What_the_comparison_does_and_does_not_show="Shows universal access funds can expand rural coverage. Does not show cost per rural subscriber or sustainability. DRC's FDSU is at an earlier stage than Tanzania's UCSAF.",
    Proposed_activity_or_pilot="Government publishes FDSU disbursement tracker: funds collected, agreements signed, sites built, operating status, and users reached — starting with the 40 pilot sites.",
    Target_users_and_geography="Rural and underserved communities nationwide; initial focus on 40 pilot sites.",
    Location_note="40 pilot site locations proposed by operators; town-level data not available.",
    Dependencies_and_prerequisites="FDSU operational capacity; operator cooperation; transparency framework; audit mechanism; publication channel.",
    Main_implementation_risks_and_constraints="Funds may not be disbursed; sites may not be built; operators may not meet obligations; no baseline coverage data for pilot sites.",
    Expected_near_term_output="FDSU disbursement tracker published; 40 pilot site status report.",
    Measurable_outcome_indicator="Percentage of committed funds disbursed; percentage of pilot sites operational; households covered.",
    Measurable_outcome_definition="Disbursed = funds transferred to operator; operational = site providing service; households = population within coverage area.",
    Measurable_outcome_unit="% of funds; % of sites; count of households.",
    Data_needed_to_evaluate="FDSU fund flow data; operator deployment reports; site inspection records; household coverage estimates.",
    Approximate_time_horizon="6-12 months (planning estimate)",
    Cost_category="Low",
    Evidence_strength="Moderate — FDSU existence and 40 pilot agreements verified; disbursement status is a documented gap.",
    Evidence_uncertainty="High — actual disbursement, site construction, and operation unverified.",
    Source_citations_and_links="FDSU announcement (8 Aug 2026); Law 20/017 (2020); Decree 22/51 (30 Dec 2022); LONDA 2023 report; Data Landscapers (Nov 2026); TZA-CS-001.",
    Questions_requiring_validation="Have funds been disbursed? Are sites built? What is the coverage at each site? Who audits FDSU?",
)

add(
    Option_ID="DRC-OPT-009",
    Title="Mandate system-wide mobile money interoperability including agents",
    Intended_actor="Government regulator (ARPTC) with Bank of Congo",
    Problem_or_opportunity_addressed_in_DRC="Agent interoperability is NOT available; system-wide interoperability is not mandated. Cross-network transfers face delays of up to 24 hours and high fees. Mobile money has 34.3M subscriptions (30.6% penetration) but agent data is conflicting.",
    DRC_evidence_supporting_the_need="Comparative memo (corrected): agent interoperability NOT available; ARPTC T4-25 (April 2026): 34.3M mobile money subscriptions. BCC Rapport Annuel 2023: 722,801 registered agents, 47% active — but UNCDF (data to Dec 2022) reports 4,570 agents; sources cannot be reconciled.",
    Comparable_case_study_evidence="Tanzania Bank of Tanzania regulation (TZA-CS-002): interoperable mobile money transfers (32% of all P2P transfers interoperable); agent-based network; 35.28M subscribers (end 2021).",
    What_the_comparison_does_and_does_not_show="Shows regulatory interoperability can enable cross-network transfers. Does not show agent liquidity management or gender gap resolution. DRC's conflicting agent data makes baseline uncertain.",
    Proposed_activity_or_pilot="ARPTC issues a regulation mandating system-wide mobile money interoperability including agent-to-agent transfers, with a compliance timeline and dispute resolution mechanism.",
    Target_users_and_geography="All mobile money users and agents nationwide; initial focus on urban corridors.",
    Location_note="National regulation; pilot interoperability testing in Kinshasa proposed.",
    Dependencies_and_prerequisites="ARPTC regulatory authority; MNO agreement on technical standards; Bank of Congo coordination; agent liquidity management; dispute resolution body.",
    Main_implementation_risks_and_constraints="MNO resistance; technical integration complexity; agent liquidity risk; conflicting agent count data; regulatory enforcement capacity.",
    Expected_near_term_output="Interoperability regulation drafted; technical standards proposed; pilot timeline set.",
    Measurable_outcome_indicator="Percentage of MNOs compliant; cross-network transaction volume; agent interoperability transactions.",
    Measurable_outcome_definition="Compliant = MNO implements interoperability per regulation; cross-network transaction = transfer between different networks.",
    Measurable_outcome_unit="% MNOs; count of transactions; % of total P2P volume.",
    Data_needed_to_evaluate="MNO implementation reports; transaction volumes; agent liquidity data; consumer complaints.",
    Approximate_time_horizon="18-24 months (planning estimate)",
    Cost_category="Low",
    Evidence_strength="Moderate — TZA-CS-002 directly verified; DRC interoperability gap confirmed by comparative memo.",
    Evidence_uncertainty="High — MNO willingness, technical complexity, and enforcement capacity unverified.",
    Source_citations_and_links="TZA-CS-002 (GSMA/World Bank); ARPTC T4-25 (April 2026); BCC Rapport Annuel 2023; comparative memo PART 5A row 2.",
    Questions_requiring_validation="Will MNOs accept interoperability mandate? What is ARPTC's enforcement capacity? How will agent liquidity be managed?",
)

add(
    Option_ID="DRC-OPT-010",
    Title="National broadband policy with affordability targets",
    Intended_actor="Government (Ministry of Postal and Telecommunications / ARPTC)",
    Problem_or_opportunity_addressed_in_DRC="DRC has no national broadband policy. Data-only mobile broadband basket price is 18.8% of monthly GNI per capita (2025) — among the world's highest. Fixed broadband data is unavailable.",
    DRC_evidence_supporting_the_need="StatOrigin/ITU (updated 4 Oct 2026): data basket 18.8% of monthly GNI per capita. ARPTC S2-2023 internet observatory inaccessible (fixed broadband data gap). Comparative memo Part 5: DRC has no broadband policy.",
    Comparable_case_study_evidence="Rwanda National Broadband Policy and Strategy (RWA-CS-002): policy framework for broadband adoption, infrastructure, capacity, innovation, skills/trust; 10x bandwidth growth in 5 years; but 30% adoption despite availability and high prices.",
    What_the_comparison_does_and_does_not_show="Shows a national broadband policy can drive infrastructure growth. Does not show affordability outcomes — Rwanda has high prices and 30% adoption despite availability. DRC's affordability barrier (18.8% of GNI per capita) is more severe.",
    Proposed_activity_or_pilot="Develop and publish a national broadband policy with explicit affordability targets (e.g., data basket price below X% of GNI per capita), infrastructure sharing obligations, and universal service fund (FDSU) integration.",
    Target_users_and_geography="All DRC consumers and businesses; initial focus on urban and peri-urban areas where backhaul exists.",
    Location_note="National policy; no town-level data used.",
    Dependencies_and_prerequisites="Ministry leadership; ARPTC regulatory authority; operator consultation; FDSU integration; affordability baseline data.",
    Main_implementation_risks_and_constraints="Policy may not be implemented; affordability targets may be missed; FDSU disbursement unverified; operator resistance to sharing obligations.",
    Expected_near_term_output="Draft national broadband policy published; affordability baseline established.",
    Measurable_outcome_indicator="Data basket price as % of GNI per capita; fixed broadband subscriptions per 100 inhabitants; number of infrastructure sharing agreements.",
    Measurable_outcome_definition="Data basket price = cost of 2GB mobile data monthly; fixed broadband subscriptions = active fixed internet connections.",
    Measurable_outcome_unit="% of monthly GNI per capita; subscriptions per 100 inhabitants; count of agreements.",
    Data_needed_to_evaluate="Operator tariff data; fixed broadband subscriptions; FDSU disbursement; sharing agreement records.",
    Approximate_time_horizon="12-24 months (planning estimate)",
    Cost_category="Low",
    Evidence_strength="Low-to-moderate — RWA-CS-002 directly verified but DRC has no existing policy; affordability data (18.8% of GNI per capita) is from aggregator.",
    Evidence_uncertainty="High — policy adoption, implementation, and affordability impact unverified.",
    Source_citations_and_links="RWA-CS-002 (MINICT/World Bank); StatOrigin/ITU (4 Oct 2026); comparative memo PART 5A row 5; ARPTC S2-2023 (inaccessible, documented gap).",
    Questions_requiring_validation="Will Ministry adopt policy? What affordability target is politically feasible? How will FDSU be integrated?",
)

add(
    Option_ID="DRC-OPT-011",
    Title="RDC-Pass integration pilot with high-volume public service",
    Intended_actor="Government (Ministry of Digital / ARPTC / participating ministry)",
    Problem_or_opportunity_addressed_in_DRC="RDC-Pass launched June 2026 but no verified live usage across services; no ministry service reachable through RDC-Pass; no user or transaction count. Foundational ID exists but active use is unproven.",
    DRC_evidence_supporting_the_need="RDC-Pass launched 13 June 2026 (Biometric Update, Globenewswire/Trident). Data Landscapers (Nov-Dec 2026): no live check against ID across services; no ministry service reachable; no user/transaction count. ONIP biometric national ID resumed April 2024 in 4 Kinshasa communes only.",
    Comparable_case_study_evidence="Rwanda Irembo e-government PPP (RWA-CS-001): 89 e-services (2018), 98% ID coverage, but 54% of users prefer agents and only 1,500 users accessed services directly — shows foundational ID is necessary but not sufficient for e-government usage.",
    What_the_comparison_does_and_does_not_show="Shows PPP e-government platforms can offer many services but direct user uptake is low without trust and agent-mediated access. DRC's RDC-Pass is at an earlier stage (pilot only).",
    Proposed_activity_or_pilot="Pilot RDC-Pass authentication for one high-volume public service (e.g., business registration or tax filing) in Kinshasa, measuring user uptake and transaction completion.",
    Target_users_and_geography="Citizens and businesses using one public service in Kinshasa.",
    Location_note="Kinshasa is the existing RDC-Pass pilot location; not based on town-level data.",
    Dependencies_and_prerequisites="Ministry partnership; RDC-Pass API access; user authentication flow; service digitization; trust communication.",
    Main_implementation_risks_and_constraints="RDC-Pass enrollment may be low; users may prefer agents (as in Rwanda); ministry service may not be digitized; trust in digital ID uncertain.",
    Expected_near_term_output="One public service integrated with RDC-Pass authentication; pilot user count and completion rate measured.",
    Measurable_outcome_indicator="Number of RDC-Pass-authenticated transactions; service completion rate; user satisfaction.",
    Measurable_outcome_definition="Authenticated transaction = user logged in via RDC-Pass; completion rate = transactions completed / started.",
    Measurable_outcome_unit="Count of transactions; % completion; % satisfaction.",
    Data_needed_to_evaluate="RDC-Pass authentication logs; service completion data; user survey; enrollment numbers.",
    Approximate_time_horizon="12-18 months (planning estimate)",
    Cost_category="Medium",
    Evidence_strength="Low-to-moderate — RWA-CS-001 directly verified; DRC RDC-Pass active use is a documented gap (no verified usage).",
    Evidence_uncertainty="High — RDC-Pass enrollment, user trust, and ministry integration all unverified.",
    Source_citations_and_links="RWA-CS-001 (World Bank/Örebro University); RDC-Pass launch (Biometric Update, Globenewswire/Trident, 13-18 June 2026); Data Landscapers (Nov-Dec 2026); ONIP (April 2024).",
    Questions_requiring_validation="Which ministry will partner? Will citizens trust RDC-Pass? What is current RDC-Pass enrollment? How will agent-mediated access work?",
)

add(
    Option_ID="DRC-OPT-012",
    Title="Right-of-way fee reform and fiber special-purpose vehicle study",
    Intended_actor="Government (Ministry of Infrastructure / ARPTC / Ministry of Finance)",
    Problem_or_opportunity_addressed_in_DRC="DRC has no fiber special-purpose vehicle. Fixed broadband data is unavailable. Right-of-way fees may be high/unpredictable (inferred from Nigeria experience). SNEL fiber (620 km, 2020) underutilized.",
    DRC_evidence_supporting_the_need="World Bank DE4A (2020): SCPT fiber backbone 620 km. Comparative memo Part 5A row 7: DRC has no fiber SPV. ARPTC S2-2023 inaccessible (fixed broadband gap).",
    Comparable_case_study_evidence="Nigeria fiber SPV + right-of-way reform (NGA-CS-003): proposed $2 billion SPV, right-of-way fee cap at N145/meter, target 120,000 km fiber — but proposal stage only, no outcomes. Shows SPV concept but not implementation results.",
    What_the_comparison_does_and_does_not_show="Shows an SPV concept exists but has not been implemented in Nigeria. Does not show cost savings or deployment results. DRC's fiber backbone (620 km) is far smaller than Nigeria's (35,000 km).",
    Proposed_activity_or_pilot="Commission a feasibility study for a DRC fiber special-purpose vehicle and right-of-way fee reform, including inventory of existing fiber (SNEL, operators), cost modeling, and financing options.",
    Target_users_and_geography="Government, ISPs, and businesses nationwide; initial focus on inter-city backhaul corridors.",
    Location_note="National study; no town-level fiber inventory exists in verified sources.",
    Dependencies_and_prerequisites="Ministry cooperation; operator fiber maps; World Bank/IFC technical assistance; financing options analysis.",
    Main_implementation_risks_and_constraints="Operator fiber data may be proprietary; right-of-way fees may be politically sensitive; no implementation precedent in DRC; financing uncertain.",
    Expected_near_term_output="Feasibility study report; fiber inventory; right-of-way fee options; financing model.",
    Measurable_outcome_indicator="Study completed; fiber kilometers inventoried; right-of-way fee options modeled.",
    Measurable_outcome_definition="Study completed = final report delivered; fiber kilometers = total length inventoried; fee options = number of scenarios modeled.",
    Measurable_outcome_unit="Binary (completed/not); km; count of options.",
    Data_needed_to_evaluate="Operator fiber maps; right-of-way fee schedules; construction costs; financing options.",
    Approximate_time_horizon="12-18 months (planning estimate)",
    Cost_category="Low",
    Evidence_strength="Low — NGA-CS-003 is proposed only (no outcomes); DRC fixed broadband data is a documented gap.",
    Evidence_uncertainty="High — operator cooperation, political willingness, and financing all unverified.",
    Source_citations_and_links="NGA-CS-003 (IFC 2025); World Bank DE4A (2020); comparative memo Part 5A row 7; ARPTC S2-2023 (inaccessible, documented gap).",
    Questions_requiring_validation="Will operators share fiber maps? What is the current right-of-way fee? Who will finance the SPV? What is the government's appetite?",
)

# Write CSV
os.makedirs(out_dir, exist_ok=True)
with open(out_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=HEADER)
    writer.writeheader()
    for row in rows:
        writer.writerow(row)

print(f"Wrote {len(rows)} rows to {out_path}")
