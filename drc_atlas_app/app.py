#!/usr/bin/env python3
"""DRC Digital Technology Atlas - Flask Backend"""
import json
import os
import csv
from flask import Flask, jsonify, render_template, request

app = Flask(__name__, template_folder="templates", static_folder="static")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

CARTO_API_KEY = os.environ.get("CARTO_BASEMAPS_API_KEY", "")


def load_json(filename):
    """Load JSON data from the data directory."""
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_evidence_csv():
    """Load and process the evidence register CSV for the frontend."""
    records = []
    csv_path = os.path.join(BASE_DIR, "..", "DRC_evidence_register.csv")
    if not os.path.exists(csv_path):
        return records
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rec = {
                "record_id": row.get("Record ID", "").strip(),
                "topic": row.get("Topic", "").strip(),
                "plain_language": row.get("Plain-language description", "").strip(),
                "country": row.get("Country", "").strip(),
                "province": row.get("Province", "").strip(),
                "territory": row.get("Territory", "").strip(),
                "town": row.get("Town or site", "").strip(),
                "geographic_precision": row.get("Geographic precision", "").strip(),
                "organization": row.get("Organization", "").strip(),
                "organization_role": row.get("Organization role", "").strip(),
                "amount": row.get("Amount", "").strip(),
                "currency": row.get("Currency", "").strip(),
                "fiscal_year": row.get("Fiscal year", "").strip(),
                "funding_status": row.get("Funding status", "").strip(),
                "project_start_date": row.get("Project start date", "").strip(),
                "project_end_date": row.get("Project end date", "").strip(),
                "current_status": row.get("Current status", "").strip(),
                "intended_beneficiaries": row.get("Intended beneficiaries", "").strip(),
                "reported_outputs": row.get("Reported outputs or outcomes", "").strip(),
                "indicator_definition": row.get("Indicator definition", "").strip(),
                "indicator_value": row.get("Indicator value", "").strip(),
                "indicator_unit": row.get("Indicator unit", "").strip(),
                "numerator": row.get("Numerator", "").strip(),
                "denominator": row.get("Denominator", "").strip(),
                "data_reference_year": row.get("Data reference year", "").strip(),
                "source_title": row.get("Source title", "").strip(),
                "publisher": row.get("Publisher", "").strip(),
                "source_publication_date": row.get("Source publication date", "").strip(),
                "source_url": row.get("Source direct URL", "").strip(),
                "source_page": row.get("Source page/table/section", "").strip(),
                "locator": row.get("Evidence excerpt or source locator", "").strip(),
                "verification_status": row.get("Verification status", "").strip(),
                "known_limitations": row.get("Known limitations", "").strip(),
                "does_not_establish": row.get("What evidence does not establish", "").strip(),
            }
            records.append(rec)
    return records


@app.route("/")
def index():
    """Serve the main atlas page."""
    return render_template("index.html", carto_api_key=CARTO_API_KEY)


@app.route("/methodology")
def methodology():
    """Serve the methodology page."""
    return render_template("methodology.html")


@app.route("/gaps")
def gaps():
    """Serve the data gaps page."""
    return render_template("gaps.html")


@app.route("/api/national")
def api_national():
    """Return all national-level indicators."""
    data = load_json("evidence_national.json")
    return jsonify(data)


@app.route("/api/provinces")
def api_provinces():
    """Return all province-level data."""
    data = load_json("evidence_provinces.json")
    return jsonify(data)


@app.route("/api/towns")
def api_towns():
    """Return all town-sited project data."""
    data = load_json("evidence_towns.json")
    return jsonify(data)


@app.route("/api/topics")
def api_topics():
    """Return available topic categories."""
    data = load_json("topics.json")
    return jsonify(data)


@app.route("/api/verifications")
def api_verifications():
    """Return available verification statuses."""
    data = load_json("verification_statuses.json")
    return jsonify(data)


@app.route("/api/provinces_geojson")
def api_provinces_geojson():
    """Return province boundary GeoJSON."""
    path = os.path.join(DATA_DIR, "drc_provinces.geojson")
    if not os.path.exists(path):
        return jsonify({"error": "Province boundaries not found"}), 404
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return jsonify(data)


@app.route("/api/cities")
def api_cities():
    """Return city gazetteer data (geographic reference points only)."""
    path = os.path.join(DATA_DIR, "drc_cities_from_dbf.json")
    if not os.path.exists(path):
        return jsonify({"error": "Cities data not found"}), 404
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return jsonify(data)


@app.route("/api/evidence/all")
def api_evidence_all():
    """Return all evidence register records."""
    records = load_evidence_csv()
    return jsonify(records)


@app.route("/api/evidence/province/<prov_name>")
def api_evidence_province(prov_name):
    """Return evidence records for a specific province."""
    records = load_evidence_csv()
    filtered = [r for r in records if r.get("province", "").lower() == prov_name.lower()]
    return jsonify(filtered)


@app.route("/api/evidence/town/<town_name>")
def api_evidence_town(town_name):
    """Return evidence records for a specific town."""
    records = load_evidence_csv()
    filtered = [r for r in records if r.get("town", "").lower() == town_name.lower()]
    return jsonify(filtered)


@app.route("/api/city/<city_name>")
def api_evidence_city(city_name):
    """Return evidence records for a specific city (town-sited projects only)."""
    records = load_evidence_csv()
    # Match exact town name or partial match
    filtered = [r for r in records if r.get("town", "").lower() == city_name.lower()]
    return jsonify(filtered)


@app.route("/api/source/<source_id>")
def api_source(source_id):
    """Return source information for a specific record ID."""
    records = load_evidence_csv()
    for r in records:
        if r.get("record_id", "").lower() == source_id.lower():
            return jsonify(r)
    return jsonify({"error": "Record not found"}), 404


if __name__ == "__main__":
    print("Starting DRC Digital Technology Atlas backend...")
    print(f"Data directory: {DATA_DIR}")
    app.run(debug=True, host="127.0.0.1", port=5000)
