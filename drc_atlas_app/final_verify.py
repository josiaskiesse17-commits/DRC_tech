#!/usr/bin/env python3
"""Final verification: CSV data matches JSON data used by the app."""
import csv
import json
import os

BASE_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech"
DATA_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app/data"

def csv_val_matches(csv_v, json_v):
    """Check if CSV value matches JSON value (handling comma differences)."""
    if csv_v is None or json_v is None:
        return csv_v == json_v
    return str(csv_v).replace(",", "").strip() == str(json_v).replace(",", "").strip()

# Load CSV
with open(os.path.join(BASE_DIR, "DRC_evidence_register.csv"), "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    csv_data = {r["Record ID"]: r for r in reader}

print(f"CSV records loaded: {len(csv_data)}")

# Check national JSON matches CSV
with open(os.path.join(DATA_DIR, "evidence_national.json"), "r", encoding="utf-8") as f:
    national = json.load(f)

print("\n=== NATIONAL INDICATORS VERIFICATION ===")
all_match = True
for ind in national:
    rid = ind["record_id"]
    if rid in csv_data:
        csv_v = csv_data[rid]["Indicator value"]
        json_v = ind["indicator_value"]
        match = csv_val_matches(csv_v, json_v)
        if not match:
            all_match = False
            print(f"  MISMATCH {rid}: CSV={csv_v}, JSON={json_v}")
        else:
            print(f"  OK: {ind['record_id']} = {ind['indicator_value']} {ind['indicator_unit']} ({ind['data_reference_year']}) | {ind['verification_status'][:35]}")

print(f"\nNational indicators verified: {len(national)}")

# Check province JSON matches CSV
with open(os.path.join(DATA_DIR, "evidence_provinces.json"), "r", encoding="utf-8") as f:
    provinces = json.load(f)

print("\n=== PROVINCE INDICATORS VERIFICATION ===")
prov_count = 0
for prov_name, inds in provinces.items():
    for ind in inds:
        rid = ind["record_id"]
        prov_count += 1
        if rid in csv_data:
            csv_v = csv_data[rid]["Indicator value"]
            json_v = ind["indicator_value"]
            match = csv_val_matches(csv_v, json_v)
            if not match:
                all_match = False
                print(f"  MISMATCH {prov_name}/{rid}: CSV={csv_v}, JSON={json_v}")
            else:
                print(f"  OK: {prov_name}: {ind['record_id']} = {ind['indicator_value']} {ind['indicator_unit']} ({ind['data_reference_year']}) | {ind['verification_status'][:35]}")

print(f"\nProvince indicators verified: {prov_count}")

# Check town JSON matches CSV
with open(os.path.join(DATA_DIR, "evidence_towns.json"), "r", encoding="utf-8") as f:
    towns = json.load(f)

print(f"\n=== TOWN DATA VERIFICATION ===")
for t in towns:
    rid = t["record_id"]
    if rid in csv_data:
        csv_v = csv_data[rid]["Indicator value"]
        json_v = t["indicator_value"]
        match = csv_val_matches(csv_v, json_v)
        if not match:
            all_match = False
            print(f"  MISMATCH {t['town']}/{rid}: CSV={csv_v}, JSON={json_v}")
        else:
            print(f"  OK: {t['town']} ({t['province']}): {t['indicator_value']} {t['indicator_unit']} | Verif: {t['verification_status'][:35]} | Match: {match}")
        print(f"    Lat: {t['lat']}, Lon: {t['lon']}")

print(f"\nTown indicators verified: {len(towns)}")
print(f"\n=== ALL DATA MATCHES: {all_match} ===")
