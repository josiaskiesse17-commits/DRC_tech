#!/usr/bin/env python3
"""Verify data integrity between CSV and JSON outputs."""
import csv
import json
import os

BASE_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech"
DATA_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app/data"

# Load CSV
with open(os.path.join(BASE_DIR, "DRC_evidence_register.csv"), "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    csv_data = {r["Record ID"]: r for r in reader}

errors = []

# Check national indicators
with open(os.path.join(DATA_DIR, "evidence_national.json"), "r", encoding="utf-8") as f:
    national = json.load(f)

for ind in national:
    rid = ind["record_id"]
    if rid in csv_data:
        csv_val = csv_data[rid]["Indicator value"]
        json_val = ind["indicator_value"]
        if csv_val != json_val:
            errors.append(f"National {rid}: CSV={csv_val}, JSON={json_val}")
        # Check other fields
        for field in ["indicator_unit", "data_reference_year", "source_title", "source_publication_date"]:
            csv_f = csv_data[rid].get(field.replace("indicator_", "").replace("data_", "data_"), "")
            # Map field names
            csv_field_map = {
                "indicator_unit": "Indicator unit",
                "data_reference_year": "Data reference year",
                "source_title": "Source title",
                "source_publication_date": "Source publication date",
            }
            csv_key = csv_field_map.get(field, field)
            csv_val2 = csv_data[rid].get(csv_key, "")
            json_val2 = ind.get(field, "")
            if csv_val2 != json_val2:
                errors.append(f"National {rid} {field}: CSV={csv_val2}, JSON={json_val2}")

print(f"National indicators: {len(national)} checked")

# Check province indicators
with open(os.path.join(DATA_DIR, "evidence_provinces.json"), "r", encoding="utf-8") as f:
    provinces = json.load(f)

prov_count = 0
for prov_name, prov_data in provinces.items():
    for ind in prov_data.get("indicators", []):
        rid = ind["record_id"]
        prov_count += 1
        if rid in csv_data:
            csv_val = csv_data[rid]["Indicator value"]
            json_val = ind["indicator_value"]
            if csv_val != json_val:
                errors.append(f"Province {prov_name} {rid}: CSV={csv_val}, JSON={json_val}")

print(f"Province indicators: {prov_count} checked")

# Check town indicators
with open(os.path.join(DATA_DIR, "evidence_towns.json"), "r", encoding="utf-8") as f:
    towns = json.load(f)

for ind in towns:
    rid = ind["record_id"]
    if rid in csv_data:
        csv_val = csv_data[rid]["Indicator value"]
        json_val = ind["indicator_value"]
        if csv_val != json_val:
            errors.append(f"Town {rid}: CSV={csv_val}, JSON={json_val}")

print(f"Town indicators: {len(towns)} checked")

if errors:
    print(f"\nERRORS FOUND ({len(errors)}):")
    for e in errors:
        print(f"  {e}")
else:
    print("\nAll data values match between CSV and JSON!")
