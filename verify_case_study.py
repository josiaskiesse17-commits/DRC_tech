import csv
from collections import Counter

with open('DRC_comparative_case_study_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print(f"Total rows: {len(rows)}")
print(f"Columns: {len(reader.fieldnames)}")

countries = Counter(r['Country'] for r in rows)
print(f"\nCountries: {dict(countries)}")

topics = Counter(r['Topic area'] for r in rows)
print(f"\nTopics: {dict(topics)}")

vs = Counter(r['Verification status'] for r in rows)
print(f"\nVerification statuses: {dict(vs)}")

for field in ['Record ID', 'Country', 'Topic area', 'Initiative / programme name', 'Source title', 'Publisher', 'Verification status']:
    empty = [i for i, r in enumerate(rows) if not r.get(field, '')]
    if empty:
        print(f"WARNING: {field} empty in rows: {empty}")

print(f"\nRecord IDs: {[r['Record ID'] for r in rows]}")
