with open('extracted/WB_DE4A_2020.txt', 'r', encoding='utf-8') as f:
    text = f.read()

checks = [
    ("9", "Internet penetration ~9%"),
    ("38,7", "Mobile penetration ~38.7%"),
    ("620", "SCPT fiber 620 km"),
    ("Airtel", "Airtel operator"),
    ("Vodacom", "Vodacom operator"),
    ("Orange", "Orange operator"),
    ("Africell", "Africell operator"),
]
for val, desc in checks:
    found = val.lower() in text.lower()
    print(f"{'OK' if found else 'MISS'} {desc}: '{val}' {'FOUND' if found else 'NOT FOUND'}")
