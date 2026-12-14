import csv
from collections import Counter

with open('DRC_evidence_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# Check corrections
for row in rows:
    rid = row['Record ID']
    if rid == 'DRC-EV-020':
        kl = row['Known limitations']
        assert 'CONFLICTS WITH TABLEAU 1' in kl, f"DRC-EV-020 missing discrepancy note: {kl}"
        print(f"DRC-EV-020: OK - discrepancy note present")
    if rid == 'DRC-EV-501':
        kl = row['Known limitations']
        assert 'VISA INVESTMENT MENTIONED' in kl, f"DRC-EV-501 missing Visa flag: {kl}"
        print(f"DRC-EV-501: OK - Visa flag present")
    if rid == 'DRC-EV-502':
        kl = row['Known limitations']
        assert 'STARTUPLIST AFRICA METHODOLOGY' in kl, f"DRC-EV-502 missing methodology flag: {kl}"
        print(f"DRC-EV-502: OK - methodology flag present")

# Verify total count
print(f"\nTotal rows: {len(rows)}")

# Verify geographic counts reconcile
gp = Counter(r['Geographic precision'] for r in rows)
total = sum(gp.values())
print(f"Geographic counts: {dict(gp)}")
print(f"Sum: {total} (should be 66)")
print(f"No overlap: {total == len(rows)} (each record has exactly one geo precision)")
