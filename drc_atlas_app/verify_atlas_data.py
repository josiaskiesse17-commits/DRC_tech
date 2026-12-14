#!/usr/bin/env python3
import json
import os

DATA_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app/data"

# Check province data
with open(os.path.join(DATA_DIR, "evidence_provinces.json"), "r", encoding="utf-8") as f:
    provinces = json.load(f)

print("Provinces:", list(provinces.keys()))
for prov_name, inds in provinces.items():
    for ind in inds:
        print(f"  {prov_name}: {ind['record_id']} = {ind['indicator_value']} {ind['indicator_unit']} ({ind['data_reference_year']}) | {ind['verification_status'][:40]}")

# Check town data
with open(os.path.join(DATA_DIR, "evidence_towns.json"), "r", encoding="utf-8") as f:
    towns = json.load(f)
print(f"\nTowns: {len(towns)}")
for t in towns:
    print(f"  {t['town']} ({t['province']}): {t['indicator_value']} {t['indicator_unit']} - {t['verification_status'][:40]}")

# Check city data
with open(os.path.join(DATA_DIR, "drc_cities_from_dbf.json"), "r", encoding="utf-8") as f:
    cities = json.load(f)
print(f"\nCities: {len(cities)}")
print(f"Sample: {cities[0] if cities else 'none'}")