with open('extracted/ARPTC_T4_25.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# Check for numbers with spaces (French format)
checks = [
    ("73 928 980", "Total subscriptions"),
    ("36 984 064", "Mobile internet subs"),
    ("34 338 873", "Mobile money subs"),
    ("647 915 451", "Global revenue"),
    ("18 820 942", "Kinshasa subs"),
    ("8 782 297", "Haut-Katanga subs"),
    ("74 079 901", "Provincial total subs"),
    ("98 370 000", "Provincial total pop"),
]
for val, desc in checks:
    found = val in text
    print(f"{'OK' if found else 'MISS'} {desc}: '{val}' {'FOUND' if found else 'NOT FOUND'}")

# Also check what's around "TOTAL" or "Total"
import re
# Find lines with "TOTAL" or "Total"
for line in text.split('\n'):
    if 'TOTAL' in line.upper() or 'Total' in line:
        if any(c.isdigit() for c in line):
            print(f"LINE: {line[:200]}")
