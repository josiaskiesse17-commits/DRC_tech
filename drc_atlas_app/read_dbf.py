#!/usr/bin/env python3
"""Extract and read DRC cities SHP data."""
import zipfile
import os
import struct

BASE_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app/data"
ZIP_PATH = os.path.join(BASE_DIR, "drc_cities.zip")

# Extract all files
with zipfile.ZipFile(ZIP_PATH, 'r') as z:
    z.extractall(BASE_DIR)

print("Extracted files:")
for f in os.listdir(BASE_DIR):
    if f.startswith("COD_CITIES"):
        print(f"  {f} ({os.path.getsize(os.path.join(BASE_DIR, f))} bytes)")

# Try to read the .dbf file (dBASE format)
dbf_path = os.path.join(BASE_DIR, "COD_CITIES_20180906H.dbf")
try:
    with open(dbf_path, "rb") as f:
        # Read dBASE header
        header = f.read(32)
        num_records = struct.unpack("<I", header[4:8])[0]
        header_size = struct.unpack("<H", header[8:10])[0]
        record_size = struct.unpack("<H", header[10:12])[0]
        print(f"\nDBF header: {num_records} records, header_size={header_size}, record_size={record_size}")
        
        # Read field descriptors
        fields = []
        pos = 32
        while True:
            field_desc = f.read(32)
            if field_desc[0] == 0x0D:  # End of field descriptors
                break
            field_name = field_desc[:11].decode("ascii").strip("\x00")
            field_type = field_desc[11:12].decode("ascii")
            field_len = field_desc[16:17][0]
            fields.append((field_name, field_type, field_len))
            pos += 32
        
        print(f"Fields ({len(fields)}):")
        for name, ftype, flen in fields:
            print(f"  {name}: {ftype} (len={flen})")
        
        # Skip header and read first few records
        f.seek(header_size)
        for i in range(min(5, num_records)):
            record = f.read(record_size)
            if len(record) < record_size:
                break
            deletion_flag = record[0:1]
            if deletion_flag == b"*":
                continue
            # Parse fields
            rec_values = {}
            pos = 1
            for name, ftype, flen in fields:
                field_data = record[pos:pos+flen].decode("ascii", errors="replace").strip()
                rec_values[name] = field_data
                pos += flen
            print(f"  Record {i}: {rec_values}")
except Exception as e:
    print(f"Error reading DBF: {type(e).__name__}: {e}")