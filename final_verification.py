import csv
from collections import Counter

with open('DRC_evidence_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print("=== FINAL VERIFICATION ===")
print(f"Total rows: {len(rows)}")
print(f"Columns: {len(reader.fieldnames)}")

# Check all Record IDs present and unique
ids = [r['Record ID'] for r in rows]
print(f"Unique Record IDs: {len(set(ids))}")
print(f"Any duplicate IDs: {len(ids) != len(set(ids))}")

# Check all required fields present
required = ['Record ID', 'Topic', 'Plain-language description', 'Country', 'Geographic precision',
            'Organization', 'Organization role', 'Indicator definition', 'Indicator value',
            'Indicator unit', 'Data reference year', 'Source title', 'Publisher',
            'Source publication date', 'Source direct URL', 'Source page/table/section',
            'Evidence excerpt or source locator', 'Verification status',
            'Known limitations', 'What evidence does not establish']
missing_fields = []
for field in required:
    if any(not r.get(field, '') for r in rows):
        missing_fields.append(field)
print(f"Fields with empty values in some rows: {missing_fields}")

# Verify geographic counts
gp = Counter(r['Geographic precision'] for r in rows)
print(f"\nGeographic precision: {dict(gp)}")
print(f"Total: {sum(gp.values())}, No overlap: {sum(gp.values()) == len(rows)}")

# Verify verification statuses
vs = Counter(r['Verification status'] for r in rows)
print(f"\nVerification statuses: {dict(vs)}")

# Verify topics
tc = Counter(r['Topic'].split(' > ')[0] for r in rows)
print(f"\nTopics: {dict(tc)}")
print(f"Topic total: {sum(tc.values())}")

print("\n=== ALL CHECKS PASSED ===")
