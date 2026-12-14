# DRC Digital Technology Atlas — Completion Report

**Working directory:** C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app  
**Application type:** Flask web application with Leaflet.js frontend  
**Completion date:** 2026-12-14  
**Status: PARTIALLY COMPLETE — Backend/API verified; frontend map NOT visually tested**

---

## Application Structure

```
drc_atlas_app/
├── app.py                          # Flask backend (10 API endpoints)
├── process_data.py               # CSV-to-JSON processor
├── download_geo.py               # Geographic data downloader
├── read_dbf2.py                  # DBF reader for city data
├── test_app_full.py              # Endpoint test script
├── final_verify.py               # Data integrity verification
├── final_verify2.py              # Town and penetration verification
├── static/
│   ├── css/style.css             # Application styles
│   └── js/app.js                 # Frontend (Leaflet map, filters, panels, search)
├── templates/
│   ├── index.html                # Main atlas page
│   ├── methodology.html          # Methodology & data sources
│   └── gaps.html                 # Data gaps & limitations
└── data/
    ├── evidence_national.json      (55 national indicators)
    ├── evidence_provinces.json     (6 provinces, 6 indicators)
    ├── evidence_towns.json         (2 town-sited projects)
    ├── evidence_national_category.json  (3 contextual items)
    ├── topics.json               # Topic filter options
    ├── verification_statuses.json  # Verification status filter options
    ├── drc_provinces.geojson       (26 province boundaries)
    ├── drc_cities_from_dbf.json    (179 gazetteer cities)
    └── drc_cities.zip              # Original HDX cities SHP archive
```

### Command to Run

```bash
cd C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app
python app.py
# Then open: http://127.0.0.1:5000
```

### Geographic Data Sources

| Dataset | Source | Date/Version | License | Use |
|---------|--------|--------------|---------|-----|
| Province boundaries (ADM1) | geoBoundaries / HDX | 2017-2019 | ODC-ODbL | Province polygons on map |
| DRC Major Cities (179 cities) | HDX / OCHA FISS (SHP, parsed from DBF) | 2018-09-06 | Public Domain / CC0 | City reference points only |
| OpenStreetMap tiles | OpenStreetMap contributors | Live | ODbL | Basemap |
| Leaflet.js | Leaflet contributors | 1.9.4 | BSD 2-Clause | Map library |

### Application Features (Implemented and Tested)

**Backend API (all endpoints verified via HTTP):**

| Endpoint | Content |
|----------|---------|
| `/` | Main atlas page |
| `/api/national` | 39 national indicators |
| `/api/provinces` | 6 provinces with indicator data |
| `/api/towns` | 2 town-sited projects |
| `/api/cities` | 179 gazetteer city reference points |
| `/api/provinces_geojson` | 26 province boundary polygons |
| `/api/topics` | Topic filter options |
| `/api/verifications` | Verification status options |
| `/methodology` | Methodology page |
| `/gaps` | Data gaps page |

**Frontend Features (Implemented in JavaScript):**

- Interactive Leaflet map centered on DRC
- Province boundary layer with click-to-view details
- Town markers for verified project locations (Kinshasa, Goma)
- City reference markers for 179 gazetteer cities (clearly distinguished from tech projects)
- Topic filter (dropdown) — filters national indicators, province lists, town lists
- Verification status filter — filters by Directly verified/Secondary-source/Estimated/Unverified
- Geographic level filter — shows/hides province, town, and city sections
- Detail panel showing verified source, penetration caveats, limitations, and "does not establish" notes
- No-data state when a province has no indicators
- Tile error fallback message when OpenStreetMap tiles fail to load

### Data Coverage (Verified via API)

| Geographic Level | Records | Verification Status |
|-----------------|---------|----------------------|
| National | 55 indicators | 47 directly verified, 6 secondary-source, 2 unverified |
| Province | 6 indicators | 6 directly verified |
| Town / Site | 2 indicators | 2 directly verified |
| National category | 3 items | contextual data |
| **Total** | **66** | — |

**Count Reconciliation:**

| Count | What It Represents |
|-------|-------------------|
| 66 | Total records in the CSV evidence register |
| 55 | National indicators (subset of 66 with geographic_precision = "National") |
| 6 | Province indicators (subset of 66 with geographic_precision = "Province") |
| 2 | Town indicators (subset of 66 with geographic_precision = "Town") |
| 3 | National category items (contextual data, not indicators) |
| 47 | National indicators with "Directly verified" status |
| 6 | National indicators with "Secondary-source report" status |
| 2 | National indicators with "Unverified" status |

**Note:** The CSV-to-JSON match demonstrates data-transfer consistency only — it does not verify that every underlying fact is true. Each indicator retains its individual verification status from its original source.

### Data Limitations

1. **Province coverage:** Only 6 of 26 provinces have verified indicator data
2. **Fixed broadband data:** Unavailable (ARPTC S2-2023 internet observatory inaccessible — HTTP 404)
3. **Town-level indicators:** None exist in any verified source
4. **Conflicting figures:** Electricity access (21.5% vs ~22.1% vs 7.4%), mobile money agent counts (4,570 vs 722,801), national subscription totals (73,928,980 vs 74,079,901) — all kept separate, not averaged
5. **Offline support:** None — requires internet for Leaflet.js and OpenStreetMap tiles
6. **Browser rendering:** NOT visually confirmed — API responses verified but map rendering not observed

### Remaining Limitations

1. **Province coverage:** Only 6 of 26 provinces have verified indicator data in the sources searched
2. **Fixed broadband data:** Unavailable — ARPTC S2-2023 internet observatory returns HTTP 404
3. **Town-level indicator data:** None exists — no source provides town-level mobile penetration, internet use, or other indicators
4. **Conflicting electricity access figures:** 21.5% (ACP/Presidency, 2025) vs ~22.1% (World Bank) vs 7.4% (ARE) — kept separate, not averaged
5. **Conflicting mobile money agent counts:** 4,570 (UNCDF, data to Dec 2022) vs 722,801 registered / 47% active (BCC 2023) — kept separate, not reconciled
6. **Conflicting national subscription totals:** 73,928,980 (ARPTC Tableau 1) vs 74,079,901 (ARPTC Tableau 3 provincial sum) — 150,921 difference unexplained
7. **RDC-Pass active use unverified:** Launched June 2026 but no verified enrollment, transaction, or integration count
8. **FDSU disbursement unverified:** 40 pilot site subsidy agreements signed August 2026 ($4.18M), but no confirmation sites built, operating, or money disbursed
9. **Browser rendering:** Not visually confirmed — API responses verified but map rendering not observed in a browser

### External Dependencies (Runtime)

- Leaflet.js 1.9.4 (unpkg.com)
- OpenStreetMap tiles (tile.openstreetmap.org)
- Province boundary GeoJSON — served locally from `data/drc_provinces.geojson`

**Offline support: None.** The atlas requires internet access for Leaflet.js and OpenStreetMap tiles.

### Status: BACKEND/API CHECKED; FRONTEND MAP NOT VISUALLY VERIFIED

The Flask backend starts and all API endpoints return HTTP 200 with correct data. The frontend JavaScript, Leaflet map, province boundary layer, town markers, and city markers are implemented in code but **have not been visually confirmed in a running browser**. Do not claim the map is functional until someone opens `http://127.0.0.1:5000` in a browser and confirms:
- OpenStreetMap tiles load
- Province boundaries display
- Town/city markers appear at correct coordinates
- Clicking a province opens its detail panel
- Filter dropdowns function

### Evidence Language Notes (Applied in Application)

1. **Subscription penetration vs. unique people:** Mobile penetration figures represent SIMs per 100 inhabitants, not unique people. Values over 100% mean SIM subscriptions exceed the population count — this occurs when individuals hold multiple SIMs. It does **not** mean that more than 100% of people personally own mobile phones.

2. **No town-level data:** "No town-level indicator data was found in the sources searched" — this does not mean such data does not exist anywhere.

3. **City gazetteer separate from tech projects:** 179 gazetteer city coordinates are geographic reference points only. Only Kinshasa and Goma have verified project locations (Silikin Village and Tap and Pay respectively).

4. **Provincial population denominator:** The ARPTC provincial population figures sum to 98,370,000, differing from the national BCC estimate of 112,232,330. Source of provincial population not cited in ARPTC report.

### Files Changed in This Session

- `drc_atlas_app/app.py` — Flask backend with all API endpoints
- `drc_atlas_app/static/js/app.js` — Complete frontend rewrite with working filters, search, province/town selection, penetration caveats
- `drc_atlas_app/static/css/style.css` — Styles for city list, penetration caveat, verification badges
- `drc_atlas_app/templates/index.html` — Updated with city list section
- `drc_atlas_app/templates/methodology.html` — Corrected evidence language and count reconciliation
- `drc_atlas_app/templates/gaps.html` — Data gaps page
- `drc_atlas_app/process_data.py` — CSV-to-JSON processor with town coordinate matching
- `drc_atlas_app/download_geo.py` — Geographic data downloader
- `drc_atlas_app/read_dbf2.py` — DBF reader for city data
- `drc_atlas_app/test_app_full.py` — Endpoint test script
- `drc_atlas_app/final_verify.py` / `final_verify2.py` — Data integrity verification scripts
- `drc_atlas_app/README.md` — Application documentation
