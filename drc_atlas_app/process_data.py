#!/usr/bin/env python3
"""Process DRC evidence register CSV into JSON for the atlas frontend."""
import csv
import json
import os
import html as html_mod

BASE_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech"
OUTPUT_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app/data"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def clean_text(val):
    if val is None:
        return ""
    return str(val).strip()

def load_evidence_register():
    records = []
    with open(os.path.join(BASE_DIR, "DRC_evidence_register.csv"), "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rec = {
                "record_id": clean_text(row.get("Record ID", "")),
                "topic": clean_text(row.get("Topic", "")),
                "plain_language": clean_text(row.get("Plain-language description", "")),
                "country": clean_text(row.get("Country", "")),
                "province": clean_text(row.get("Province", "")),
                "territory": clean_text(row.get("Territory", "")),
                "town": clean_text(row.get("Town or site", "")),
                "geographic_precision": clean_text(row.get("Geographic precision", "")),
                "organization": clean_text(row.get("Organization", "")),
                "organization_role": clean_text(row.get("Organization role", "")),
                "amount": clean_text(row.get("Amount", "")),
                "currency": clean_text(row.get("Currency", "")),
                "fiscal_year": clean_text(row.get("Fiscal year", "")),
                "funding_status": clean_text(row.get("Funding status", "")),
                "project_start_date": clean_text(row.get("Project start date", "")),
                "project_end_date": clean_text(row.get("Project end date", "")),
                "current_status": clean_text(row.get("Current status", "")),
                "intended_beneficiaries": clean_text(row.get("Intended beneficiaries", "")),
                "reported_outputs": clean_text(row.get("Reported outputs or outcomes", "")),
                "indicator_definition": clean_text(row.get("Indicator definition", "")),
                "indicator_value": clean_text(row.get("Indicator value", "")),
                "indicator_unit": clean_text(row.get("Indicator unit", "")),
                "numerator": clean_text(row.get("Numerator", "")),
                "denominator": clean_text(row.get("Denominator", "")),
                "data_reference_year": clean_text(row.get("Data reference year", "")),
                "source_title": clean_text(row.get("Source title", "")),
                "publisher": clean_text(row.get("Publisher", "")),
                "source_publication_date": clean_text(row.get("Source publication date", "")),
                "source_url": clean_text(row.get("Source direct URL", "")),
                "source_page": clean_text(row.get("Source page/table/section", "")),
                "locator": clean_text(row.get("Evidence excerpt or source locator", "")),
                "verification_status": clean_text(row.get("Verification status", "")),
                "known_limitations": clean_text(row.get("Known limitations", "")),
                "does_not_establish": clean_text(row.get("What evidence does not establish", "")),
            }
            records.append(rec)
    return records

def classify_geo_precision(rec):
    gp = rec["geographic_precision"]
    if gp == "Town" and rec["town"]:
        return "town"
    elif gp == "Province" and rec["province"]:
        return "province"
    elif gp == "National":
        return "national"
    elif gp == "National; urban/peri-urban/rural category":
        return "national_category"
    else:
        return "unclassified"

def match_town_coords(town_name, province_name):
    """Match town name to known coordinates."""
    town_coords = {
        'Kinshasa': (-4.4419, 15.2663),
        'Goma': (-1.6742, 29.2285),
        'Lubumbashi': (-11.6639, 27.4794),
        'Bukavu': (-2.5167, 28.8667),
        'Kisangani': (0.5153, 25.1934),
    }
    town_lower = town_name.lower()
    for city, coords in town_coords.items():
        if city.lower() in town_lower:
            return coords
    return None, None

def main():
    evidence = load_evidence_register()
    print(f"Loaded {len(evidence)} evidence records")

    national = []
    national_excluded = []
    provinces = {}
    towns = []
    national_category = []
    unclassified = []

    for rec in evidence:
        gclass = classify_geo_precision(rec)
        if gclass == "town":
            lat, lon = match_town_coords(rec["town"], rec.get("province", ""))
            rec["lat"] = lat
            rec["lon"] = lon
            towns.append(rec)
        elif gclass == "province":
            prov = rec["province"]
            if prov not in provinces:
                provinces[prov] = []
            provinces[prov].append(rec)
        elif gclass == "national":
            if rec["indicator_value"]:
                national.append(rec)
            else:
                national_excluded.append(rec)
        elif gclass == "national_category":
            national_category.append(rec)
        else:
            unclassified.append(rec)

    print(f"National: {len(national)}")
    print(f"National excluded (empty value): {len(national_excluded)}")
    for r in national_excluded:
        print(f'  Excluded: {r["record_id"]} val={r["indicator_value"]!r}')
    print(f"Provinces: {len(provinces)} -> {list(provinces.keys())}")
    print(f"Towns: {len(towns)}")
    for t in towns:
        print(f"  Town: {t['town']} ({t['province']}): lat={t['lat']}, lon={t['lon']}")
    print(f"National category: {len(national_category)}")
    print(f"Unclassified: {len(unclassified)}")
    for r in unclassified:
        print(f'  Unclassified: {r["record_id"]} geo={r["geographic_precision"]!r} val={r["indicator_value"]!r}')

    with open(os.path.join(OUTPUT_DIR, "evidence_national.json"), "w", encoding="utf-8") as f:
        json.dump(national, f, indent=2, ensure_ascii=False)
    with open(os.path.join(OUTPUT_DIR, "evidence_provinces.json"), "w", encoding="utf-8") as f:
        json.dump(provinces, f, indent=2, ensure_ascii=False)
    with open(os.path.join(OUTPUT_DIR, "evidence_towns.json"), "w", encoding="utf-8") as f:
        json.dump(towns, f, indent=2, ensure_ascii=False)
    with open(os.path.join(OUTPUT_DIR, "evidence_national_category.json"), "w", encoding="utf-8") as f:
        json.dump(national_category, f, indent=2, ensure_ascii=False)
    with open(os.path.join(OUTPUT_DIR, "evidence_national_excluded.json"), "w", encoding="utf-8") as f:
        json.dump(national_excluded, f, indent=2, ensure_ascii=False)
    with open(os.path.join(OUTPUT_DIR, "evidence_unclassified.json"), "w", encoding="utf-8") as f:
        json.dump(unclassified, f, indent=2, ensure_ascii=False)

    all_topics = sorted(set(r["topic"] for r in evidence))
    with open(os.path.join(OUTPUT_DIR, "topics.json"), "w", encoding="utf-8") as f:
        json.dump(all_topics, f, indent=2, ensure_ascii=False)

    all_verifications = sorted(set(r["verification_status"] for r in evidence))
    with open(os.path.join(OUTPUT_DIR, "verification_statuses.json"), "w", encoding="utf-8") as f:
        json.dump(all_verifications, f, indent=2, ensure_ascii=False)

    print("\nSaved processed data to", OUTPUT_DIR)

if __name__ == "__main__":
    main()
