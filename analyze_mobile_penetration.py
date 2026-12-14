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
