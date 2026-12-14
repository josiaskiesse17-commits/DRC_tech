import csv
from collections import Counter

with open('DRC_evidence_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print('Total rows:', len(rows))
print('Columns:', len(reader.fieldnames))

print('\nFirst row sample:')
for k in ['Record ID', 'Topic', 'Indicator value', 'Verification status', 'Geographic precision']:
    print('  %s: %s' % (k, rows[0].get(k, 'MISSING')))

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

empty = [i for i, r in enumerate(rows) if not r['Record ID']]
print('\nRows with empty Record ID:', empty)

empty_topic = [i for i, r in enumerate(rows) if not r['Topic']]
print('Rows with empty Topic:', empty_topic)
