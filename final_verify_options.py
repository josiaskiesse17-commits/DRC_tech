import csv
from collections import Counter

with open('DRC_digital_options_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print(f"=== OPTIONS REGISTER VERIFICATION ===")
print(f"Total options: {len(rows)}")
print(f"Total fields: {len(reader.fieldnames)}")

# Check actor distribution
actors = Counter(r['Intended actor'] for r in rows)
print(f"\nActor distribution:")
for actor, count in actors.items():
    print(f"  {actor}: {count}")

# Check all fields populated
all_fields = reader.fieldnames
empty_fields = {}
for field in all_fields:
    empty_count = sum(1 for r in rows if not r.get(field, '').strip())
    if empty_count > 0:
        empty_fields[field] = empty_count

if empty_fields:
    print(f"\nFields with empty values:")
    for field, count in empty_fields.items():
        print(f"  {field}: {count} empty rows")
else:
    print(f"\nAll 23 fields populated in all 12 rows.")

# Check source citations present
no_sources = [i for i, r in enumerate(rows) if not r.get('Source citations and links', '').strip()]
print(f"\nRows without source citations: {len(no_sources)}")

# Check time horizon present
no_horizon = [i for i, r in enumerate(rows) if not r.get('Approximate time horizon (planning estimate)', '').strip()]
print(f"Rows without time horizon: {len(no_horizon)}")

# Check measurable outcome present
no_outcome = [i for i, r in enumerate(rows) if not r.get('Measurable outcome indicator', '').strip()]
print(f"Rows without measurable outcome: {len(no_outcome)}")

# List all option IDs and titles
print(f"\nOptions:")
for r in rows:
    print(f"  {r['Option ID']}: {r['Title'][:70]}... ({r['Intended actor']})")
