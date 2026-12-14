#!/usr/bin/env python3
"""Extract province-level and town-level data from evidence register for the atlas."""
import csv
import json
import os

# Read evidence register
evidence = []
with open('C:/Users/pc/Documents/LAU/DRC_tech/DRC_evidence_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        evidence.append(row)

# Read options register
options = []
with open('C:/Users/pc/Documents/LAU/DRC_tech/DRC_digital_options_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        options.append(row)

# Read case study register
case_studies = []
with open('C:/Users/pc/Documents/LAU/DRC_tech/DRC_comparative_case_study_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        case_studies.append(row)

# ============================================================
# Extract province-level indicators
# ============================================================
province_data = {}
town_points = []
national_indicators = []

for row in evidence:
    geo = row.get('Geographic precision', '').strip()
    prov = row.get('Province', '').strip()
    town = row.get('Town or site', '').strip()
    topic = row.get('Topic', '').strip()
    indicator_def = row.get('Indicator definition', '').strip()
    indicator_val = row.get('Indicator value', '').strip()
    indicator_unit = row.get('Indicator unit', '').strip()
    numerator = row.get('Numerator', '').strip()
    denominator = row.get('Denominator', '').strip()
    ref_year = row.get('Data reference year', '').strip()
    source_title = row.get('Source title', '').strip()
    source_pub_date = row.get('Source publication date', '').strip()
    source_url = row.get('Source direct URL', '').strip()
    source_page = row.get('Source page/table/section', '').strip()
    locator = row.get('Evidence excerpt or source locator', '').strip()
    verification = row.get('Verification status', '').strip()
    limitations = row.get('Known limitations', '').strip()
    does_not_establish = row.get('What evidence does not establish', '').strip()
    record_id = row.get('Record ID', '').strip()

    # Province-level indicators
    if geo == 'Province' and prov and indicator_val:
        if prov not in province_data:
            province_data[prov] = {
                'name': prov,
                'indicators': [],
                'towns': []
            }
        province_data[prov]['indicators'].append({
            'record_id': record_id,
            'topic': topic,
            'indicator_def': indicator_def,
            'indicator_val': indicator_val,
            'indicator_unit': indicator_unit,
            'numerator': numerator,
            'denominator': denominator,
            'ref_year': ref_year,
            'source_title': source_title,
            'source_pub_date': source_pub_date,
            'source_url': source_url,
            'source_page': source_page,
            'locator': locator,
            'verification': verification,
            'limitations': limitations,
            'does_not_establish': does_not_establish,
        })

    # National indicators
    if geo == 'National' and indicator_val:
        national_indicators.append({
            'record_id': record_id,
            'topic': topic,
            'plain_language': row.get('Plain-language description', '').strip(),
            'indicator_def': indicator_def,
            'indicator_val': indicator_val,
            'indicator_unit': indicator_unit,
            'numerator': numerator,
            'denominator': denominator,
            'ref_year': ref_year,
            'source_title': source_title,
            'source_pub_date': source_pub_date,
            'source_url': source_url,
            'source_page': source_page,
            'locator': locator,
            'verification': verification,
            'limitations': limitations,
            'does_not_establish': does_not_establish,
        })

    # Town-sited projects (points)
    if geo == 'Town' and town:
        town_points.append({
            'record_id': record_id,
            'topic': topic,
            'plain_language': row.get('Plain-language description', '').strip(),
            'town': town,
            'province': prov,
            'indicator_def': indicator_def,
            'indicator_val': indicator_val,
            'indicator_unit': indicator_unit,
            'ref_year': ref_year,
            'source_title': source_title,
            'source_pub_date': source_pub_date,
            'source_url': source_url,
            'source_page': source_page,
            'locator': locator,
            'verification': verification,
            'limitations': limitations,
            'does_not_establish': does_not_establish,
        })

# Known town coordinates (verified locations from sources)
town_coords = {
    'Kinshasa': (-4.4419, 15.2663),
    'Goma': (-1.6742, 29.2285),
    'Lubumbashi': (-11.6639, 27.4794),
    'Bukavu': (-2.5167, 28.8667),
    'Kisangani': (0.5153, 25.1934),
}

# Add coordinates to town points
for tp in town_points:
    if tp['town'] in town_coords:
        tp['lat'], tp['lon'] = town_coords[tp['town']]
    else:
        tp['lat'], tp['lon'] = None, None

# Province centroids (approximate, for map centering)
province_centroids = {
    'Kinshasa': (-4.4419, 15.2663),
    'Haut-Katanga': (-11.6639, 27.4794),
    'Nord-Kivu': (-1.6742, 29.2285),
    'Lualaba': (-10.8, 24.0),
    'Tshuapa': (-0.5, 22.0),
    'Bas-Uele': (3.0, 26.0),
    'Haut-Uele': (3.0, 28.0),
    'Ituri': (1.5, 30.0),
    'Tshopo': (0.5, 25.0),
    'Maniema': (-2.0, 26.0),
    'Sud-Kivu': (-2.5, 28.5),
    'Tanganyika': (-6.0, 29.0),
    'Haut-Lomami': (-7.0, 25.5),
    'Lomami': (-6.0, 24.5),
    'Kasai': (-6.5, 21.0),
    'Kasai Central': (-5.5, 21.5),
    'Kasai Oriental': (-6.0, 24.0),
    'Sankuru': (-2.0, 24.0),
    'Mai-Ndombe': (-2.5, 17.0),
    'Kwilu': (-5.0, 19.0),
    'Kwango': (-5.0, 18.0),
    'Kongo Central': (-5.0, 14.0),
    'Equateur': (0.0, 19.0),
    'Mongala': (1.0, 20.0),
    'Nord-Ubangi': (3.5, 20.0),
    'Sud-Ubangi': (3.0, 19.0),
    'Tshopo': (0.5, 25.0),
}

# Build the data structure for the HTML
atlas_data = {
    'provinces': province_data,
    'towns': town_points,
    'national': national_indicators,
    'town_coords': town_coords,
    'province_centroids': province_centroids,
}

# Save extracted data
output_path = 'C:/Users/pc/Documents/LAU/DRC_tech/atlas_data.json'
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(atlas_data, f, indent=2, ensure_ascii=False)

print(f"Province data: {len(province_data)} provinces")
print(f"Town points: {len(town_points)}")
print(f"National indicators: {len(national_indicators)}")
print(f"Town coords: {len(town_coords)}")
print(f"Saved to {output_path}")

# Print summary of province indicators
for prov, data in sorted(province_data.items()):
    print(f"\n{prov}: {len(data['indicators'])} indicators")
    for ind in data['indicators']:
        print(f"  - {ind['topic']}: {ind['indicator_val']} {ind['indicator_unit']} ({ind['ref_year']})")
