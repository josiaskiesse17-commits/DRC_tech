#!/usr/bin/env python3
"""Read DRC cities DBF and extract city records with coordinates."""
import os
import struct
import json

BASE_DIR = r"C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app/data"
DBF_PATH = os.path.join(BASE_DIR, "COD_CITIES_20180906H.dbf")


def read_dbf_records(dbf_path, max_records=None):
    """Read DBF file and extract city records."""
    cities = []

    with open(dbf_path, "rb") as f:
        # Read header
        header = f.read(32)
        num_records = struct.unpack("<I", header[4:8])[0]
        header_size = struct.unpack("<H", header[8:10])[0]
        record_size = struct.unpack("<H", header[10:12])[0]

        print(f"DBF: {num_records} records, header_size={header_size}, record_size={record_size}")

        # Read field descriptors
        fields = []
        pos = 32
        while True:
            field_desc = f.read(32)
            if field_desc[0] == 0x0D:
                break
            field_name = field_desc[:11].decode("ascii").strip("\x00")
            field_type = field_desc[11:12].decode("ascii")
            field_len = field_desc[16:17][0]
            fields.append((field_name, field_type, field_len))
            pos += 32

        # Skip to record area
        f.seek(header_size)

        count = 0
        for i in range(num_records):
            if max_records and count >= max_records:
                break
            record = f.read(record_size)
            if len(record) < record_size:
                break

            deletion_flag = record[0:1]
            if deletion_flag == b"*":
                continue

            # Parse fields
            rec = {}
            pos = 1
            for name, ftype, flen in fields:
                field_data = record[pos:pos+flen].decode("latin-1", errors="replace").strip()
                rec[name] = field_data
                pos += flen

            # Try to get coordinates
            try:
                lat = float(rec.get("latitude", "").strip() or 0)
                lon = float(rec.get("longitude", "").strip() or 0)
            except (ValueError, TypeError):
                continue

            # Only include records with valid coordinates
            if lat != 0 and lon != 0:
                cities.append({
                    "name": rec.get("name", "").strip(),
                    "latitude": lat,
                    "longitude": lon,
                    "adm1": rec.get("ADM1_FR", "").strip(),
                    "adm2": rec.get("ADM2_FR", "").strip(),
                    "population_estimate": rec.get("estimate20", "").strip(),
                    "source": "HDX DRC Cities 20180906H",
                    "source_date": "2018-09-06",
                    "license": "Public Domain / CC0",
                    "geographic_precision": "town",
                })
                count += 1

    return cities


if __name__ == "__main__":
    cities = read_dbf_records(DBF_PATH)
    print(f"\nExtracted {len(cities)} cities with coordinates")

    # Show first 20
    for c in cities[:20]:
        print(f"  {c['name']}: {c['latitude']:.4f}, {c['longitude']:.4f} ({c['adm1']}, {c['adm2']})")

    # Save to JSON
    out_path = os.path.join(BASE_DIR, "drc_cities_from_dbf.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=2, ensure_ascii=False)
    print(f"\nSaved {len(cities)} cities to {out_path}")