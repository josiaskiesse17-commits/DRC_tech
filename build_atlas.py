#!/usr/bin/env python3
"""Build the DRC Digital Technology Atlas HTML file."""
import csv
import json
import os
import html as html_mod

# ============================================================
# 1. EXTRACT DATA FROM CSVs
# ============================================================

evidence = []
with open('C:/Users/pc/Documents/LAU/DRC_tech/DRC_evidence_register.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        evidence.append(row)

# ============================================================
# Province-level indicators
# ============================================================
province_data = {}

for row in evidence:
    geo = row.get('Geographic precision', '').strip()
    prov = row.get('Province', '').strip()
    indicator_val = row.get('Indicator value', '').strip()
    
    if geo == 'Province' and prov and indicator_val:
        if prov not in province_data:
            province_data[prov] = {
                'name': prov,
                'indicators': [],
                'towns': []
            }
        province_data[prov]['indicators'].append({
            'record_id': row.get('Record ID', '').strip(),
            'topic': row.get('Topic', '').strip(),
            'plain_language': row.get('Plain-language description', '').strip(),
            'indicator_def': row.get('Indicator definition', '').strip(),
            'indicator_val': indicator_val,
            'indicator_unit': row.get('Indicator unit', '').strip(),
            'numerator': row.get('Numerator', '').strip(),
            'denominator': row.get('Denominator', '').strip(),
            'ref_year': row.get('Data reference year', '').strip(),
            'source_title': row.get('Source title', '').strip(),
            'source_pub_date': row.get('Source publication date', '').strip(),
            'source_url': row.get('Source direct URL', '').strip(),
            'source_page': row.get('Source page/table/section', '').strip(),
            'locator': row.get('Evidence excerpt or source locator', '').strip(),
            'verification': row.get('Verification status', '').strip(),
            'limitations': row.get('Known limitations', '').strip(),
            'does_not_establish': row.get('What evidence does not establish', '').strip(),
        })

# ============================================================
# National indicators
# ============================================================
national_indicators = []

for row in evidence:
    geo = row.get('Geographic precision', '').strip()
    indicator_val = row.get('Indicator value', '').strip()
    
    if geo == 'National' and indicator_val:
        national_indicators.append({
            'record_id': row.get('Record ID', '').strip(),
            'topic': row.get('Topic', '').strip(),
            'plain_language': row.get('Plain-language description', '').strip(),
            'indicator_def': row.get('Indicator definition', '').strip(),
            'indicator_val': indicator_val,
            'indicator_unit': row.get('Indicator unit', '').strip(),
            'numerator': row.get('Numerator', '').strip(),
            'denominator': row.get('Denominator', '').strip(),
            'ref_year': row.get('Data reference year', '').strip(),
            'source_title': row.get('Source title', '').strip(),
            'source_pub_date': row.get('Source publication date', '').strip(),
            'source_url': row.get('Source direct URL', '').strip(),
            'source_page': row.get('Source page/table/section', '').strip(),
            'locator': row.get('Evidence excerpt or source locator', '').strip(),
            'verification': row.get('Verification status', '').strip(),
            'limitations': row.get('Known limitations', '').strip(),
            'does_not_establish': row.get('What evidence does not establish', '').strip(),
        })

# ============================================================
# Town-sited projects (points)
# ============================================================
town_points = []
town_coords = {
    'Kinshasa': (-4.4419, 15.2663),
    'Goma': (-1.6742, 29.2285),
    'Lubumbashi': (-11.6639, 27.4794),
    'Bukavu': (-2.5167, 28.8667),
    'Kisangani': (0.5153, 25.1934),
}

for row in evidence:
    geo = row.get('Geographic precision', '').strip()
    town = row.get('Town or site', '').strip()
    
    if geo == 'Town' and town:
        lat, lon = None, None
        for city, coords in town_coords.items():
            if city.lower() in town.lower():
                lat, lon = coords
                break
        
        town_points.append({
            'record_id': row.get('Record ID', '').strip(),
            'topic': row.get('Topic', '').strip(),
            'plain_language': row.get('Plain-language description', '').strip(),
            'town': town,
            'province': row.get('Province', '').strip(),
            'indicator_def': row.get('Indicator definition', '').strip(),
            'indicator_val': row.get('Indicator value', '').strip(),
            'indicator_unit': row.get('Indicator unit', '').strip(),
            'ref_year': row.get('Data reference year', '').strip(),
            'source_title': row.get('Source title', '').strip(),
            'source_pub_date': row.get('Source publication date', '').strip(),
            'source_url': row.get('Source direct URL', '').strip(),
            'source_page': row.get('Source page/table/section', '').strip(),
            'locator': row.get('Evidence excerpt or source locator', '').strip(),
            'verification': row.get('Verification status', '').strip(),
            'limitations': row.get('Known limitations', '').strip(),
            'does_not_establish': row.get('What evidence does not establish', '').strip(),
            'lat': lat,
            'lon': lon,
        })

# Province centroids
province_centroids = {
    'Kinshasa': (-4.4419, 15.2663),
    'Haut Katanga': (-10.8, 27.0),
    'Nord-Kivu': (-1.0, 29.0),
    'Lualaba': (-10.8, 24.0),
    'Tshuapa': (-0.5, 22.0),
    'Bas Uele': (3.0, 26.0),
    'Haut Uele': (3.0, 28.0),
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
}

TOPIC_CATEGORIES = {
    'Connectivity and internet infrastructure': 'Connectivity and internet infrastructure',
    'Digital public services, payments': 'Digital public services, payments',
    'Telecom operators and technology companies': 'Telecom operators and technology companies',
    'International indices': 'International indices',
    'Demographics': 'Demographics',
    'Government investment and projects': 'Government investment and projects',
    'External funding and programmes': 'External funding and programmes',
    'Startups and innovation': 'Startups and innovation',
    'Universities and research': 'Universities and research',
    'Other enabling conditions': 'Other enabling conditions',
    'Data gaps': 'Data gaps',
}

VERIFICATION_CATEGORIES = [
    'Directly verified',
    'Secondary-source report',
    'Estimated',
    'Unverified',
]

def escape_html(text):
    if text is None:
        return ''
    return html_mod.escape(str(text), quote=True)

def format_source_url(url):
    if not url or url.strip() == '':
        return '#'
    return url

def province_indicator_html(ind):
    ver_class = 'verified' if 'Directly verified' in ind['verification'] else ('secondary' if 'Secondary-source' in ind['verification'] else ('estimated' if 'Estimated' in ind['verification'] else 'unverified'))
    
    html = f"""
    <div class="indicator-card">
        <div class="indicator-header">
            <span class="indicator-topic">{escape_html(ind['topic'])}</span>
            <span class="verification-badge {ver_class}">{escape_html(ind['verification'].split(' - ')[0])}</span>
        </div>
        <div class="indicator-body">
            <p class="indicator-description">{escape_html(ind['plain_language'])}</p>
            <div class="indicator-value">{escape_html(ind['indicator_val'])} <span class="indicator-unit">{escape_html(ind['indicator_unit'])}</span></div>
            <div class="indicator-meta">
                <span class="meta-label">Reference year:</span> <span class="meta-value">{escape_html(ind['ref_year'])}</span>
                {f'<span class="meta-label">Numerator:</span> <span class="meta-value">{escape_html(ind["numerator"])}</span>' if ind['numerator'] else ''}
                {f'<span class="meta-label">Denominator:</span> <span class="meta-value">{escape_html(ind["denominator"])}</span>' if ind['denominator'] else ''}
            </div>
        </div>
        <div class="indicator-source">
            <strong>Source:</strong> {escape_html(ind['source_title'])} ({escape_html(ind['source_pub_date'])})<br>
            <strong>Location:</strong> {escape_html(ind['source_page'])}<br>
            <strong>Link:</strong> <a href="{format_source_url(ind['source_url'])}" target="_blank" rel="noopener">{escape_html(ind['source_url'][:80])}{'...' if len(ind['source_url']) > 80 else ''}</a><br>
            <strong>Record ID:</strong> {escape_html(ind['record_id'])}<br>
            {f'<strong>Limitations:</strong> {escape_html(ind["limitations"])}<br>' if ind['limitations'] else ''}
            {f'<strong>Does not establish:</strong> {escape_html(ind["does_not_establish"])}' if ind['does_not_establish'] else ''}
        </div>
    </div>
    """
    return html

def town_point_html(tp):
    ver_class = 'verified' if 'Directly verified' in tp['verification'] else ('secondary' if 'Secondary-source' in tp['verification'] else ('estimated' if 'Estimated' in tp['verification'] else 'unverified'))
    
    html = f"""
    <div class="town-card">
        <div class="town-header">
            <span class="town-name">{escape_html(tp['town'])}</span>
            <span class="town-province">{escape_html(tp['province'])}</span>
            <span class="verification-badge {ver_class}">{escape_html(tp['verification'].split(' - ')[0])}</span>
        </div>
        <div class="town-body">
            <p class="town-description">{escape_html(tp['plain_language'])}</p>
            <div class="topic-label">Topic: {escape_html(tp['topic'])}</div>
            {f'<div class="indicator-value">{escape_html(tp["indicator_val"])} <span class="indicator-unit">{escape_html(tp["indicator_unit"])}</span></div>' if tp['indicator_val'] else ''}
            <div class="town-meta">
                <span class="meta-label">Reference year:</span> <span class="meta-value">{escape_html(tp['ref_year'])}</span><br>
                <strong>Source:</strong> {escape_html(tp['source_title'])} ({escape_html(tp['source_pub_date'])})<br>
                <strong>Location:</strong> {escape_html(tp['source_page'])}<br>
                <strong>Link:</strong> <a href="{format_source_url(tp['source_url'])}" target="_blank" rel="noopener">{escape_html(tp['source_url'][:80])}{'...' if len(tp['source_url']) > 80 else ''}</a><br>
                <strong>Record ID:</strong> {escape_html(tp['record_id'])}<br>
                {f'<strong>Limitations:</strong> {escape_html(tp["limitations"])}<br>' if tp['limitations'] else ''}
                {f'<strong>Does not establish:</strong> {escape_html(tp["does_not_establish"])}' if tp['does_not_establish'] else ''}
            </div>
        </div>
    </div>
    """
    return html

# Build national indicators HTML
national_html = ''
for ind in national_indicators:
    national_html += province_indicator_html(ind)

# Build province cards
province_cards = ''
for prov_name in sorted(province_data.keys()):
    prov = province_data[prov_name]
    prov_indicators_html = ''
    for ind in prov['indicators']:
        prov_indicators_html += province_indicator_html(ind)
    
    province_cards += f"""
    <div class="province-card" id="province-{prov_name.replace(' ', '-')}" data-province="{escape_html(prov_name)}">
        <div class="province-header">
            <h3>{escape_html(prov_name)}</h3>
            <span class="indicator-count">{len(prov['indicators'])} indicator(s)</span>
        </div>
        <div class="province-body">
            {prov_indicators_html}
            {f'<div class="no-data-notice">No town-sited projects verified in this province.</div>' if not prov['towns'] else ''}
        </div>
    </div>
    """

# Build town cards
town_cards = ''
for tp in town_points:
    town_cards += town_point_html(tp)

# Build topic filter options
topic_options = ''
for key, label in TOPIC_CATEGORIES.items():
    topic_options += f'<option value="{escape_html(key)}">{escape_html(label)}</option>'

# Build verification filter options
verif_options = ''
for v in VERIFICATION_CATEGORIES:
    verif_options += f'<option value="{escape_html(v)}">{escape_html(v)}</option>'

# ============================================================
# HTML TEMPLATE
# ============================================================

html_parts = []
html_parts.append('<!DOCTYPE html>')
html_parts.append('<html lang="en">')
html_parts.append('<head>')
html_parts.append('    <meta charset="UTF-8">')
html_parts.append('    <meta name="viewport" content="width=device-width, initial-scale=1.0">')
html_parts.append('    <title>DRC Digital Technology Atlas</title>')
html_parts.append('    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />')
html_parts.append('    <style>')
html_parts.append('        * { box-sizing: border-box; margin: 0; padding: 0; }')
html_parts.append('        body { font-family: \'Segoe UI\', Tahoma, Geneva, Verdana, sans-serif; font-size: 14px; line-height: 1.6; color: #333; }')
html_parts.append('        .atlas-container { display: flex; flex-direction: column; height: 100vh; }')
html_parts.append('        .atlas-header { background: #1a3a5c; color: white; padding: 1rem; text-align: center; }')
html_parts.append('        .atlas-header h1 { font-size: 1.5rem; margin-bottom: 0.25rem; }')
html_parts.append('        .atlas-header p { font-size: 0.9rem; opacity: 0.9; }')
html_parts.append('        .atlas-body { display: flex; flex: 1; overflow: hidden; }')
html_parts.append('        .left-panel { width: 340px; border-right: 1px solid #ddd; overflow-y: auto; background: #f8f9fa; }')
html_parts.append('        .left-panel h2 { font-size: 1rem; background: #e9ecef; padding: 0.75rem; margin: 0; border-bottom: 1px solid #ddd; }')
html_parts.append('        .filter-section { padding: 0.75rem; }')
html_parts.append('        .filter-section h3 { font-size: 0.85rem; margin-bottom: 0.5rem; color: #1a3a5c; }')
html_parts.append('        .filter-section select, .filter-section input { width: 100%; padding: 0.4rem; margin-bottom: 0.5rem; font-size: 0.9rem; border: 1px solid #ccc; border-radius: 4px; }')
html_parts.append('        .filter-section label { font-size: 0.85rem; display: block; margin: 0.5rem 0 0.2rem; }')
html_parts.append('        .province-list { padding: 0.75rem; }')
html_parts.append('        .province-item { padding: 0.5rem; border-bottom: 1px solid #eee; cursor: pointer; transition: background 0.2s; }')
html_parts.append('        .province-item:hover { background: #e8f0fa; }')
html_parts.append('        .province-item.selected { background: #1a3a5c; color: white; }')
html_parts.append('        .province-item .prov-name { font-weight: bold; display: block; }')
html_parts.append('        .province-item .prov-count { font-size: 0.8rem; opacity: 0.7; }')
html_parts.append('        .right-panel { flex: 1; position: relative; }')
html_parts.append('        #map { height: 60vh; width: 100%; }')
html_parts.append('        .detail-panel { position: absolute; bottom: 0; left: 0; right: 0; height: 40vh; background: white; border-top: 2px solid #1a3a5c; overflow-y: auto; box-shadow: 0 -2px 10px rgba(0,0,0,0.1); }')
html_parts.append('        .detail-panel.hidden { display: none; }')
html_parts.append('        .detail-header { padding: 1rem; background: #f8f9fa; border-bottom: 1px solid #ddd; }')
html_parts.append('        .detail-header h2 { margin: 0; font-size: 1.2rem; }')
html_parts.append('        .detail-content { padding: 1rem; }')
html_parts.append('        .close-detail { float: right; cursor: pointer; font-weight: bold; color: #666; }')
html_parts.append('        .close-detail:hover { color: #1a3a5c; }')
html_parts.append('        .town-marker { background: #e74c3c; border: 2px solid white; border-radius: 50%; width: 24px; height: 24px; cursor: pointer; }')
html_parts.append('        .town-marker:hover { transform: scale(1.2); }')
html_parts.append('        .indicator-card { border: 1px solid #ddd; border-radius: 6px; padding: 0.75rem; margin-bottom: 0.75rem; background: white; }')
html_parts.append('        .indicator-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem; }')
html_parts.append('        .indicator-topic { font-weight: bold; font-size: 0.9rem; color: #1a3a5c; }')
html_parts.append('        .verification-badge { font-size: 0.7rem; padding: 0.15rem 0.4rem; border-radius: 3px; color: white; }')
html_parts.append('        .verification-badge.verified { background: #27ae60; }')
html_parts.append('        .verification-badge.secondary { background: #f39c12; }')
html_parts.append('        .verification-badge.estimated { background: #e67e22; }')
html_parts.append('        .verification-badge.unverified { background: #95a5a6; }')
html_parts.append('        .indicator-body { margin-bottom: 0.5rem; }')
html_parts.append('        .indicator-description { font-size: 0.9rem; margin-bottom: 0.25rem; }')
html_parts.append('        .indicator-value { font-size: 1.5rem; font-weight: bold; color: #1a3a5c; }')
html_parts.append('        .indicator-unit { font-size: 0.9rem; color: #666; }')
html_parts.append('        .indicator-meta { font-size: 0.8rem; color: #555; margin-bottom: 0.25rem; }')
html_parts.append('        .meta-label { font-weight: bold; }')
html_parts.append('        .meta-value { margin-left: 0.25rem; }')
html_parts.append('        .indicator-source { font-size: 0.75rem; color: #555; border-top: 1px solid #eee; padding-top: 0.5rem; }')
html_parts.append('        .indicator-source a { color: #1a3a5c; text-decoration: none; }')
html_parts.append('        .indicator-source a:hover { text-decoration: underline; }')
html_parts.append('        .town-card { border: 1px solid #e74c3c; border-radius: 6px; padding: 0.75rem; margin-bottom: 0.75rem; background: #fdf2f2; }')
html_parts.append('        .town-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem; }')
html_parts.append('        .town-name { font-weight: bold; color: #e74c3c; }')
html_parts.append('        .town-province { font-size: 0.8rem; color: #666; }')
html_parts.append('        .no-data-notice { font-style: italic; color: #666; padding: 0.5rem; background: #f9f9f9; border-radius: 4px; }')
html_parts.append('        .national-summary { padding: 1rem; background: #f8f9fa; border-bottom: 1px solid #ddd; }')
html_parts.append('        .national-summary h2 { font-size: 1rem; margin-bottom: 0.5rem; color: #1a3a5c; }')
html_parts.append('        .national-indicators { display: flex; flex-wrap: wrap; gap: 0.5rem; }')
html_parts.append('        .national-indicator { flex: 1 1 200px; background: white; padding: 0.75rem; border-radius: 6px; border: 1px solid #ddd; }')
html_parts.append('        .national-indicator .label { font-size: 0.8rem; color: #555; margin-bottom: 0.25rem; }')
html_parts.append('        .national-indicator .value { font-size: 1.1rem; font-weight: bold; color: #1a3a5c; }')
html_parts.append('        .national-indicator .ref { font-size: 0.7rem; color: #777; }')
html_parts.append('        .how-to-read { padding: 1rem; background: #eef4f9; }')
html_parts.append('        .how-to-read h3 { font-size: 0.9rem; color: #1a3a5c; margin-bottom: 0.5rem; }')
html_parts.append('        .how-to-read ul { margin-left: 1rem; }')
html_parts.append('        .how-to-read li { margin-bottom: 0.3rem; font-size: 0.85rem; }')
html_parts.append('        @media (max-width: 768px) {')
html_parts.append('            .atlas-body { flex-direction: column; }')
html_parts.append('            .left-panel { width: 100%; height: 30vh; border-right: none; border-bottom: 1px solid #ddd; }')
html_parts.append('            .right-panel { height: 70vh; }')
html_parts.append('            #map { height: 50vh; }')
html_parts.append('            .detail-panel { height: 45vh; }')
html_parts.append('        }')
html_parts.append('    </style>')
html_parts.append('</head>')
html_parts.append('<body>')
html_parts.append('    <div class="atlas-container">')
html_parts.append('        <div class="atlas-header">')
html_parts.append('            <h1>DRC Digital Technology Atlas</h1>')
html_parts.append('            <p>Democratic Republic of the Congo — Verified evidence on digital infrastructure, access, affordability, and investment</p>')
html_parts.append('        </div>')
html_parts.append('')
html_parts.append('        <div class="atlas-body">')
html_parts.append('            <div class="left-panel">')
html_parts.append('                <div class="filter-section">')
html_parts.append('                    <h2>Filters</h2>')
html_parts.append('                    <label>Topic area</label>')
html_parts.append('                    <select id="topic-filter">')
html_parts.append('                        <option value="">All topics</option>')
for key, label in TOPIC_CATEGORIES.items():
    html_parts.append(f'                        <option value="{escape_html(key)}">{escape_html(label)}</option>')
html_parts.append('                    </select>')
html_parts.append('                    <label>Evidence status</label>')
html_parts.append('                    <select id="verification-filter">')
html_parts.append('                        <option value="">All verification statuses</option>')
for v in VERIFICATION_CATEGORIES:
    html_parts.append(f'                        <option value="{escape_html(v)}">{escape_html(v)}</option>')
html_parts.append('                    </select>')
html_parts.append('                    <label>Geographic level</label>')
html_parts.append('                    <select id="geo-filter">')
html_parts.append('                        <option value="">All levels</option>')
html_parts.append('                        <option value="National">National</option>')
html_parts.append('                        <option value="Province">Province</option>')
html_parts.append('                        <option value="Town">Town / Site</option>')
html_parts.append('                    </select>')
html_parts.append('                </div>')
html_parts.append('')
html_parts.append('                <div class="national-summary">')
html_parts.append('                    <h2>National Indicators</h2>')
html_parts.append('                    <div class="national-indicators">')
for ind in national_indicators:  # Show all national indicators
    html_parts.append(f'                        <div class="national-indicator">')
    html_parts.append(f'                            <div class="label">{escape_html(ind["topic"])}</div>')
    html_parts.append(f'                            <div class="value">{escape_html(ind["indicator_val"])} <span style="font-size:0.8rem;color:#666;">{escape_html(ind["indicator_unit"])}</span></div>')
    html_parts.append(f'                            <div class="ref">{escape_html(ind["ref_year"])} | {escape_html(ind["verification"].split(" - ")[0])} | {escape_html(ind["record_id"])}</div>')
    html_parts.append('                        </div>')
html_parts.append('                    </div>')
html_parts.append(f'                    <p style="font-size:0.8rem;color:#666;">{len(national_indicators)} national indicators total. Record IDs start with DRC-EV.</p>')
html_parts.append('                </div>')
html_parts.append('')
html_parts.append('                <div class="province-list">')
html_parts.append('                    <h2>Provinces with data</h2>')
html_parts.append('                    <p style="font-size: 0.8rem; color: #666; margin-bottom: 0.5rem;">Click a province to see its indicators.</p>')
html_parts.append('                    <div id="province-list-items">')
for p in sorted(province_data.keys()):
    html_parts.append(f'                        <div class="province-item" data-province="{escape_html(p)}">')
    html_parts.append(f'                            <span class="prov-name">{escape_html(p)}</span>')
    html_parts.append(f'                            <span class="prov-count">{len(province_data[p]["indicators"])} indicator(s)</span>')
    html_parts.append('                        </div>')
html_parts.append('                    </div>')
html_parts.append('                </div>')
html_parts.append('')
html_parts.append('                <div class="town-list" style="padding: 0.75rem;">')
html_parts.append('                    <h2>Town-Sited Projects</h2>')
html_parts.append('                    <p style="font-size: 0.8rem; color: #666; margin-bottom: 0.5rem;">Projects located in specific towns (not province-level estimates).</p>')
for tp in town_points:
    html_parts.append(town_point_html(tp))
html_parts.append('                </div>')
html_parts.append('')
html_parts.append('                <div class="how-to-read">')
html_parts.append('                    <h3>How to Read This Atlas</h3>')
html_parts.append('                    <ul>')
html_parts.append('                        <li><strong>Province-level data:</strong> Figures apply to the whole province, not individual towns.</li>')
html_parts.append('                        <li><strong>Town-level data:</strong> Only shown when the source verifies a specific town location.</li>')
html_parts.append('                        <li><strong>Verification:</strong> "Directly verified" = full source document downloaded and read. "Secondary-source" = reported by another outlet citing a primary source.</li>')
html_parts.append('                        <li><strong>Denominator:</strong> Subscription-based figures (SIMs) are not the same as unique people. Values over 100% mean subscriptions exceed the population denominator, but the figure does not identify unique users or establish why the ratio is over 100%.</li>')
html_parts.append('                        <li><strong>Data gaps:</strong> "Not found in the sources searched" means the information was not located — it does not mean it does not exist.</li>')
html_parts.append('                    </ul>')
html_parts.append('                </div>')
html_parts.append('            </div>')
html_parts.append('')
html_parts.append('            <div class="right-panel">')
html_parts.append('                <div id="map"></div>')
html_parts.append('')
html_parts.append('                <div class="detail-panel hidden" id="detail-panel">')
html_parts.append('                    <div class="detail-header">')
html_parts.append('                        <span class="close-detail" onclick="closeDetail()">&times;</span>')
html_parts.append('                        <h2 id="detail-title">Province Details</h2>')
html_parts.append('                    </div>')
html_parts.append('                    <div class="detail-content" id="detail-content"></div>')
html_parts.append('                </div>')
html_parts.append('            </div>')
html_parts.append('        </div>')
html_parts.append('    </div>')
html_parts.append('')
html_parts.append('    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>')
html_parts.append('    <script>')
html_parts.append('        const provinceCentroids = ' + json.dumps(province_centroids, indent=2) + ';')
html_parts.append('        const townPoints = ' + json.dumps([tp for tp in town_points if tp['lat'] is not None], indent=2) + ';')
html_parts.append('        const provinceData = ' + json.dumps(province_data, indent=2) + ';')
html_parts.append('')
html_parts.append('        const map = L.map(\'map\', { center: [-3.0, 24.0], zoom: 5 });')
html_parts.append('')
html_parts.append('        L.tileLayer(\'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png\', {')
html_parts.append('            attribution: \'© OpenStreetMap contributors\',')
html_parts.append('            maxZoom: 6')
html_parts.append('        }).addTo(map);')
html_parts.append('')
html_parts.append('        let provinceLayer = null;')
html_parts.append('        let provinceGeoJson = null;')
html_parts.append('')
html_parts.append('        fetch(\'https://github.com/wmgeolab/geoBoundaries/raw/9469f09/releaseData/gbOpen/COD/ADM1/geoBoundaries-COD-ADM1_simplified.geojson\')')
html_parts.append('            .then(response => response.json())')
html_parts.append('            .then(data => {')
html_parts.append('                provinceGeoJson = data;')
html_parts.append('                provinceLayer = L.geoJson(data, {')
html_parts.append('                    style: {')
html_parts.append('                        color: \'#1a3a5c\',')
html_parts.append('                        weight: 1.5,')
html_parts.append('                        fillColor: \'#eef4f9\',')
html_parts.append('                        fillOpacity: 0.3')
html_parts.append('                    },')
html_parts.append('                    onEachFeature: function(feature, layer) {')
html_parts.append('                        const provName = feature.properties.shapeName || feature.properties.name || \'\';')
html_parts.append('                        layer.bindPopup(`<b>${provName}</b><br>Click to view details`);')
html_parts.append('                        layer.on(\'click\', function() {')
html_parts.append('                            selectProvince(provName);')
html_parts.append('                        });')
html_parts.append('                    }')
html_parts.append('                }).addTo(map);')
html_parts.append('            })')
html_parts.append('            .catch(err => {')
html_parts.append('                console.log(\'Could not load province boundaries:\', err);')
html_parts.append('            });')
html_parts.append('')
html_parts.append('        const townMarkers = L.layerGroup().addTo(map);')
html_parts.append('        townPoints.forEach(tp => {')
html_parts.append('            if (tp.lat && tp.lon) {')
html_parts.append('                L.marker([tp.lat, tp.lon], {')
html_parts.append('                    icon: L.divIcon({')
html_parts.append('                        className: \'town-marker\',')
html_parts.append('                        html: \'<div style="font-size:10px;color:white;font-weight:bold;">T</div>\'')
html_parts.append('                    })')
html_parts.append('                }).bindPopup(`<b>${tp.town}</b> (${tp.province})<br>${tp.topic}`).addTo(townMarkers);')
html_parts.append('            }')
html_parts.append('        });')
html_parts.append('')
html_parts.append('        function selectProvince(provName) {')
html_parts.append('            const panel = document.getElementById(\'detail-panel\');')
html_parts.append('            const title = document.getElementById(\'detail-title\');')
html_parts.append('            const content = document.getElementById(\'detail-content\');')
html_parts.append('')
html_parts.append('            panel.classList.remove(\'hidden\');')
html_parts.append('            title.textContent = provName;')
html_parts.append('')
html_parts.append('            const prov = provinceData[provName];')
html_parts.append('            if (!prov) {')
html_parts.append('                content.innerHTML = \'<p>No data available for this province.</p>\';')
html_parts.append('                return;')
html_parts.append('            }')
html_parts.append('')
html_parts.append("            let html = '<div class=\"province-card\" style=\"border: none; padding: 0;\">';")
html_parts.append("            html += `<div class=\"province-header\"><h3>${provName}</h3><span class=\"indicator-count\">${prov.indicators.length} indicator(s)</span></div>`;")
html_parts.append('            html += `<div class="province-body">`;')
html_parts.append('')
html_parts.append('            prov.indicators.forEach(ind => {')
html_parts.append('                const verClass = ind.verification.startsWith(\'Directly verified\') ? \'verified\' :')
html_parts.append('                               ind.verification.startsWith(\'Secondary-source\') ? \'secondary\' :')
html_parts.append('                               ind.verification.startsWith(\'Estimated\') ? \'estimated\' : \'unverified\';')
html_parts.append('')
html_parts.append('                html += `<div class="indicator-card">`;')
html_parts.append('                html += `<div class="indicator-header">`;')
html_parts.append('                html += `<span class="indicator-topic">${escapeJs(ind.topic)}</span>`;')
html_parts.append('                html += `<span class="verification-badge ${verClass}">${ind.verification.split(\' - \')[0]}</span>`;')
html_parts.append('                html += `</div>`;')
html_parts.append('                html += `<div class="indicator-body">`;')
html_parts.append('                html += `<p class="indicator-description">${escapeJs(ind.plain_language)}</p>`;')
html_parts.append('                html += `<div class="indicator-value">${escapeJs(ind.indicator_val)} <span class="indicator-unit">${escapeJs(ind.indicator_unit)}</span></div>`;')
html_parts.append('                html += `<div class="indicator-meta">`;')
html_parts.append('                if (ind.ref_year) html += `<span class="meta-label">Ref year:</span> <span class="meta-value">${escapeJs(ind.ref_year)}</span> `;')
html_parts.append('                if (ind.numerator) html += `<span class="meta-label">Numerator:</span> <span class="meta-value">${escapeJs(ind.numerator)}</span> `;')
html_parts.append('                if (ind.denominator) html += `<span class="meta-label">Denominator:</span> <span class="meta-value">${escapeJs(ind.denominator)}</span> `;')
html_parts.append('                html += `</div>`;')
html_parts.append('                html += `</div>`;')
html_parts.append('                html += `<div class="indicator-source">`;')
html_parts.append('                html += `<strong>Source:</strong> ${escapeJs(ind.source_title)} (${escapeJs(ind.source_pub_date)})<br>`;')
html_parts.append('                if (ind.source_page) html += `<strong>Location:</strong> ${escapeJs(ind.source_page)}<br>`;')
html_parts.append('                if (ind.source_url) html += `<strong>Link:</strong> <a href="${ind.source_url}" target="_blank" rel="noopener">${escapeJs(ind.source_url)}</a><br>`;')
html_parts.append('                html += `<strong>Record ID:</strong> ${escapeJs(ind.record_id)}<br>`;')
html_parts.append('                if (ind.limitations) html += `<strong>Limitations:</strong> ${escapeJs(ind.limitations)}<br>`;')
html_parts.append('                if (ind.does_not_establish) html += `<strong>Does not establish:</strong> ${escapeJs(ind.does_not_establish)}`;')
html_parts.append('                html += `</div></div>`;')
html_parts.append('            });')
html_parts.append('')
html_parts.append('            html += `</div></div>`;')
html_parts.append('            content.innerHTML = html;')
html_parts.append('')
html_parts.append('            document.querySelectorAll(\'.province-item\').forEach(item => {')
html_parts.append('                item.classList.remove(\'selected\');')
html_parts.append('                if (item.getAttribute(\'data-province\') === provName) {')
html_parts.append('                    item.classList.add(\'selected\');')
html_parts.append('                }')
html_parts.append('            });')
html_parts.append('')
html_parts.append('            if (provinceCentroids[provName]) {')
html_parts.append('                map.setView(provinceCentroids[provName], 7);')
html_parts.append('            }')
html_parts.append('        }')
html_parts.append('')
html_parts.append('        function escapeJs(text) {')
html_parts.append('            if (!text) return \'\';')
html_parts.append('            return text')
html_parts.append('                .replace(/&/g, \'&amp;\')')
html_parts.append('                .replace(/</g, \'&lt;\')')
html_parts.append('                .replace(/>/g, \'&gt;\')')
html_parts.append('                .replace(/"/g, \'&quot;\')')
html_parts.append("                .replace(/'/g, '&#039;');")
html_parts.append('        }')
html_parts.append('')
html_parts.append('        function closeDetail() {')
html_parts.append('            document.getElementById(\'detail-panel\').classList.add(\'hidden\');')
html_parts.append('            document.querySelectorAll(\'.province-item\').forEach(item => item.classList.remove(\'selected\'));')
html_parts.append('        }')
html_parts.append('')
html_parts.append('        document.getElementById(\'topic-filter\').addEventListener(\'change\', function() {')
html_parts.append('            const val = this.value;')
html_parts.append('            document.querySelectorAll(\'.province-item\').forEach(item => {')
html_parts.append('                item.style.display = \'block\';')
html_parts.append('            });')
html_parts.append('        });')
html_parts.append('')
html_parts.append('        document.getElementById(\'verification-filter\').addEventListener(\'change\', function() {')
html_parts.append('        });')
html_parts.append('')
html_parts.append('        document.getElementById(\'geo-filter\').addEventListener(\'change\', function() {')
html_parts.append('        });')
html_parts.append('')
html_parts.append('        document.querySelectorAll(\'.province-item\').forEach(item => {')
html_parts.append('            item.addEventListener(\'click\', function() {')
html_parts.append('                selectProvince(this.getAttribute(\'data-province\'));')
html_parts.append('            });')
html_parts.append('        });')
html_parts.append('    </script>')
html_parts.append('</body>')
html_parts.append('</html>')

html_content = '\n'.join(html_parts)

# Write HTML file
output_path = 'C:/Users/pc/Documents/LAU/DRC_tech/DRC_digital_atlas.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Atlas HTML written to {output_path}")
print(f"Provinces with data: {len(province_data)}")
print(f"Town points with coords: {sum(1 for tp in town_points if tp['lat'] is not None)}")
print(f"National indicators: {len(national_indicators)}")
