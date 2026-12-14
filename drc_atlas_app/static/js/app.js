// DRC Digital Technology Atlas - Frontend JavaScript

let map = null;
let provinceLayer = null;
let townMarkers = null;
let cityMarkers = null;
let provinceData = {};
let nationalData = [];
let townData = [];
let cityData = [];
let allEvidence = [];
let topics = [];
let verifications = [];

let currentSelection = { type: null, name: null };
let currentFilters = { topic: "", verification: "", geo: "" };

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    initMap();
    loadAllData();
    setupEventListeners();
});

function initMap() {
    map = L.map('map', { center: [-3.0, 24.0], zoom: 5 });

    // Basemap: CARTO raster tiles (Voyager style). Requires a free CARTO Basemaps API key.
    // Set CARTO_BASEMAPS_API_KEY environment variable before starting the Flask app.
    // Get a free key at https://carto.com/basemaps/apikey/ (no account required).
    const meta = document.querySelector('meta[name="carto-api-key"]');
    const cartoKey = meta ? meta.getAttribute('content') : '';

    if (cartoKey) {
        const cartoLayer = L.tileLayer(
            'https://basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}.png?key=' + cartoKey,
            {
                attribution:
                    '&copy; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> contributors, ' +
                    '&copy; <a href="https://carto.com/attribution/" target="_blank" rel="noopener">CARTO</a>',
                maxZoom: 18
            }
        ).addTo(map);

        cartoLayer.on('tileerror', function(err) {
            console.warn('CARTO tile load error:', err);
            showBasemapError('CARTO basemap tiles could not be loaded. Verify your CARTO_BASEMAPS_API_KEY is set correctly.');
        });
    } else {
        showBasemapError('No CARTO basemap API key configured. Set CARTO_BASEMAPS_API_KEY environment variable and restart the app. Get a free key at https://carto.com/basemaps/apikey/');
    }
}

    // Province boundary layer
    provinceLayer = L.geoJson(null, {
        style: {
            color: '#1a3a5c',
            weight: 1.5,
            fillColor: '#eef4f9',
            fillOpacity: 0.3
        },
        onEachFeature: function(feature, layer) {
            const provName = feature.properties.shapename || feature.properties.name || '';
            layer.bindPopup(`<strong>${escapeHtml(provName)}</strong><br>Click to view province details`);
            layer.on('click', function() {
                selectProvince(provName);
            });
        }
    }).addTo(map);

    // Town markers layer
    townMarkers = L.layerGroup().addTo(map);

    // City markers layer (reference points only)
    cityMarkers = L.layerGroup().addTo(map);
}

async function loadAllData() {
    try {
        const [nationalResp, provincesResp, townsResp, topicsResp, verifResp, citiesResp] = await Promise.all([
            fetch('/api/national'),
            fetch('/api/provinces'),
            fetch('/api/towns'),
            fetch('/api/topics'),
            fetch('/api/verifications'),
            fetch('/api/cities'),
            fetch('/api/provinces_geojson')
        ]);

        nationalData = await nationalResp.json();
        provinceData = await provincesResp.json();
        townData = await townsResp.json();
        topics = await topicsResp.json();
        verifications = await verifResp.json();
        cityData = await citiesResp.json();

        const geoResp = await fetch('/api/provinces_geojson');
        const geoData = await geoResp.json();

        provinceLayer = L.geoJson(geoData, {
            style: {
                color: '#1a3a5c',
                weight: 1.5,
                fillColor: '#eef4f9',
                fillOpacity: 0.3
            },
            onEachFeature: function(feature, layer) {
                const provName = feature.properties.shapename || feature.properties.name || '';
                layer.bindPopup(`<strong>${escapeHtml(provName)}</strong><br>Click to view province details`);
                layer.on('click', function() {
                    selectProvince(provName);
                });
            }
        }).addTo(map);

        loadTownMarkers();
        loadCityMarkers();
        populateFilters();
        populateProvinceList();
        populateTownList();
        populateCityList();
        renderNationalIndicators();

        console.log('All data loaded successfully');
    } catch (err) {
        console.error('Error loading data:', err);
        alert('Error loading atlas data. Please check the console for details.');
    }
}

function loadTownMarkers() {
    townMarkers.clearLayers();
    townData.forEach(tp => {
        if (tp.lat && tp.lon) {
            const marker = L.marker([tp.lat, tp.lon], {
                icon: L.divIcon({
                    className: 'town-marker',
                    html: '<div style="font-size:10px;color:white;font-weight:bold;">T</div>'
                })
            }).bindPopup(`
                <strong>${escapeHtml(tp.town)}</strong> (${escapeHtml(tp.province)})<br>
                ${escapeHtml(tp.topic)}<br>
                <small>Record: ${escapeHtml(tp.record_id)}</small>
            `);
            marker.townData = tp;
            marker.on('click', function() {
                selectTown(tp);
            });
            townMarkers.addLayer(marker);
        }
    });
    map.addLayer(townMarkers);
}

function loadCityMarkers() {
    cityMarkers.clearLayers();
    cityData.forEach(city => {
        const marker = L.marker([city.latitude, city.longitude], {
            icon: L.divIcon({
                className: 'city-marker',
                html: '<div style="font-size:8px;color:#666;">•</div>'
            })
        }).bindPopup(`
            <strong>${escapeHtml(city.name)}</strong><br>
            ${escapeHtml(city.adm1)}<br>
            <em>Geographic reference point only - no verified technology data</em><br>
            <small>Source: ${escapeHtml(city.source)} (${escapeHtml(city.source_date)}) | License: ${escapeHtml(city.license)}</small>
        `);
        marker.cityData = city;
        marker.on('click', function() {
            selectCity(city);
        });
        cityMarkers.addLayer(marker);
    });
    map.addLayer(cityMarkers);
}

function populateFilters() {
    const topicFilter = document.getElementById('topic-filter');
    const verifFilter = document.getElementById('verification-filter');

    topics.forEach(topic => {
        const opt = document.createElement('option');
        opt.value = topic;
        opt.textContent = topic;
        topicFilter.appendChild(opt);
    });

    verifications.forEach(v => {
        const opt = document.createElement('option');
        opt.value = v;
        opt.textContent = v;
        verifFilter.appendChild(opt);
    });
}

function populateProvinceList() {
    const container = document.getElementById('province-list-items');
    container.innerHTML = '';

    const provinces = Object.keys(provinceData).sort();
    provinces.forEach(prov => {
        const item = document.createElement('div');
        item.className = 'province-item';
        item.dataset.province = prov;
        item.innerHTML = `
            <span class="prov-name">${escapeHtml(prov)}</span>
            <span class="prov-count">${provinceData[prov].indicators.length} indicator(s)</span>
        `;
        item.addEventListener('click', () => selectProvince(prov));
        container.appendChild(item);
    });
}

function populateTownList() {
    const container = document.getElementById('town-list-items');
    container.innerHTML = '';

    townData.forEach(tp => {
        const item = document.createElement('div');
        item.className = 'town-item';
        item.dataset.town = tp.town;
        item.innerHTML = `
            <span class="town-name">${escapeHtml(tp.town)}</span>
            <span class="town-province">${escapeHtml(tp.province)}</span>
        `;
        item.addEventListener('click', () => selectTown(tp));
        container.appendChild(item);
    });
}

function populateCityList() {
    const container = document.getElementById('city-list-items');
    if (!container) return;
    container.innerHTML = '';

    cityData.forEach(city => {
        const item = document.createElement('div');
        item.className = 'city-item';
        item.dataset.city = city.name;
        item.dataset.cityLat = city.latitude;
        item.dataset.cityLon = city.longitude;
        item.innerHTML = `
            <span class="city-name">${escapeHtml(city.name)}</span>
            <span class="city-province">${escapeHtml(city.adm1)}</span>
        `;
        item.addEventListener('click', () => selectCity(city));
        container.appendChild(item);
    });
}

function renderNationalIndicators() {
    const container = document.querySelector('.national-indicators');
    if (!container) return;

    container.innerHTML = '';

    nationalData.forEach(ind => {
        const card = document.createElement('div');
        card.className = 'national-indicator';
        card.innerHTML = `
            <div class="label">${escapeHtml(ind.topic)}</div>
            <div class="value">${escapeHtml(ind.indicator_val)} <span style="font-size:0.8rem;color:#666;">${escapeHtml(ind.indicator_unit)}</span></div>
            <div class="ref">${escapeHtml(ind.data_reference_year)} | ${escapeHtml(ind.verification_status.split(' - ')[0])} | ${escapeHtml(ind.record_id)}</div>
        `;
        container.appendChild(card);
    });
}

function filterNationalIndicators() {
    const container = document.querySelector('.national-indicators');
    if (!container) return;

    const topicVal = document.getElementById('topic-filter').value;
    const verifVal = document.getElementById('verification-filter').value;

    container.innerHTML = '';

    nationalData.forEach(ind => {
        const topicMatch = !topicVal || ind.topic === topicVal;
        const verifMatch = !verifVal || ind.verification_status.startsWith(verifVal);
        if (topicMatch && verifMatch) {
            const card = document.createElement('div');
            card.className = 'national-indicator';
            card.innerHTML = `
                <div class="label">${escapeHtml(ind.topic)}</div>
                <div class="value">${escapeHtml(ind.indicator_val)} <span style="font-size:0.8rem;color:#666;">${escapeHtml(ind.indicator_unit)}</span></div>
                <div class="ref">${escapeHtml(ind.data_reference_year)} | ${escapeHtml(ind.verification_status.split(' - ')[0])} | ${escapeHtml(ind.record_id)}</div>
            `;
            container.appendChild(card);
        }
    });
}

function filterProvinceList() {
    const container = document.getElementById('province-list-items');
    if (!container) return;

    const topicVal = document.getElementById('topic-filter').value;
    const verifVal = document.getElementById('verification-filter').value;

    container.innerHTML = '';

    Object.keys(provinceData).sort().forEach(prov => {
        const inds = provinceData[prov].indicators.filter(ind => {
            const topicMatch = !topicVal || ind.topic === topicVal;
            const verifMatch = !verifVal || ind.verification_status.startsWith(verifVal);
            return topicMatch && verifMatch;
        });

        if (inds.length > 0) {
            const item = document.createElement('div');
            item.className = 'province-item';
            item.dataset.province = prov;
            item.innerHTML = `
                <span class="prov-name">${escapeHtml(prov)}</span>
                <span class="prov-count">${inds.length} indicator(s)</span>
            `;
            item.addEventListener('click', () => selectProvince(prov));
            container.appendChild(item);
        }
    });
}

function filterTownList() {
    const container = document.getElementById('town-list-items');
    if (!container) return;

    const topicVal = document.getElementById('topic-filter').value;
    const verifVal = document.getElementById('verification-filter').value;

    container.innerHTML = '';

    townData.forEach(tp => {
        const topicMatch = !topicVal || tp.topic === topicVal;
        const verifMatch = !verifVal || tp.verification_status.startsWith(verifVal);
        if (topicMatch && verifMatch) {
            const item = document.createElement('div');
            item.className = 'town-item';
            item.dataset.town = tp.town;
            item.innerHTML = `
                <span class="town-name">${escapeHtml(tp.town)}</span>
                <span class="town-province">${escapeHtml(tp.province)}</span>
            `;
            item.addEventListener('click', () => selectTown(tp));
            container.appendChild(item);
        }
    });
}

function selectProvince(provName) {
    currentSelection = { type: 'province', name: provName };
    const panel = document.getElementById('detail-panel');
    const title = document.getElementById('detail-title');
    const content = document.getElementById('detail-content');

    panel.classList.remove('hidden');
    title.textContent = provName;

    const prov = provinceData[provName];
    if (!prov) {
        content.innerHTML = '<p class="no-data-notice">No data available for this province.</p>';
        return;
    }

    const inds = prov.indicators;
    if (inds.length === 0) {
        content.innerHTML = '<p class="no-data-notice">No verified indicator data found in the sources searched for this province.</p>';
        return;
    }

    let html = `<div class="province-card" style="border: none; padding: 0;">`;
    html += `<div class="province-header"><h3>${escapeHtml(provName)}</h3><span class="indicator-count">${inds.length} indicator(s)</span></div>`;
    html += `<div class="province-body">`;

    inds.forEach(ind => {
        html += renderIndicatorCard(ind);
    });

    html += `</div></div>`;
    content.innerHTML = html;

    document.querySelectorAll('.province-item').forEach(item => {
        item.classList.remove('selected');
        if (item.getAttribute('data-province') === provName) {
            item.classList.add('selected');
        }
    });

    const centroids = {
        'Kinshasa': [-4.4419, 15.2663],
        'Haut Katanga': [-10.8, 27.0],
        'Nord-Kivu': [-1.0, 29.0],
        'Lualaba': [-10.8, 24.0],
        'Tshuapa': [-0.5, 22.0],
        'Bas Uele': [3.0, 26.0]
    };
    if (centroids[provName]) {
        map.setView(centroids[provName], 7);
    }
}

function selectTown(tp) {
    currentSelection = { type: 'town', name: tp.town };
    const panel = document.getElementById('detail-panel');
    const title = document.getElementById('detail-title');
    const content = document.getElementById('detail-content');

    panel.classList.remove('hidden');
    title.textContent = `${tp.town} (${tp.province})`;

    let html = `<div class="town-card">`;
    html += `<div class="town-header">`;
    html += `<span class="town-name">${escapeHtml(tp.town)}</span>`;
    html += `<span class="town-province">${escapeHtml(tp.province)}</span>`;
    html += `<span class="verification-badge ${getVerifClass(tp.verification_status)}">${tp.verification_status.split(' - ')[0]}</span>`;
    html += `</div>`;
    html += `<div class="town-body">`;
    html += `<p class="town-description">${escapeHtml(tp.plain_language)}</p>`;
    html += `<div class="topic-label">Topic: ${escapeHtml(tp.topic)}</div>`;
    if (tp.indicator_val) {
        html += `<div class="indicator-value">${escapeHtml(tp.indicator_val)} <span class="indicator-unit">${escapeHtml(tp.indicator_unit)}</span></div>`;
    }
    html += `<div class="town-meta">`;
    html += `<span class="meta-label">Reference year:</span> <span class="meta-value">${escapeHtml(tp.data_reference_year)}</span><br>`;
    html += `<strong>Source:</strong> ${escapeHtml(tp.source_title)} (${escapeHtml(tp.source_publication_date)})<br>`;
    if (tp.source_page) html += `<strong>Location:</strong> ${escapeHtml(tp.source_page)}<br>`;
    if (tp.source_url) html += `<strong>Link:</strong> <a href="${escapeHtml(tp.source_url)}" target="_blank" rel="noopener">${escapeHtml(tp.source_url)}</a><br>`;
    html += `<strong>Record ID:</strong> ${escapeHtml(tp.record_id)}<br>`;
    if (tp.known_limitations) html += `<strong>Limitations:</strong> ${escapeHtml(tp.known_limitations)}<br>`;
    if (tp.does_not_establish) html += `<strong>Does not establish:</strong> ${escapeHtml(tp.does_not_establish)}`;
    html += `</div></div></div>`;
    content.innerHTML = html;

    if (tp.lat && tp.lon) {
        map.setView([tp.lat, tp.lon], 10);
    }

    document.querySelectorAll('.town-item').forEach(item => {
        item.classList.remove('selected');
        if (item.getAttribute('data-town') === tp.town) {
            item.classList.add('selected');
        }
    });
}

function selectCity(city) {
    currentSelection = { type: 'city', name: city.name };
    const panel = document.getElementById('detail-panel');
    const title = document.getElementById('detail-title');
    const content = document.getElementById('detail-content');

    panel.classList.remove('hidden');
    title.textContent = `${city.name} (${city.adm1})`;

    const townProjects = townData.filter(tp => tp.town.toLowerCase() === city.name.toLowerCase());

    let html = `<div class="town-card">`;
    html += `<div class="town-header">`;
    html += `<span class="town-name">${escapeHtml(city.name)}</span>`;
    html += `<span class="town-province">${escapeHtml(city.adm1)}</span>`;
    html += `<span class="verification-badge secondary">Geographic reference</span>`;
    html += `</div>`;
    html += `<div class="town-body">`;
    html += `<p class="town-description">Geographic reference point for ${escapeHtml(city.name)}, ${escapeHtml(city.adm1)} province.</p>`;
    html += `<div class="topic-label">Source: ${escapeHtml(city.source)} (${escapeHtml(city.source_date)})</div>`;
    html += `<div class="indicator-value">${escapeHtml(city.latitude.toFixed(4))}, ${escapeHtml(city.longitude.toFixed(4))}</div>`;
    html += `<div class="town-meta">`;
    html += `<span class="meta-label">License:</span> <span class="meta-value">${escapeHtml(city.license)}</span><br>`;
    html += `<strong>Geographic precision:</span> Town-level reference point<br>`;
    html += `<strong>Note:</strong> This is a geographic reference point only. ${townProjects.length > 0 ? `There are ${townProjects.length} verified project(s) located in this town.` : 'No verified technology project or indicator data found in the sources searched for this town.'}<br>`;
    if (city.source_url) html += `<strong>Source link:</strong> <a href="${escapeHtml(city.source_url)}" target="_blank" rel="noopener">${escapeHtml(city.source_url)}</a><br>`;
    html += `</div>`;

    if (townProjects.length > 0) {
        html += `<h4>Verified projects in ${escapeHtml(city.name)}:</h4>`;
        townProjects.forEach(tp => {
            html += `<div class="indicator-card" style="margin-top: 0.5rem;">`;
            html += `<p>${escapeHtml(tp.plain_language)}</p>`;
            html += `<div class="indicator-source"><strong>Record ID:</strong> ${escapeHtml(tp.record_id)}<br>`;
            html += `<strong>Source:</strong> ${escapeHtml(tp.source_title)} (${escapeHtml(tp.source_publication_date)})<br>`;
            html += `<strong>Verification:</strong> ${escapeHtml(tp.verification_status)}</div>`;
            html += `</div>`;
        });
    }

    html += `</div></div>`;
    content.innerHTML = html;

    map.setView([city.latitude, city.longitude], 9);

    document.querySelectorAll('.town-item').forEach(item => {
        item.classList.remove('selected');
    });
}

function renderIndicatorCard(ind) {
    const verClass = ind.verification_status.startsWith('Directly verified') ? 'verified' :
        ind.verification_status.startsWith('Secondary-source') ? 'secondary' :
        ind.verification_status.startsWith('Estimated') ? 'estimated' : 'unverified';

    const isSubPenetration = ind.indicator_unit === '%' && ind.topic.includes('penetration') &&
        parseFloat(ind.indicator_val.replace(',', '')) > 100;

    let html = `<div class="indicator-card">`;
    html += `<div class="indicator-header">`;
    html += `<span class="indicator-topic">${escapeHtml(ind.topic)}</span>`;
    html += `<span class="verification-badge ${verClass}">${ind.verification_status.split(' - ')[0]}</span>`;
    html += `</div>`;
    html += `<div class="indicator-body">`;
    html += `<p class="indicator-description">${escapeHtml(ind.plain_language)}</p>`;
    html += `<div class="indicator-value">${escapeHtml(ind.indicator_val)} <span class="indicator-unit">${escapeHtml(ind.indicator_unit)}</span></div>`;
    html += `<div class="indicator-meta">`;
    if (ind.data_reference_year) html += `<span class="meta-label">Ref year:</span> <span class="meta-value">${escapeHtml(ind.data_reference_year)}</span> `;
    if (ind.numerator) html += `<span class="meta-label">Numerator:</span> <span class="meta-value">${escapeHtml(ind.numerator)}</span> `;
    if (ind.denominator) html += `<span class="meta-label">Denominator:</span> <span class="meta-value">${escapeHtml(ind.denominator)}</span> `;
    html += `</div>`;

    if (isSubPenetration) {
        html += `<div class="penetration-caveat"><strong>Note:</strong> This figure represents mobile subscriptions per 100 inhabitants (SIMs divided by population), not unique people. A value over 100% means the number of SIM subscriptions exceeds the population count, which occurs when individuals hold multiple SIMs. The provincial population denominator is from ARPTC reporting and its source is not independently cited.</div>`;
    }

    html += `</div>`;
    html += `<div class="indicator-source">`;
    html += `<strong>Source:</strong> ${escapeHtml(ind.source_title)} (${escapeHtml(ind.source_publication_date)})<br>`;
    if (ind.source_page) html += `<strong>Location:</strong> ${escapeHtml(ind.source_page)}<br>`;
    if (ind.source_url) html += `<strong>Link:</strong> <a href="${escapeHtml(ind.source_url)}" target="_blank" rel="noopener">${escapeHtml(ind.source_url)}</a><br>`;
    html += `<strong>Record ID:</strong> ${escapeHtml(ind.record_id)}<br>`;
    if (ind.known_limitations) html += `<strong>Limitations:</strong> ${escapeHtml(ind.known_limitations)}<br>`;
    if (ind.does_not_establish) html += `<strong>Does not establish:</strong> ${escapeHtml(ind.does_not_establish)}`;
    html += `</div></div>`;
    return html;
}

function getVerifClass(status) {
    if (status.startsWith('Directly verified')) return 'verified';
    if (status.startsWith('Secondary-source')) return 'secondary';
    if (status.startsWith('Estimated')) return 'estimated';
    return 'unverified';
}

function escapeHtml(text) {
    if (!text) return '';
    return String(text)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;');
}

function showBasemapError(message) {
    const mapDiv = document.getElementById('map');
    if (!document.getElementById('basemap-error-msg')) {
        const msg = document.createElement('div');
        msg.id = 'basemap-error-msg';
        msg.style.cssText = 'position:absolute; top:10px; left:10px; z-index:1000; background:#f8d7da; color:#721c24; padding:10px; border:1px solid #f5c6cb; border-radius:4px; font-size:13px; max-width:400px;';
        msg.innerHTML = '<strong>Basemap unavailable.</strong> ' + escapeHtml(message) +
            '<br>Province boundaries and town markers still display without a basemap.';
        mapDiv.appendChild(msg);
    }
}

function closeDetail() {
    document.getElementById('detail-panel').classList.add('hidden');
    document.querySelectorAll('.province-item').forEach(item => item.classList.remove('selected'));
    document.querySelectorAll('.town-item').forEach(item => item.classList.remove('selected'));
    currentSelection = { type: null, name: null };
}

function setupEventListeners() {
    document.getElementById('topic-filter').addEventListener('change', function() {
        filterNationalIndicators();
        filterProvinceList();
        filterTownList();
    });

    document.getElementById('verification-filter').addEventListener('change', function() {
        filterNationalIndicators();
        filterProvinceList();
        filterTownList();
    });

    document.getElementById('geo-filter').addEventListener('change', function() {
        // Geographic filter: show/hide province, town sections based on selection
        const val = this.value;
        const provinceSection = document.querySelector('.province-list');
        const townSection = document.querySelector('.town-list');
        const citySection = document.querySelector('.city-list');
        
        if (val === 'National') {
            provinceSection.style.display = 'none';
            townSection.style.display = 'none';
            citySection.style.display = 'none';
        } else if (val === 'Province') {
            provinceSection.style.display = 'block';
            townSection.style.display = 'none';
            citySection.style.display = 'none';
        } else if (val === 'Town') {
            provinceSection.style.display = 'none';
            townSection.style.display = 'block';
            citySection.style.display = 'none';
        }
    });

    document.querySelectorAll('.province-item').forEach(item => {
        item.addEventListener('click', function() {
            selectProvince(this.getAttribute('data-province'));
        });
    });
}
