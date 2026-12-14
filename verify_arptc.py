with open('extracted/ARPTC_T4_25.txt', 'r', encoding='utf-8') as f:
    text = f.read()

checks = [
    ("73,928,980", "Total subscriptions Tableau 1"),
    ("65,9", "Penetration 65.9%"),
    ("36,984,064", "Mobile internet subs"),
    ("33,0", "Mobile internet penetration 33.0%"),
    ("34,338,873", "Mobile money subs"),
    ("30,60", "Mobile money penetration 30.60%"),
    ("647,915,451", "Global revenue"),
    ("4,696,578,463", "Voice traffic"),
    ("490,121,271,108", "Data traffic"),
    ("18,820,942", "Kinshasa subs"),
    ("135,2", "Kinshasa penetration"),
    ("8,782,297", "Haut-Katanga subs"),
    ("163,3", "Haut-Katanga penetration"),
    ("7,814,224", "Nord-Kivu subs"),
    ("4,524,139", "Lualaba subs"),
    ("175,870", "Tshuapa subs"),
    ("9,8", "Tshuapa penetration"),
    ("146,200", "Bas-Uele subs"),
    ("11,7", "Bas-Uele penetration"),
    ("74,079,901", "Provincial total subs"),
    ("98,370,000", "Provincial total pop"),
]
for val, desc in checks:
    found = val in text
    print(f"{'OK' if found else 'MISS'} {desc}: '{val}' {'FOUND' if found else 'NOT FOUND'}")
