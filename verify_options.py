import csv
from collections import Counter

with open('DRC_digital_options_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print(f"Total rows: {len(rows)}")
print(f"Columns: {len(reader.fieldnames)}")

actors = Counter(r['Intended actor'] for r in rows)
print(f"Actors: {dict(actors)}")

for field in ['Option ID', 'Title', 'Intended actor', 'Problem or opportunity addressed in DRC', 'Source citations and links']:
    empty = [i for i, r in enumerate(rows) if not r.get(field, '')]
    if empty:
        print(f"WARNING: {field} empty in rows: {empty}")

print(f"Option IDs: {[r['Option ID'] for r in rows]}")
