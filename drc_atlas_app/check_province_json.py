#!/usr/bin/env python3
import json

with open('C:/Users/pc/Documents/LAU/DRC_tech/drc_atlas_app/data/evidence_provinces.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("Type:", type(data))
if isinstance(data, dict):
    print("Keys:", list(data.keys())[:10])
    for k, v in list(data.items())[:3]:
        print(f"  {k}: type={type(v).__name__}")
        if isinstance(v, list) and len(v) > 0:
            print(f"    First item keys: {list(v[0].keys())[:10]}")
elif isinstance(data, list):
    print(f"List of {len(data)} items")
    if len(data) > 0:
        print(f"First item keys: {list(data[0].keys())[:10]}")