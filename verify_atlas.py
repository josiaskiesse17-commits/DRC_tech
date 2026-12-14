with open('C:/Users/pc/Documents/LAU/DRC_tech/DRC_digital_atlas.html', 'r', encoding='utf-8') as f:
    content = f.read()

checks = [
    ('Kinshasa', 'Province name'),
    ('Haut Katanga', 'Province name'),
    ('Nord-Kivu', 'Province name'),
    ('Leaflet', 'Leaflet JS'),
    ('OpenStreetMap', 'OSM tiles'),
    ('geoBoundaries', 'GeoJSON URL'),
    ('provinceCentroids', 'Province centroids'),
    ('townPoints', 'Town points data'),
    ('provinceData', 'Province data'),
    ('DRC-EV-001', 'Record ID reference'),
    ('66.8', 'Mobile penetration value'),
    ('21.5', 'Electricity access value'),
    ('18.8', 'Data basket affordability'),
    ('33.8', 'IDI score'),
    ('How to Read This Atlas', 'How-to-read section'),
    ('Data gaps', 'Data gaps section'),
    ('national-indicator', 'National indicator card'),
    ('town-card', 'Town card'),
    ('indicator-card', 'Indicator card'),
    ('province-item', 'Province item'),
]

for text, desc in checks:
    found = text in content
    print(f"{'OK' if found else 'MISS'} {desc}: \"{text}\"")

print(f"\nTotal indicator-card occurrences: {content.count('indicator-card')}")
print(f"Total town-card occurrences: {content.count('town-card')}")
print(f"Total national-indicator occurrences: {content.count('national-indicator')}")
print(f"File size: {len(content)} bytes")
