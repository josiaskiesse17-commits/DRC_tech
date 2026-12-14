# DRC Digital Technology Atlas

An interactive web application for exploring verified data on digital technology infrastructure, access, affordability, and investment in the Democratic Republic of the Congo (DRC).

## Application Structure

```
drc_atlas_app/
├── app.py                      # Flask backend with API endpoints
├── generate_data.py            # Script to process CSVs into JSON
├── download_geo.py             # Script to download geographic data
├── read_dbf2.py                # Script to extract city data from DBF
├── static/
│   ├── css/
│   │   └── style.css           # Application styles
│   └── js/
│       └── app.js              # Frontend JavaScript (Leaflet map, filters, detail panels)
├── templates/
│   ├── index.html              # Main atlas page
│   ├── methodology.html        & Methodology & data sources page
│   └── gaps.html               & Data gaps & limitations page
└── data/
    ├── evidence_national.json      # 39 national-level indicators
    ├── evidence_provinces.json     # 6 provinces with indicator data
    ├── evidence_towns.json         # 2 town-sited projects (Kinshasa, Goma)
    ├── evidence_national_category.json  # 3 national-category records
    ├── topics.json               # Topic filter options
    ├── verification_statuses.json  # Verification status filter options
    ├── drc_provinces.geojson       # 26 province boundaries (HDX/geoBoundaries)
    ├── drc_cities_from_dbf.json    # 179 cities with coordinates (HDX/OCHA 2018)
    └── drc_cities.zip              # Original HDX cities SHP archive
```

## How to Run

### Prerequisites

- Python 3.7+
- Flask (`pip install flask`)

### Steps

1. **Navigate to the application directory:**
   ```bash
   cd C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app
   ```

2. **Start the Flask application:**
   ```bash
   python app.py
   ```
   (On some systems, use `python3 app.py` instead.)

3. **Open your browser to:**
   ```
   http://127.0.0.1:5000
   ```

4. **Explore the atlas:**
   - Click on provinces in the left panel or on the map to view province-level indicators
   - Click on town markers (red "T" icons) on the map to view town-sited project details
   - Use the topic, verification status, and geographic level filters
   - Visit the Methodology and Data Gaps pages for source information

## Data Sources

| Dataset | Source | Date/Version | License | Use |
|---------|--------|--------------|---------|-----|
| Evidence register | ARPTC, ITU, World Bank, GSMA, UN DESA, WIPO, Portulans, World Bank DE4A, GSMA, BCC, SNET, ACP, MRHE, World Bank, GSMA, ARPTC, World Bank, ITU, ARPTC, World Bank, ITU, ARPTC, World Bank | 2020-2026 | Various (see source citations) | All indicator data |
| DRC Province Boundaries (ADM1) | geoBoundaries / HDX | 2017-2019 | ODC-ODbL | Province polygons on map |
| DRC Major Cities | HDX / OCHA Field Information Services Section | 2018-09-06 | Public Domain / CC0 | City reference points |
| CARTO basemap tiles (Voyager) | CARTO / basemaps.cartocdn.com | Live | Requires free API key | Basemap |
| Leaflet.js | Leaflet contributors | 1.9.4 | BSD 2-Clause | Map library |

## Data Coverage

| Geographic Level | Records | Coverage |
|-----------------|---------|----------|
| National | 39 indicators | Whole DRC |
| Province | 6 provinces (6 indicators) | Kinshasa, Haut-Katanga, Nord-Kivu, Lualaba, Tshuapa, Bas-Uele |
| Town / Site | 2 projects | Kinshasa (Silikin Village), Goma (Tap and Pay) |
| National; urban/peri-urban/rural | 3 indicators | National with area categories |

**Important:** No town-level indicator data (mobile penetration, internet use, etc.) exists in the sources searched. Town markers show only project locations with verified source-verified coordinates. Other cities in the gazetteer are geographic reference points only — no technology data is available for them.

## Key Evidence Limitations

1. **Province population denominators:** ARPTC provincial population figures sum to 98,370,000, differing from the national BCC estimate of 112,232,330. Source of provincial population not cited.
2. **Tableau 1 vs Tableau 3 discrepancy:** ARPTC T4-2025 national total subscriptions differ between Tableau 1 (73,928,980) and Tableau 3 provincial sum (74,079,901).
3. **Fixed broadband data unavailable:** ARPTC S2-2023 internet observatory is inaccessible (HTTP 404).
4. **RDC-Pass active use unverified:** Launched June 2026 but no verified enrollment, transaction, or integration count.
5. **FDSU disbursement unverified:** 40 pilot site subsidy agreements signed August 2026 ($4.18M), but no confirmation sites built, operating, or money disbursed.

## External Dependencies (Runtime)

- Leaflet.js 1.9.4 (unpkg.com)
- CARTO basemap tiles (basemaps.cartocdn.com) — requires free API key
- Province boundary GeoJSON (served locally from `data/drc_provinces.geojson`)

The atlas requires internet access for Leaflet.js and CARTO basemap tiles. Province boundaries are served locally.

## Reproduction

To regenerate the data JSON files from the source CSVs:

```bash
python process_data.py
```

To download/update geographic data:

```bash
python download_geo.py
python read_dbf2.py
```

## File List

- `app.py` — Flask backend
- `process_data.py` — CSV to JSON processor
- `download_geo.py` — Geographic data downloader
- `read_dbf2.py` — DBF reader for city data
- `static/css/style.css` — Stylesheet
- `static/js/app.js` — Frontend application logic
- `templates/index.html` — Main atlas page
- `templates/methodology.html` — Methodology page
- `templates/gaps.html` — Data gaps page
- `data/` — All data files (JSON, GeoJSON)
