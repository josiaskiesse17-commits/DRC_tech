#!/usr/bin/env python3
"""Final verification of town coordinates and penetration caveat data."""
import json
import os

DATA_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app/data"

print("=== TOWN DATA VERIFICATION ===")
with open(os.path.join(DATA_DIR, "evidence_towns.json"), "r", encoding="utf-8") as f:
    towns = json.load(f)

for t in towns:
    print(f"  {t['town']} ({t['province']}):")
    print(f"    Record: {t['record_id']}")
    print(f"    Value: {t['indicator_value']} {t['indicator_unit']}")
    print(f"    Coords: lat={t['lat']}, lon={t['lon']}")
    print(f"    Verification: {t['verification_status']}")
    print()

print("\n=== PENETRATION VALUES OVER 100% ===")
with open(os.path.join(DATA_DIR, "evidence_provinces.json"), "r", encoding="utf-8") as f:
    provinces = json.load(f)

for prov_name, inds in provinces.items():
    for ind in inds:
        try:
            val_str = ind.get("indicator_val", "")
            val = float(val_str.replace(",", "").replace("%", ""))
            if val > 100:
                print(f"  {prov_name}: {ind['record_id']} = {ind['indicator_value']}% (OVER 100% - SIM penetration caveat applies)")
                print(f"    Numerator: {ind.get('numerator', 'N/A')}")
                print(f"    Denominator: {ind.get('denominator', 'N/A')}")
                print(f"    Limitations: {ind.get('known_limitations', 'N/A')}")
        except (ValueError, AttributeError, TypeError):
            pass

print("\n=== VERIFICATION STATUS SUMMARY ===")
with open(os.path.join(DATA_DIR, "evidence_national.json"), "r", encoding="utf-8") as f:
    national = json.load(f)

verif_categories = {}
for ind in national:
    v = ind["verification_status"]
    verif_category = v.split(" - ")[0] if " - " in v else v
    verif_categories[verif_category] = verif_categories.get(verif_category, 0) + 1

for v, c in sorted(verif_categories.items()):
    print(f"  {v}: {c} indicators")
