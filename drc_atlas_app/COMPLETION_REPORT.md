# DRC Digital Technology Atlas — Completion Report

**Working directory:** C:\Users\pc\Documents\LAU\DRC_tech/drc_atlas_app  
**Application type:** Flask web application with Leaflet.js frontend  
**Completion date:** 2026-12-14  
**Status: PARTIALLY COMPLETE — Backend/API verified; frontend map NOT visually verified; basemap unresolved**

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
    ├── evidence_national.json      (39 national indicators)
    ├── evidence_national_excluded.json  (5 national records with empty indicator value — excluded, preserved)
    ├── evidence_provinces.json     (6 provinces, 6 indicators)
    ├── evidence_towns.json         (2 town-sited projects)
    ├── evidence_national_category.json  (3 contextual items)
    ├── evidence_unclassified.json  (11 records with missing province/town fields — preserved)
    ├── topics.json               # Topic filter options
    ├── verification_statuses.json  # Verification status filter options
    ├── drc_provinces.geojson       (26 province boundaries)
    ├── drc_cities_from_dbf.json    (179 gazetteer cities)
    └── drc_cities.zip              # Original HDX cities SHP archive
```

### Command to Run

```bash
cd C:\Users\pc\Documents\LAU/DRC_tech/drc_atlas_app
set CARTO_BASEMAPS_API_KEY=your_free_cartobasemaps_key
python app.py
# Then open: http://127.0.0.1:5000
```

Get a free CARTO Basemaps API key at https://carto.com/basemaps/apikey/ (no account required, email delivery). The key must be set as an environment variable before starting the app; it is **not** stored in source control.

### Geographic Data Sources

| Dataset | Source | Date/Version | License | Use |
|---------|--------|--------------|---------|-----|
| Province boundaries (ADM1) | geoBoundaries / HDX | 2017-2019 | ODC-ODbL | Province polygons on map |
| DRC Major Cities (179 cities) | HDX / OCHA FISS (SHP, parsed from DBF) | 2018-09-06 | Public Domain / CC0 | City reference points only |
| CARTO basemap tiles (Voyager) | CARTO / basemaps.cartocdn.com | Live | Requires free API key | Basemap |
| Leaflet.js | Leaflet contributors | 1.9.4 | BSD 2-Clause | Map library |

**Basemap setup:** A free CARTO Basemaps API key is required. Request at https://carto.com/basemaps/apikey/ (no account needed). Set as `CARTO_BASEMAPS_API_KEY` environment variable. Attribution: "© OpenStreetMap contributors, © CARTO" is displayed on the map per CARTO Basemaps Terms Section 13.

**Previous basemap:** OpenStreetMap tiles (tile.openstreetmap.org) were previously observed blocked by OSM tile usage policy and have been removed. They are not used anywhere in the application.

### Application Features (Implemented)

**Backend API (verified via HTTP — all endpoints return HTTP 200):**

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

**Frontend Features (implemented in JavaScript, NOT visually browser-tested):**

- Interactive Leaflet map centered on DRC
- Province boundary layer with click-to-view details
- Town markers for verified project locations (Kinshasa, Goma)
- City reference markers for 179 gazetteer cities (clearly distinguished from tech projects)
- Topic filter (dropdown) — filters national indicators, province lists, town lists
- Verification status filter — filters by Directly verified/Secondary-source/Estimated/Unverified
- Geographic level filter — shows/hides province, town, and city sections
- Detail panel showing verified source, penetration caveats, limitations, and "does not establish" notes
- No-data state when a province has no indicators
- Basemap error fallback when CARTO tiles cannot load (no API key configured)

### Data Coverage (Verified via API)

| Geographic Level | Records | Verification Status |
|-----------------|---------|----------------------|
| National | 39 indicators | 34 directly verified, 3 secondary-source, 2 unverified |
| Province | 6 indicators | 6 directly verified |
| Town / Site | 2 indicators | 2 directly verified |
| National category | 3 items | contextual data |
| **Total** | **66** | — |

**Count Reconciliation:**

| Count | What It Represents |
|-------|-------------------|
| 66 | Total records in the CSV evidence register |
| 39 | National indicators (records with geographic_precision = "National" and non-empty indicator value) |
| 5 | National records excluded (empty indicator value): DRC-EV-201, DRC-EV-404, DRC-EV-602, DRC-EV-801, DRC-EV-802 — preserved in `evidence_national_excluded.json` |
| 6 | Province indicators (records with geographic_precision = "Province" and non-empty province field) |
| 3 | Province records excluded (empty province field): DRC-EV-020, DRC-EV-121, DRC-EV-703 — preserved in `evidence_unclassified.json` |
| 2 | Town indicators (records with geographic_precision = "Town" and non-empty town field) |
| 8 | Town records excluded (empty town field): DRC-EV-203, DRC-EV-301, DRC-EV-402, DRC-EV-403, DRC-EV-501, DRC-EV-504, DRC-EV-601, DRC-EV-603 — preserved in `evidence_unclassified.json` |
| 3 | National category items (geographic_precision = "National; urban/peri-urban/rural category") |
| 34 | National indicators with "Directly verified" status |
| 3 | National indicators with "Secondary-source report" status |
| 2 | National indicators with "Unverified" status |

**Record traceability:** All 66 CSV records are accounted for across five output files: `evidence_national.json` (39), `evidence_national_excluded.json` (5), `evidence_provinces.json` (6), `evidence_towns.json` (2), `evidence_national_category.json` (3), `evidence_unclassified.json` (11). No records are silently dropped.

**Note:** The CSV-to-JSON match demonstrates data-transfer consistency only — it does not verify that every underlying fact is true. Each indicator retains its individual verification status from its original source.

### Data Limitations

1. **Province coverage:** Only 6 of 26 provinces have verified indicator data
2. **Fixed broadband data:** Unavailable (ARPTC S2-2023 internet observatory inaccessible — HTTP 404)
3. **Town-level indicators:** No town-level indicator data was found in the sources searched — no source provides town-level mobile penetration, internet use, or other indicators.
4. **Conflicting figures:** Electricity access (21.5% vs ~22.1% vs 7.4%), mobile money agent counts (4,570 vs 722,801), national subscription totals (73,928,980 vs 74,079,901) — all kept separate, not averaged
5. **Offline support:** None — requires internet for Leaflet.js and CARTO basemap tiles
6. **CARTO API key required:** Basemap will not load without a free CARTO Basemaps API key set as `CARTO_BASEMAPS_API_KEY` environment variable

---

## Verification Results

### 1. API Checks (Performed)

All Flask API endpoints were started and tested via HTTP. All return HTTP 200 with correct data:

| Check | Result |
|-------|--------|
| Flask app starts | PASS |
| `/api/national` returns 39 indicators | PASS |
| `/api/provinces` returns 6 provinces | PASS |
| `/api/towns` returns 2 town-sited projects | PASS |
| `/api/cities` returns 179 gazetteer cities | PASS |
| `/api/provinces_geojson` returns 26 province boundaries | PASS |
| `/api/topics` returns topic filter options | PASS |
| `/api/verifications` returns verification statuses | PASS |
| `/methodology` returns methodology page | PASS |
| `/gaps` returns data gaps page | PASS |

### 2. Data-Integrity Checks (Performed)

All 66 CSV evidence-register records are accounted for across output files:

| Check | Result |
|-------|--------|
| `evidence_national.json`: 39 records (National + non-empty value) | PASS |
| `evidence_national_excluded.json`: 5 records (National + empty value) | PASS |
| `evidence_provinces.json`: 6 provinces with indicators | PASS |
| `evidence_towns.json`: 2 towns with coordinates | PASS |
| `evidence_national_category.json`: 3 items | PASS |
| `evidence_unclassified.json`: 11 records (missing province/town field) | PASS |
| Total traceability: 39+5+6+2+3+11 = 66 | PASS |
| No records silently dropped | PASS |
| Python syntax valid (app.py, process_data.py) | PASS |

### 3. Browser Checks (NOT Performed)

**Limitation:** No browser automation was available in this environment. Chrome and Edge processes were detected as installed, but the application could not be programmatically interacted with or observed in a running browser window. The Flask app was started and Chrome was launched with `http://127.0.0.1:5000/`, but no visual confirmation of the following was obtained:

| Check | Status |
|-------|--------|
| CARTO basemap tiles load | NOT CHECKED |
| Province boundaries display on map | NOT CHECKED |
| Town markers appear at correct coordinates | NOT CHECKED |
| City reference markers display | NOT CHECKED |
| Zoom and pan functionality | NOT CHECKED |
| Clicking a province opens detail panel | NOT CHECKED |
| Clicking a town marker opens detail panel | NOT CHECKED |
| Clicking a gazetteer city opens reference panel | NOT CHECKED |
| Topic filter dropdown functions | NOT CHECKED |
| Verification filter dropdown functions | NOT CHECKED |
| Geographic level filter functions | NOT CHECKED |

**Manual verification steps for the user:**

1. Get a free CARTO Basemaps API key at https://carto.com/basemaps/apikey/
2. Set the environment variable: `set CARTO_BASEMAPS_API_KEY=your_key`
3. Start the app: `python app.py`
4. Open http://127.0.0.1:5000/ in a browser
5. Confirm: basemap tiles load, province boundaries display, town/city markers appear, clicking province/town/city opens detail panel, filter dropdowns work
6. Confirm that selecting a gazetteer city shows "Geographic reference point only — no verified technology data" and does not imply city-level technology data exists

If no CARTO API key is configured, the map will display a "Basemap unavailable" error message but province boundaries and markers will still render without a background tile layer.

### Remaining Limitations

1. **Province coverage:** Only 6 of 26 provinces have verified indicator data in the sources searched
2. **Fixed broadband data:** Unavailable — ARPTC S2-2023 internet observatory returns HTTP 404
3. **Town-level indicator data:** No town-level indicator data was found in the sources searched — no source provides town-level mobile penetration, internet use, or other indicators.
4. **Conflicting electricity access figures:** 21.5% (ACP/Presidency, 2025) vs ~22.1% (World Bank) vs 7.4% (ARE) — kept separate, not averaged
5. **Conflicting mobile money agent counts:** 4,570 (UNCDF, data to Dec 2022) vs 722,801 registered / 47% active (BCC 2023) — kept separate, not reconciled
6. **Conflicting national subscription totals:** 73,928,980 (ARPTC Tableau 1) vs 74,079,901 (ARPTC Tableau 3 provincial sum) — 150,921 difference unexplained
7. **RDC-Pass active use unverified:** Launched June 2026 but no verified enrollment, transaction, or integration count
8. **FDSU disbursement unverified:** 40 pilot site subsidy agreements signed August 2026 ($4.18M), but no confirmation sites built, operating, or money disbursed
9. **Basemap unresolved:** CARTO basemap requires a free API key (`CARTO_BASEMAPS_API_KEY` env var). Not configured in this session; basemap tiles not observed loading in a browser.
10. **Frontend not visually verified:** Map interactions, filters, detail panels, and province/town/city selection were not confirmed in a running browser.

### External Dependencies (Runtime)

- Leaflet.js 1.9.4 (unpkg.com)
- CARTO basemap tiles (basemaps.cartocdn.com) — requires free API key
- Province boundary GeoJSON — served locally from `data/drc_provinces.geojson`

**Offline support: None.** The atlas requires internet access for Leaflet.js and CARTO basemap tiles.

---

### Status: NOT READY FOR RELEASE

**The atlas is not ready for release.** The following items must be resolved:

1. **CARTO API key must be obtained and configured** — Get a free key at https://carto.com/basemaps/apikey/, set `CARTO_BASEMAPS_API_KEY`, restart the app, and verify basemap tiles load in a browser.
2. **Frontend must be visually verified** — Open http://127.0.0.1:5000/ in a browser and confirm: basemap loads, province boundaries display, town/city markers appear, detail panels open, filters function.
3. **Do not claim the map is usable** based only on the error handler or code implementation. Visual confirmation in a running browser is required.

### Evidence Language Notes (Applied in Application)

1. **Subscription penetration vs. unique people:** Mobile penetration figures represent SIMs per 100 inhabitants, not unique people. Values over 100% mean SIM subscriptions exceed the population denominator, but the figure does not identify unique users or establish why the ratio is over 100%. It does **not** mean that more than 100% of people personally own mobile phones.

2. **No town-level data:** "No town-level indicator data was found in the sources searched" — this does not mean such data does not exist anywhere.

3. **City gazetteer separate from tech projects:** 179 gazetteer city coordinates are geographic reference points only. Only Kinshasa and Goma have verified project locations (Silikin Village and Tap and Pay respectively). Selecting a gazetteer city does **not** imply city-level technology data exists.

4. **Provincial population denominator:** The ARPTC provincial population figures sum to 98,370,000, differing from the national BCC estimate of 112,232,330. Source of provincial population not cited in ARPTC report.

### Files Changed in This Session

- `drc_atlas_app/app.py` — Flask backend; reads `CARTO_BASEMAPS_API_KEY` from environment, passes to template
- `drc_atlas_app/static/js/app.js` — Replaced OpenStreetMap tiles with CARTO basemap; added `showBasemapError()` handler; reads API key from `<meta name="carto-api-key">`
- `drc_atlas_app/templates/index.html` — Added `<meta name="carto-api-key">` tag; `carto_api_key` template variable
- `drc_atlas_app/process_data.py` — Fixed `classify_geo_precision` else clause (returns "unclassified" instead of "national"); filters national by non-empty indicator value; outputs `evidence_national_excluded.json` and `evidence_unclassified.json`
- `drc_atlas_app/data/evidence_national.json` — Regenerated: 39 records (was 55)
- `drc_atlas_app/data/evidence_national_excluded.json` — New: 5 excluded national records
- `drc_atlas_app/data/evidence_unclassified.json` — New: 11 records with missing province/town fields
- `drc_atlas_app/COMPLETION_REPORT.md` — Updated counts, basemap, verification sections
- `DRC_digital_atlas.html` — Updated SIM-penetration explanation (static HTML consistency)
- `build_atlas.py` — Updated SIM-penetration explanation (static HTML consistency)
