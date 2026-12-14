with open('extracted/ARPTC_T1_26.txt', 'r', encoding='utf-8') as f:
    text = f.read()

checks = [
    ("74 969 343", "Total subscriptions T1-26"),
    ("66,8", "Penetration 66.8%"),
    ("38 221 003", "Mobile internet subs T1-26"),
    ("33 932 080", "Mobile money subs T1-26"),
    ("632 159 583", "Global revenue T1-26"),
    ("361 751 572", "Data revenue T1-26"),
]
for val, desc in checks:
    found = val in text
    print(f"{'OK' if found else 'MISS'} {desc}: '{val}' {'FOUND' if found else 'NOT FOUND'}")

# Verify GSMA values
print("\n--- GSMA verification ---")
with open('extracted/GSMA_DRC_2025.txt', 'r', encoding='utf-8') as f:
    gsmatext = f.read()

gsma_checks = [
    ("68", "3G coverage 68%"),
    ("57", "4G coverage 57%"),
    ("32", "Coverage gap 32%"),
    ("51", "Usage gap ~51%"),
    ("37", "Unique subscribers ~37M"),
]
for val, desc in gsma_checks:
    found = val in gsmatext
    print(f"{'OK' if found else 'MISS'} {desc}: '{val}' {'FOUND' if found else 'NOT FOUND'}")
