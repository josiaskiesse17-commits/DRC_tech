import json

with open('C:/Users/pc/Documents/LAU/DRC_tech/atlas_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("=== NATIONAL INDICATORS ===")
for ind in data['national']:
    print(f"  [{ind['record_id']}] {ind['topic']}")
    print(f"    {ind['plain_language']}")
    print(f"    Value: {ind['indicator_val']} {ind['indicator_unit']} (ref year: {ind['ref_year']})")
    print(f"    Numerator: {ind['numerator']}")
    print(f"    Denominator: {ind['denominator']}")
    print(f"    Source: {ind['source_title']} ({ind['source_pub_date']})")
    print(f"    Verification: {ind['verification']}")
    print()

print("=== TOWN POINTS ===")
for tp in data['towns']:
    print(f"  [{tp['record_id']}] {tp['town']} ({tp['province']})")
    print(f"    {tp['topic']}: {tp['plain_language'][:100]}")
    print(f"    Coords: {tp['lat']}, {tp['lon']}")
    print(f"    Source: {tp['source_title']} ({tp['source_pub_date']})")
    print()
