import csv
with open('C:\\Users\\pc\\Documents\\LAU\\DRC_tech/DRC_evidence_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        topic = row.get('Topic','')
        desc = row.get('Plain-language description','')
        org = row.get('Organization','')
        combined = (topic + ' ' + desc + ' ' + org).lower()
        if any(term in combined for term in ['universal', 'access fund', 'interop', 'digital id', 'foundational', 'national id', 'electricity', 'snel']):
            print(f"ID={row['Record ID']} | Country={row['Country']} | Topic={topic} | Org={org}")
            print(f"  Desc: {desc[:150]}")
            print(f"  Source: {row.get('Source title','')} | {row.get('Source publication date','')}")
            print()
