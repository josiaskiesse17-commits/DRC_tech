#!/usr/bin/env python3
"""Verify data counts across all sources."""
import csv
import json
import os

BASE_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech"
DATA_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app/data"

# Load CSV
with open(os.path.join(BASE_DIR, "DRC_evidence_register.csv"), "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    csv_data = {r["Record ID"]: r for r in reader}

print(f"CSV total records: {len(csv_data)}")

# Count by geographic precision
from collections import Counter
geo_counts = Counter(r["Geographic precision"] for r in csv_data.values())
print(f"\nCSV geographic precision counts:")
for k, v in sorted(geo_counts.items()):
    print(f"  {k}: {v}")

# Load national JSON
with open(os.path.join(DATA_DIR, "evidence_national.json"), "r", encoding="utf-8") as f:
    national = json.load(f)
print(f"\nNational JSON count: {len(national)}")

# Check how many national records are actually indicators vs national_category
with open(os.path.join(DATA_DIR, "evidence_national_category.json"), "r", encoding="utf-8") as f:
    national_category = json.load(f)
print(f"National category items: {len(national_category)}")

# Check province JSON
with open(os.path.join(DATA_DIR, "evidence_provinces.json"), "r", encoding="utf-8") as f:
    provinces = json.load(f)
prov_count = sum(len(inds) for inds in provinces.values())
print(f"\nProvince indicators: {prov_count}")

# Check town JSON
with open(os.path.join(DATA_DIR, "evidence_towns.json"), "r", encoding="utf-8") as f:
    towns = json.load(f)
print(f"Town indicators: {len(towns)}")

# Total: national + province + town
total = len(national) + prov_count + len(towns)
print(f"\nTotal (national + province + town): {total}")
print(f"CSV total: {len(csv_data)}")
print(f"Difference: {len(csv_data) - total}")

# Show what's in national JSON (first few)
print(f"\nFirst 5 national records:")
for ind in national[:5]:
    print(f"  {ind['record_id']}: {ind['indicator_value']} ({ind['geographic_precision'] if 'geographic_precision' in ind else 'N/A'})")

# Check which CSV records are NOT in national
national_ids = {ind["record_id"] for ind in national}
csv_ids = set(csv_data.keys())
missing_from_national = csv_ids - national_ids
print(f"\nCSV records NOT in national JSON: {len(missing_from_national)}")
for rid in sorted(missing_from_national):
    print(f"  {rid}: {csv_data[rid]['Geographic precision']} - {csv_data[rid]['Indicator value'][:50]}")
