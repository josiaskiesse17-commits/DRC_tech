with open('extracted/WB_DE4A_2020.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# Search for mobile penetration values
import re
# Find lines with "38" or "mobile" or "penetration"
for line in text.split('\n'):
    if '38' in line and ('mobile' in line.lower() or 'penetration' in line.lower() or 'téléphonie' in line.lower()):
        print(f"LINE: {line[:200]}")
    if 'mobile phone penetration' in line.lower():
        print(f"LINE: {line[:200]}")
    if 'téléphonie mobile' in line.lower() and ('%' in line or 'penetration' in line.lower()):
        print(f"LINE: {line[:200]}")
