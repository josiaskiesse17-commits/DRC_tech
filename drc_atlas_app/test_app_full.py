#!/usr/bin/env python3
"""Comprehensive test of the Flask app - starts app, tests endpoints, shuts down."""
import subprocess
import sys
import time
import urllib.request
import json

proc = None
try:
    proc = subprocess.Popen([sys.executable, 'app.py'],
                          cwd='C:/Users/pc/Documents/LAU/DRC_tech/drc_atlas_app',
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    time.sleep(5)
    
    base = 'http://127.0.0.1:5000'
    tests = [
        ('/', 'Main page'),
        ('/api/national', 'National API'),
        ('/api/provinces', 'Province API'),
        ('/api/towns', 'Towns API'),
        ('/api/cities', 'Cities API'),
        ('/api/provinces_geojson', 'Province GeoJSON API'),
        ('/api/topics', 'Topics API'),
        ('/api/verifications', 'Verifications API'),
        ('/methodology', 'Methodology page'),
        ('/gaps', 'Gaps page'),
    ]
    
    all_pass = True
    for path, name in tests:
        try:
            r = urllib.request.urlopen(f'{base}{path}', timeout=10)
            body = r.read()
            print(f'OK: {name} -> {r.status} ({len(body)} bytes)')
        except Exception as e:
            print(f'FAIL: {name} -> {type(e).__name__}: {e}')
            all_pass = False
    
    # Test province-specific endpoint
    try:
        r = urllib.request.urlopen(f'{base}/api/evidence/province/Kinshasa', timeout=10)
        body = r.read()
        data = json.loads(body)
        print(f'OK: Province/Kinshasa API -> {r.status} ({len(data)} records)')
    except Exception as e:
        print(f'FAIL: Province/Kinshasa API -> {type(e).__name__}: {e}')
        all_pass = False
    
    # Test town-specific endpoint
    try:
        r = urllib.request.urlopen(f'{base}/api/evidence/town/Goma', timeout=10)
        body = r.read()
        data = json.loads(body)
        print(f'OK: Evidence/town/Goma API -> {r.status} ({len(data)} records)')
    except Exception as e:
        print(f'FAIL: Evidence/town/Goma API -> {type(e).__name__}: {e}')
        all_pass = False
    
    print(f'\nAll tests passed: {all_pass}')
finally:
    if proc:
        proc.terminate()
        proc.wait()
