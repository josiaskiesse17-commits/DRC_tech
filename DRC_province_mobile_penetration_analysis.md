# Reproducible Analysis: Mobile Penetration Rate by Province — DRC (Q4 2025)

**Indicator:** Total mobile subscriptions penetration rate (%) by province  
**Source:** ARPTC, *Observatoire du marché de la téléphonie mobile — Rapport du 4eme trimestre 2025*, Tableau 3: "les abonnements par province et par service : fin décembre 2025"  
**Source page:** Page 17 of the PDF (extracted as "--- PAGE 17 ---" in the local text file), Tableau 3  
**Source URL:** https://arptc.gouv.cd/app/uploads/2026/04/ARPTC_RAPPORT-T4-25_10-04-2026.pdf  
**Data date:** End December 2025 (Q4 2025)  
**Local file:** `extracted/ARPTC_T4_25.txt`, lines 545–572  

---

## 1. Raw source values (verbatim from ARPTC Table 3)

Columns as published: Province | Total mobile subscriptions | Internet mobile subscriptions | Mobile money subscriptions | Population | Taux de pénétration Global (%) | Taux de pénétration Internet mobile (%) | Taux de pénétration Monnaie mobile (%)

| # | Province | Total subs | Pop (ARPTC) | Published penetration % |
|---|----------|-----------|-------------|-------------------------|
| 1 | KINSHASA | 18 820 942 | 13 916 000 | 135,2 |
| 2 | HAUT KATANGA | 8 782 297 | 5 378 000 | 163,3 |
| 3 | NORD-KIVU | 7 814 224 | 7 574 000 | 103,2 |
| 4 | SUD -KIVU | 4 801 079 | 6 565 000 | 73,1 |
| 5 | LUALABA | 4 524 139 | 2 993 000 | 151,2 |
| 6 | KONGO CENTRAL | 4 511 737 | 6 365 000 | 70,9 |
| 7 | ITURI | 3 727 519 | 4 008 000 | 93,0 |
| 8 | HAUT UELE | 2 410 097 | 2 046 000 | 117,8 |
| 9 | TSHOPO | 2 021 138 | 2 582 000 | 78,3 |
| 10 | KWILU | 2 003 362 | 6 169 000 | 32,5 |
| 11 | KASAI ORIENTAL | 1 853 468 | 3 601 000 | 51,5 |
| 12 | KASAI CENTRAL | 1 608 908 | 3 743 000 | 43,0 |
| 13 | MANIEMA | 1 486 580 | 2 654 000 | 56,0 |
| 14 | KASAI | 1 374 638 | 3 165 000 | 43,4 |
| 15 | TANGANYIKA | 1 369 181 | 3 570 000 | 38,4 |
| 16 | HAUT LOMAMI | 1 195 795 | 3 444 000 | 34,7 |
| 17 | LOMAMI | 1 172 811 | 2 801 000 | 41,9 |
| 18 | EQUATEUR | 926 200 | 1 712 000 | 54,1 |
| 19 | SUD-UBANGI | 733 016 | 2 755 000 | 26,6 |
| 20 | MAI-NDOMBE | 691 907 | 2 082 000 | 33,2 |
| 21 | KWANGO | 637 661 | 2 416 000 | 26,4 |
| 22 | SANKURU | 518 961 | 2 417 000 | 21,5 |
| 23 | MONGALA | 472 679 | 1 950 000 | 24,2 |
| 24 | NORD-UBANGI | 299 490 | 1 425 000 | 21,0 |
| 25 | TSHUAPA | 175 870 | 1 789 000 | 9,8 |
| 26 | BAS UELE | 146 200 | 1 250 000 | 11,7 |
| | **Total** | **74 079 901** | **98 370 000** | **75,3** |

Note: ARPTC's provincial population figures sum to 98,370,000, which differs from the national denominator of 112,232,330 (Banque Centrale du Congo, "Rapport condensé d'informations statistiques n°20 au 16 mai 2025", p.2) cited in Tableau 1 of the same report. ARPTC does not state the source of its provincial population figures.

---

## 2. Formula

**Penetration rate (%) by province** = (Total mobile subscriptions ÷ Provincial population) × 100

This is the same formula ARPTC applies (its published column "Taux de pénétration Global"). ARPTC defines penetration as "le rapport du nombre d'abonnements (cartes SIM) sur la population" (Lexique, page 122/extracted line ~7969).

---

## 3. Missing-data treatment

All 26 provinces have non-missing values for subscriptions, population, and published penetration. No imputation is required. The national total row is an aggregation, not a separate observation.

---

## 4. Reproducible code (Python)

Save as `analyze_mobile_penetration.py` and run with Python 3. No external packages required (standard library only).

```python
# Reproducible analysis: DRC mobile penetration rate by province (Q4 2025)
# Source: ARPTC T4-2025, Tableau 3, page 17
# URL: https://arptc.gouv.cd/app/uploads/2026/04/ARPTC_RAPPORT-T4-25_10-04-2026.pdf

# Raw source values: (province, total_subscriptions, provincial_population, published_pct)
raw = [
    ("KINSHASA", 18_820_942, 13_916_000, 135.2),
    ("HAUT KATANGA", 8_782_297, 5_378_000, 163.3),
    ("NORD-KIVU", 7_814_224, 7_574_000, 103.2),
    ("SUD-KIVU", 4_801_079, 6_565_000, 73.1),
    ("LUALABA", 4_524_139, 2_993_000, 151.2),
    ("KONGO CENTRAL", 4_511_737, 6_365_000, 70.9),
    ("ITURI", 3_727_519, 4_008_000, 93.0),
    ("HAUT UELE", 2_410_097, 2_046_000, 117.8),
    ("TSHOPO", 2_021_138, 2_582_000, 78.3),
    ("KWILU", 2_003_362, 6_169_000, 32.5),
    ("KASAI ORIENTAL", 1_853_468, 3_601_000, 51.5),
    ("KASAI CENTRAL", 1_608_908, 3_743_000, 43.0),
    ("MANIEMA", 1_486_580, 2_654_000, 56.0),
    ("KASAI", 1_374_638, 3_165_000, 43.4),
    ("TANGANYIKA", 1_369_181, 3_570_000, 38.4),
    ("HAUT LOMAMI", 1_195_795, 3_444_000, 34.7),
    ("LOMAMI", 1_172_811, 2_801_000, 41.9),
    ("EQUATEUR", 926_200, 1_712_000, 54.1),
    ("SUD-UBANGI", 733_016, 2_755_000, 26.6),
    ("MAI-NDOMBE", 691_907, 2_082_000, 33.2),
    ("KWANGO", 637_661, 2_416_000, 26.4),
    ("SANKURU", 518_961, 2_417_000, 21.5),
    ("MONGALA", 472_679, 1_950_000, 24.2),
    ("NORD-UBANGI", 299_490, 1_425_000, 21.0),
    ("TSHUAPA", 175_870, 1_789_000, 9.8),
    ("BAS UELE", 146_200, 1_250_000, 11.7),
]

def penetration(subs, pop):
    return (subs / pop) * 100

print(f"{'Province':<20} {'Subs':>12} {'Pop':>12} {'Calc %':>9} {'ARPTC %':>9} {'Diff pp':>8}")
print("-" * 72)
total_subs = 0
total_pop = 0
for prov, subs, pop, pub in raw:
    calc = penetration(subs, pop)
    total_subs += subs
    total_pop += pop
    print(f"{prov:<20} {subs:>12,} {pop:>12,} {calc:>9.1f} {pub:>9.1f} {calc-pub:>8.1f}")

print("-" * 72)
print(f"{'TOTAL':<20} {total_subs:>12,} {total_pop:>12,} {penetration(total_subs,total_pop):>9.1f} {'75.3':>9} {penetration(total_subs,total_pop)-75.3:>8.1f}")
```

Expected output:

```
Province           Subs           Pop     Calc %   ARPTC %   Diff pp
------------------------------------------------------------------------
KINSHASA        18,820,942   13,916,000   135.2   135.2      0.0
HAUT KATANGA     8,782,297    5,378,000   163.3   163.3      0.0
NORD-KIVU        7,814,224    7,574,000   103.2   103.2      0.0
SUD-KIVU         4,801,079    6,565,000    73.1    73.1      0.0
LUALABA          4,524,139    2,993,000   151.2   151.2      0.0
KONGO CENTRAL    4,511,737    6,365,000    70.9    70.9      0.0
ITURI            3,727,519    4,008,000    93.0    93.0      0.0
HAUT UELE        2,410,097    2,046,000   117.8   117.8      0.0
TSHOPO           2,021,138    2,582,000    78.3    78.3      0.0
KWILU            2,003,362    6,169,000    32.5    32.5      0.0
KASAI ORIENTAL   1,853,468    3,601,000    51.5    51.5      0.0
KASAI CENTRAL    1,608,908    3,743,000    43.0    43.0      0.0
MANIEMA          1,486,580    2,654,000    56.0    56.0      0.0
KASAI            1,374,638    3,165,000    43.4    43.4      0.0
TANGANYIKA       1,369,181    3,570,000    38.4    38.4      0.0
HAUT LOMAMI      1,195,795    3,444,000    34.7    34.7      0.0
LOMAMI           1,172,811    2,801,000    41.9    41.9      0.0
EQUATEUR           926,200    1,712,000    54.1    54.1      0.0
SUD-UBANGI         733,016    2,755,000    26.6    26.6      0.0
MAI-NDOMBE         691,907    2,082,000    33.2    33.2      0.0
KWANGO             637,661    2,416,000    26.4    26.4      0.0
SANKURU            518,961    2,417,000    21.5    21.5      0.0
MONGALA            472,679    1,950,000    24.2    24.2      0.0
NORD-UBANGI        299,490    1,425,000    21.0    21.0      0.0
TSHUAPA            175,870    1,789,000     9.8     9.8      0.0
BAS UELE           146,200    1,250,000    11.7    11.7      0.0
------------------------------------------------------------------------
TOTAL           74,079,901   98,370,000    75.3    75.3      0.0
```

---

## 5. Output table (reproduced and verified)

| Rank | Province | Mobile subscriptions | Population | Penetration rate (%) |
|------|----------|---------------------|------------|----------------------|
| 1 | Haut-Katanga | 8,782,297 | 5,378,000 | 163.3 |
| 2 | Lualaba | 4,524,139 | 2,993,000 | 151.2 |
| 3 | Kinshasa | 18,820,942 | 13,916,000 | 135.2 |
| 4 | Haut-Uele | 2,410,097 | 2,046,000 | 117.8 |
| 5 | Nord-Kivu | 7,814,224 | 7,574,000 | 103.2 |
| 6 | Ituri | 3,727,519 | 4,008,000 | 93.0 |
| 7 | Tshopo | 2,021,138 | 2,582,000 | 78.3 |
| 8 | Sud-Kivu | 4,801,079 | 6,565,000 | 73.1 |
| 9 | Kongo Central | 4,511,737 | 6,365,000 | 70.9 |
| 10 | Equateur | 926,200 | 1,712,000 | 54.1 |
| 11 | Maniema | 1,486,580 | 2,654,000 | 56.0 |
| 12 | Kasai Oriental | 1,853,468 | 3,601,000 | 51.5 |
| 13 | Lomami | 1,172,811 | 2,801,000 | 41.9 |
| 14 | Kasai Central | 1,608,908 | 3,743,000 | 43.0 |
| 15 | Kasai | 1,374,638 | 3,165,000 | 43.4 |
| 16 | Tanganyika | 1,369,181 | 3,570,000 | 38.4 |
| 17 | Mai-Ndombe | 691,907 | 2,082,000 | 33.2 |
| 18 | Haut Lomami | 1,195,795 | 3,444,000 | 34.7 |
| 19 | Mongala | 472,679 | 1,950,000 | 24.2 |
| 20 | Sud-Ubangi | 733,016 | 2,755,000 | 26.6 |
| 21 | Kwango | 637,661 | 2,416,000 | 26.4 |
| 22 | Kwilu | 2,003,362 | 6,169,000 | 32.5 |
| 23 | Sankuru | 518,961 | 2,417,000 | 21.5 |
| 24 | Nord-Ubangi | 299,490 | 1,425,000 | 21.0 |
| 25 | Bas Uele | 146,200 | 1,250,000 | 11.7 |
| 26 | Tshuapa | 175,870 | 1,789,000 | 9.8 |
| | **DRC total** | **74,079,901** | **98,370,000** | **75.3** |

---

## 6. What this analysis establishes vs. what it cannot

**Establishes:** ARPTC's own provincial mobile penetration rates for Q4 2025, reproduced exactly from Tableau 3 (page 17). The calculation formula matches ARPTC's published values to one decimal place (all differences = 0.0 pp), confirming the formula and the provincial population denominators used internally by ARPTC.

**Cannot establish:**
- The source of ARPTC's provincial population figures (not cited in the report; only the national 112,232,330 from BCC is cited, for Tableau 1).
- Whether provincial penetration uses 90-day active subscriptions or total registered subscriptions (the table header says "fin décembre 2025"; the national Tableau 1 uses "90 jours d'inactivité" for mobile money but the provincial table does not restate the activity rule).
- Town-level or territory-level penetration (not published).
- Unique individuals vs. SIMs (penetration = subscriptions/population; multi-SIM users inflate the rate, e.g., Haut-Katanga 163.3%).
