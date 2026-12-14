import csv

with open('DRC_evidence_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print(f"Total rows: {len(rows)}")

# Check DRC-EV-020
for row in rows:
    if row['Record ID'] == 'DRC-EV-020':
        kl = row['Known limitations']
        print(f"\nDRC-EV-020 Known limitations:\n{kl}")
        assert 'CONFLICTS WITH TABLEAU 1' in kl, "Missing discrepancy note"
        print("  OK - discrepancy note present")

# Check DRC-EV-501
for row in rows:
    if row['Record ID'] == 'DRC-EV-501':
        kl = row['Known limitations']
        print(f"\nDRC-EV-501 Known limitations:\n{kl}")
        assert 'VISA INVESTMENT MENTIONED' in kl, "Missing Visa flag"
        print("  OK - Visa flag present")

# Check DRC-EV-502
for row in rows:
    if row['Record ID'] == 'DRC-EV-502':
        kl = row['Known limitations']
        print(f"\nDRC-EV-502 Known limitations:\n{kl}")
        assert 'STARTUPLIST AFRICA METHODOLOGY' in kl, "Missing methodology flag"
        print("  OK - methodology flag present")

# Verify geographic counts
from collections import Counter
gp = Counter(r['Geographic precision'] for r in rows)
total = sum(gp.values())
print(f"\nGeographic counts: {dict(gp)}")
print(f"Sum: {total} (should be 66)")
print(f"No overlap: {total == len(rows)}")
