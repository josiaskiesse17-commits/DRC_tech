#!/usr/bin/env python3
"""Final data integrity verification for the atlas."""
import csv
import json
import os

BASE_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech"
DATA_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app/data"

# Load CSV
with open(os.path.join(BASE_DIR, "DRC_evidence_register.csv"), "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    csv_data = {r["Record ID"]: r for r in reader}

print(f"CSV records loaded: {len(csv_data)}")

# Check national JSON matches CSV
with open(os.path.join(DATA_DIR, "evidence_national.json"), "r", encoding="utf-8") as f:
    national = json.load(f)

print(f"\nNational indicators: {len(national)}")
national_match = 0
national_mismatch = 0
for ind in national:
    rid = ind["record_id"]
    if rid in csv_data:
        csv_v = csv_data[rid]["Indicator value"]
        json_v = ind["indicator_value"]
        if str(csv_v).replace(",", "").strip() == str(json_v).replace(",", "").strip():
            national_match += 1
        else:
            national_mismatch += 1
            print(f"  MISMATCH {rid}: CSV={csv_v}, JSON={json_v}")
print(f"National: {national_match} match, {national_mismatch} mismatch")

# Check province JSON matches CSV
with open(os.path.join(DATA_DIR, "evidence_provinces.json"), "r", encoding="utf-8") as f:
    provinces = json.load(f)

prov_count = 0
prov_match = 0
prov_mismatch = 0
for prov_name, inds in provinces.items():
    for ind in inds:
        rid = ind["record_id"]
        prov_count += 1
        if rid in csv_data:
            csv_v = csv_data[rid]["Indicator value"]
            json_v = ind["indicator_value"]
            if str(csv_v).replace(",", "").strip() == str(json_v).replace(",", "").strip():
                prov_match += 1
            else:
                prov_mismatch += 1
                print(f"  MISMATCH {prov_name}/{rid}: CSV={csv_v}, JSON={json_v}")
print(f"\nProvince indicators: {prov_match} match, {prov_mismatch} mismatch (total {prov_count})")

# Check town JSON matches CSV
with open(os.path.join(DATA_DIR, "evidence_towns.json"), "r", encoding="utf-8") as f:
    towns = json.load(f)

town_match = 0
town_mismatch = 0
for t in towns:
    rid = t["record_id"]
    if rid in csv_data:
        csv_v = csv_data[rid]["Indicator value"]
        json_v = t["indicator_value"]
        if str(csv_v).replace(",", "").strip() == str(json_v).replace(",", "").strip():
            town_match += 1
        else:
            town_mismatch += 1
            print(f"  MISMATCH {t['town']}/{rid}: CSV={csv_v}, JSON={json_v}")
print(f"\nTown indicators: {town_match} match, {town_mismatch} mismatch (total {len(towns)})")

# Count verification statuses in national data
verif_categories = {}
for ind in national:
    v = ind["verification_status"]
    cat = v.split(" - ")[0] if " - " in v else v
    verif_categories[cat] = verif_categories.get(cat, 0) + 1

print(f"\nVerification status breakdown (national indicators):")
for v, c in sorted(verif_categories.items()):
    print(f"  {v}: {c}")

print(f"\n=== SUMMARY ===")
print(f"CSV records: {len(csv_data)}")
print(f"National indicators: {len(national)}")
print(f"Province indicators: {prov_count}")
print(f"Town indicators: {len(towns)}")
print(f"Total: {len(national) + prov_count + len(towns)}")
