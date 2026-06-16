'use strict';

let allStations = [];
let allDatasets = [];
let activeCategory = null;
let activeStation = null;

const zoneMap = { '西部山区': 'west', '中部丘陵': 'central', '东部平原': 'east' };
const zoneNames = { west: '西部山区', central: '中部丘陵', east: '东部平原' };
const categoryNames = { hydro: '水力发电', wind: '风力发电', solar: '光伏发电' };
const categoryIcons = {
    hydro: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 12h2l2-6 2 6 2-6 2 6 2-6 2 6h2"/><path d="M2 16h20"/></svg>',
    wind: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9.59 4.59A2 2 0 1111 8H2m10.59 11.41A2 2 0 1014 16H2m15.73-8.27A2.5 2.5 0 1119.5 12H2"/></svg>',
    solar: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>'
};

async function initSidebar() {
    const resp = await fetch('/api/stations');
    allStations = await resp.json();
    const dsResp = await fetch('/api/datasets');
    allDatasets = await dsResp.json();
    buildTree();
}

function buildTree() {
    const nav = document.getElementById('sidebarNav');
    nav.innerHTML = '';

    const tree = {};
    for (const s of allStations) {
        const cat = s.category;
        const zone = s.zone;
        if (!tree[cat]) tree[cat] = {};
        if (!tree[cat][zone]) tree[cat][zone] = [];
        tree[cat][zone].push(s);
    }

    for (const [cat, zones] of Object.entries(tree)) {
        const catDiv = document.createElement('div');
        catDiv.className = 'tree-node';
        const countTotal = Object.values(zones).flat().length;

        const catLabel = document.createElement('div');
        catLabel.className = 'tree-label tree-category';
        catLabel.dataset.category = cat;
        catLabel.innerHTML = '<span class="tree-caret">></span><span class="tree-icon">' + (categoryIcons[cat] || '') + '</span>' + categoryNames[cat] + '<span class="tree-count">' + countTotal + '</span>';
        catDiv.appendChild(catLabel);

        const catChildren = document.createElement('div');
        catChildren.className = 'tree-children collapsed';
        catChildren.dataset.category = cat;

        for (const [zone, stations] of Object.entries(zones)) {
            const zoneDiv = document.createElement('div');
            zoneDiv.className = 'tree-node tree-child';

            const zoneLabel = document.createElement('div');
            zoneLabel.className = 'tree-label';
            zoneLabel.dataset.zone = zone;
            zoneLabel.dataset.category = cat;
            zoneLabel.innerHTML = '<span class="tree-caret">></span><span class="tree-icon"></span>' + zone + '<span class="tree-count">' + stations.length + '</span>';
            zoneDiv.appendChild(zoneLabel);

            const zoneChildren = document.createElement('div');
            zoneChildren.className = 'tree-children collapsed';

            for (const st of stations) {
                const stDiv = document.createElement('div');
                stDiv.className = 'tree-node tree-grandchild';
                const stLabel = document.createElement('div');
                stLabel.className = 'tree-label tree-station';
                stLabel.dataset.stationId = st.id;
                stLabel.dataset.stationType = st.category;
                stLabel.innerHTML = '<span class="tree-caret empty"></span>' + st.name;
                stDiv.appendChild(stLabel);
                zoneChildren.appendChild(stDiv);

                stLabel.addEventListener('click', function(e) {
                    e.stopPropagation();
                    selectStation(st.id, st.category, stLabel);
                });
            }
            zoneDiv.appendChild(zoneChildren);
            catChildren.appendChild(zoneDiv);

            zoneLabel.addEventListener('click', function(e) {
                e.stopPropagation();
                const caret = zoneLabel.querySelector('.tree-caret');
                const children = zoneLabel.nextElementSibling;
                const isExpanded = !children.classList.contains('collapsed');
                if (isExpanded) {
                    caret.classList.remove('expanded');
                    children.classList.add('collapsed');
                } else {
                    caret.classList.add('expanded');
                    children.classList.remove('collapsed');
                }
            });
        }
        catDiv.appendChild(catChildren);
        nav.appendChild(catDiv);

        catLabel.addEventListener('click', function(e) {
            e.stopPropagation();
            const caret = catLabel.querySelector('.tree-caret');
            const children = catLabel.nextElementSibling;
            const isExpanded = !children.classList.contains('collapsed');
            if (isExpanded) {
                caret.classList.remove('expanded');
                children.classList.add('collapsed');
            } else {
                caret.classList.add('expanded');
                children.classList.remove('collapsed');
            }
            if (!activeCategory || activeCategory !== cat) {
                selectCategory(cat);
            }
        });
    }

    // Search functionality
    document.getElementById('stationSearch').addEventListener('input', function() {
        const query = this.value.toLowerCase();
        const allLabels = nav.querySelectorAll('.tree-label');
        for (const label of allLabels) {
            const text = label.textContent.toLowerCase();
            if (!query) {
                label.closest('.tree-node').style.display = '';
                continue;
            }
            label.closest('.tree-node').style.display = text.includes(query) ? '' : 'none';
        }
        if (query) {
            for (const c of nav.querySelectorAll('.tree-children')) c.classList.remove('collapsed');
            for (const c of nav.querySelectorAll('.tree-caret')) c.classList.add('expanded');
        }
    });
}

function selectCategory(cat) {
    activeCategory = cat;
    activeStation = null;
    document.querySelectorAll('.tree-label').forEach(el => el.classList.remove('active'));
    // Expand and highlight category
    const catEl = document.querySelector('.tree-label[data-category="' + cat + '"]');
    if (catEl) {
        catEl.classList.add('active');
        const children = catEl.nextElementSibling;
        if (children && children.classList.contains('collapsed')) {
            children.classList.remove('collapsed');
            catEl.querySelector('.tree-caret').classList.add('expanded');
        }
    }
    if (typeof filterDatasets === 'function') filterDatasets(cat);
    document.getElementById('filterStationType').value = cat;
}

function selectStation(stationId, cat, el) {
    activeStation = stationId;
    activeCategory = cat;
    document.querySelectorAll('.tree-label').forEach(l => l.classList.remove('active'));
    el.classList.add('active');
    // Also highlight ancestor category
    const catEl = document.querySelector('.tree-label[data-category="' + cat + '"][class*="tree-category"]');
    if (catEl) {
        catEl.classList.add('active');
        const children = catEl.nextElementSibling;
        if (children && children.classList.contains('collapsed')) {
            children.classList.remove('collapsed');
            catEl.querySelector('.tree-caret').classList.add('expanded');
        }
    }
    // Expand zone
    const zoneDiv = el.closest('.tree-children')?.previousElementSibling;
    if (zoneDiv) {
        zoneDiv.querySelector('.tree-caret')?.classList.add('expanded');
        zoneDiv.nextElementSibling?.classList.remove('collapsed');
    }
    if (typeof filterDatasets === 'function') filterDatasets(cat);
    document.getElementById('filterStationType').value = cat;
}

document.addEventListener('DOMContentLoaded', initSidebar);
