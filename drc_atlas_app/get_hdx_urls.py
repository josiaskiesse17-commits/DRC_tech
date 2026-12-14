#!/usr/bin/env python3
"""Get actual download URLs from HDX API."""
import urllib.request
import json
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

# Get HDX package metadata
url = "https://data.humdata.org/api/3/action/package_show?id=geoboundaries-admin-boundaries-for-democratic-republic-of-the-congo"
try:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
        data = json.loads(r.read().decode("utf-8"))
    
    resources = data.get("result", {}).get("resources", [])
    print(f"Found {len(resources)} resources:")
    for r in resources:
        name = r.get("name", "N/A")
        fmt = r.get("format", "N/A")
        url_val = r.get("url", "N/A")
        print(f"  - {name} ({fmt}): {url_val}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Get cities package metadata
url2 = "https://data.humdata.org/api/3/action/package_show?id=cod-ab-cod"
try:
    req = urllib.request.Request(url2, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
        data2 = json.loads(r.read().decode("utf-8"))
    
    resources2 = data2.get("result", {}).get("resources", [])
    print(f"\nCOD-AB package: Found {len(resources2)} resources:")
    for r in resources2:
        name = r.get("name", "N/A")
        fmt = r.get("format", "N/A")
        url_val = r.get("url", "N/A")
        print(f"  - {name} ({fmt}): {url_val}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")