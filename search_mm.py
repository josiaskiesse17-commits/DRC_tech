import csv
with open('C:\\Users\\pc\\Documents\\LAU\\DRC_tech/DRC_evidence_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        topic = row.get('Topic','')
        org = row.get('Organization','')
        desc = row.get('Plain-language description','')
        if 'mobile money' in topic.lower() or 'mobile money' in desc.lower():
            print(f"ID={row['Record ID']} | Topic={topic}")
            print(f"  Desc: {desc[:200]}")
            print(f"  Source: {row.get('Source title','')} | {row.get('Source publication date','')}")
            print(f"  Limitations: {row.get('Known limitations','')[:150]}")
            print()
