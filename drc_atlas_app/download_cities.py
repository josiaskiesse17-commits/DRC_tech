#!/usr/bin/env python3
"""Download DRC cities SHP from HDX and inspect contents."""
import urllib.request
import zipfile
import os
import ssl

BASE_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app/data"
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

# Download HDX cities SHP zip
url = "https://data.humdata.org/dataset/cc48a305-0a4d-4bd2-a603-1f866c45e3fa/resource/cc117fe9-9440-4958-a087-83584384f052/download/cod_cities_20180906h.zip"
zip_path = os.path.join(BASE_DIR, "drc_cities.zip")

try:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120, context=ctx) as r:
        raw = r.read()
    print(f"Downloaded cities zip: {len(raw)} bytes")
    with open(zip_path, "wb") as f:
        f.write(raw)
    print(f"Saved to {zip_path}")
except Exception as e:
    print(f"Error downloading cities zip: {type(e).__name__}: {e}")

# Try to inspect zip contents
try:
    with zipfile.ZipFile(zip_path, 'r') as z:
        print(f"\nZip contents ({len(z.namelist())} files):")
        for name in z.namelist():
            print(f"  {name} ({z.getinfo(name).file_size} bytes)")
except Exception as e:
    print(f"Error reading zip: {type(e).__name__}: {e}")