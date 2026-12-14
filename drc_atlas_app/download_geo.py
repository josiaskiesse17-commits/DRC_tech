#!/usr/bin/env python3
"""Download DRC geographic data from GitHub and HDX."""
import urllib.request
import json
import os
import ssl

BASE_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app/data"

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def download(url, output_name):
    """Download a file and save it."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120, context=ctx) as r:
            raw = r.read()
        print(f"  Downloaded {output_name}: {len(raw)} bytes")
        data = json.loads(raw.decode("utf-8"))
        print(f"  Features: {len(data.get('features', []))}")
        if data.get('features'):
            props = data['features'][0].get('properties', {})
            print(f"  First feature props: {list(props.keys())[:10]}")
            print(f"  First feature name: {props.get('shapename', props.get('name', 'N/A'))}")
        out_path = os.path.join(BASE_DIR, output_name)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print(f"  Saved to {out_path}")
        return data
    except Exception as e:
        print(f"  Error downloading {output_name}: {type(e).__name__}: {e}")
        return None

# Download province boundaries (simplified ADM1)
print("=== Downloading DRC Province Boundaries (ADM1) ===")
download(
    "https://github.com/wmgeolab/geoBoundaries/raw/9469f09/releaseData/gbOpen/COD/ADM1/geoBoundaries-COD-ADM1_simplified.geojson",
    "drc_provinces.geojson"
)

# Download DRC major cities from HDX
print("\n=== Downloading DRC Major Cities ===")
try:
    req = urllib.request.Request(
        "https://data.humdata.org/gis/pre_cc117fe9_9440_4958_a087_83584384f052/COD_CITIES_20180906H.geojson",
        headers={"User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(req, timeout=120, context=ctx) as r:
        raw = r.read()
    print(f"  Downloaded cities: {len(raw)} bytes")
    data = json.loads(raw.decode("utf-8"))
    print(f"  Features: {len(data.get('features', []))}")
    if data.get('features'):
        print(f"  First feature props: {list(data['features'][0].get('properties', {}).keys())[:10]}")
    out_path = os.path.join(BASE_DIR, "drc_cities.geojson")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"  Saved to {out_path}")
except Exception as e:
    print(f"  Error downloading cities: {type(e).__name__}: {e}")