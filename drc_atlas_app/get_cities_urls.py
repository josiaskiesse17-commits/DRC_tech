#!/usr/bin/env python3
"""Get HDX cities package metadata and download."""
import urllib.request
import json
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

# Try to find the cities dataset
for package_id in ["democratic-republic-of-the-congo-major-cities", "cod-cities", "cod-cities-20180906h"]:
    url = f"https://data.humdata.org/api/3/action/package_show?id={package_id}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
            data = json.loads(r.read().decode("utf-8"))
        resources = data.get("result", {}).get("resources", [])
        print(f"Package '{package_id}': Found {len(resources)} resources")
        for r in resources:
            print(f"  - {r.get('name', 'N/A')} ({r.get('format', 'N/A')}): {r.get('url', 'N/A')}")
    except Exception as e:
        print(f"Package '{package_id}': Error - {type(e).__name__}: {e}")