#!/usr/bin/env python3
import csv
import json
import os

BASE_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech"
DATA_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app/data"

# Load CSV
with open(os.path.join(BASE_DIR, "DRC_evidence_register.csv"), "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    csv_data = {r["Record ID"]: r for r in reader}

print("CSV records:", len(csv_data))

# Check key values
for rid in ["DRC-EV-004", "DRC-EV-005", "DRC-EV-100", "DRC-EV-101", "DRC-EV-102", "DRC-EV-103", "DRC-EV-104", "DRC-EV-105"]:
    if rid in csv_data:
        r = csv_data[rid]
        print(f"{rid}: {r['Indicator value']} {r['Indicator unit']} ({r['Data reference year']})")

# Check national JSON
with open(os.path.join(DATA_DIR, "evidence_national.json"), "r", encoding="utf-8") as f:
    national = json.load(f)

print("\nNational indicators:", len(national))
for ind in national:
    if ind["record_id"] == "DRC-EV-004":
        print(f"  DRC-EV-004 JSON: {ind['indicator_value']} {ind['indicator_unit']} ({ind['data_reference_year']})")
    if ind["record_id"] == "DRC-EV-005":
        print(f"  DRC-EV-005 JSON: {ind['indicator_value']} {ind['indicator_unit']} ({ind['data_reference_year']})")

# Check province JSON
with open(os.path.join(DATA_DIR, "evidence_provinces.json"), "r", encoding="utf-8") as f:
    provinces = json.load(f)

print("\nProvinces:", list(provinces.keys()))
for prov_name, inds in provinces.items():
    for ind in inds:
        print(f"  {prov_name}: {ind['record_id']} = {ind['indicator_value']} {ind['indicator_unit']}")

# Check town JSON
with open(os.path.join(DATA_DIR, "evidence_towns.json"), "r", encoding="utf-8") as f:
    towns = json.load(f)

print("\nTowns:", len(towns))
for t in towns:
    print(f"  {t['record_id']}: {t['town']} ({t['province']}) = {t['indicator_value']} {t['indicator_unit']}")
