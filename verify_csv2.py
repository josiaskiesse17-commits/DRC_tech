import csv
from collections import Counter

with open('DRC_evidence_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print('Total rows:', len(rows))
print('Columns:', len(reader.fieldnames))

empty_id = [i for i, r in enumerate(rows) if not r['Record ID']]
print('Rows with empty Record ID:', empty_id)

empty_topic = [i for i, r in enumerate(rows) if not r['Topic']]
print('Rows with empty Topic:', empty_topic)

vs = Counter(r['Verification status'] for r in rows)
print('\nVerification status counts:')
for k, v in vs.items():
    print('  %s: %d' % (k, v))

tc = Counter(r['Topic'].split(' > ')[0] for r in rows)
print('\nTopic counts:')
for k, v in tc.items():
    print('  %s: %d' % (k, v))

gp = Counter(r['Geographic precision'] for r in rows)
print('\nGeographic precision counts:')
for k, v in gp.items():
    print('  %s: %d' % (k, v))

print('\nFirst Record ID:', rows[0]['Record ID'])
print('Last Record ID:', rows[-1]['Record ID'])
