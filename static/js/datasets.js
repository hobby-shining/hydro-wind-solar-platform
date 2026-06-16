'use strict';

let currentDatasets = [];
let activeTab = 'datasets';

// Tab switching
document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.addEventListener('click', function() {
        const tab = this.dataset.tab;
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
        this.classList.add('active');
        document.getElementById('panel-' + tab).classList.add('active');
        activeTab = tab;
        document.getElementById('breadcrumbCurrent').textContent = tab === 'datasets' ? '数据集下载' : (tab === 'api' ? '数据接口' : '应用跳转');
        if (tab === 'api') initApiEndpoints();
    });
});

// Filter by station type
document.getElementById('filterStationType').addEventListener('change', function() {
    const cat = this.value;
    if (cat) {
        if (typeof selectCategory === 'function') selectCategory(cat);
    }
    filterDatasets(cat || null);
});

async function loadDatasets() {
    const resp = await fetch('/api/datasets');
    currentDatasets = await resp.json();
    filterDatasets(null);
}

function filterDatasets(category) {
    let filtered = currentDatasets;
    if (category) {
        // Map category to Chinese station type
        const typeMap = { hydro: '水力发电', wind: '风力发电', solar: '光伏发电' };
        const stationType = typeMap[category];
        if (stationType) {
            filtered = currentDatasets.filter(ds =>
                ds.applicable_station_types.includes(stationType)
            );
        }
    }
    renderDatasetList(filtered);
}

function renderDatasetList(datasets) {
    const container = document.getElementById('datasetList');
    document.getElementById('datasetCount').textContent = '共 ' + datasets.length + ' 个数据集';

    if (datasets.length === 0) {
        container.innerHTML = '<div style="text-align:center;padding:60px;color:#94a3b8;">暂无匹配的数据集，请选择其他电站类型</div>';
        return;
    }

    container.innerHTML = datasets.map(ds => {
        const typesStr = ds.applicable_station_types.join(', ');
        const fieldsHtml = ds.fields.map(f =>
            '<tr><td>' + f.name + '</td><td>' + f.type + '</td><td>' + (f.unit || '-') + '</td><td>' + f.desc + '</td></tr>'
        ).join('');

        const formatOptions = ds.formats.map(f =>
            '<option value="' + f + '">' + f.toUpperCase() + '</option>'
        ).join('');

        return '' +
'<div class="dataset-card">' +
'  <div class="dataset-card-header">' +
'    <div class="dataset-card-title">' + ds.name + '</div>' +
'    <div class="dataset-card-badges">' +
'      <span class="badge badge-time">' + ds.time_range + '</span>' +
'      <span class="badge badge-res">' + ds.resolution + '</span>' +
'      <span class="badge badge-types">' + typesStr + '</span>' +
'    </div>' +
'  </div>' +
'  <div class="dataset-card-desc">' + ds.description + '</div>' +
'  <details class="dataset-card-fields">' +
'    <summary>数据字段 (' + ds.fields.length + ' 个字段)</summary>' +
'    <table class="fields-table"><thead><tr><th>字段名</th><th>类型</th><th>单位</th><th>说明</th></tr></thead><tbody>' + fieldsHtml + '</tbody></table>' +
'  </details>' +
'  <div class="dataset-card-download">' +
'    <button class="btn btn-outline btn-sm" onclick="previewDataset(\'' + ds.id + '\')">预览数据</button>' +
'    <span class="download-label">格式:</span>' +
'    <select class="download-select" id="fmt-' + ds.id + '">' + formatOptions + '</select>' +
'    <button class="btn btn-primary btn-sm" onclick="downloadDataset(\'' + ds.id + '\')">下载</button>' +
'  </div>' +
'</div>';
    }).join('');
}

async function previewDataset(datasetId) {
    // Switch to API tab and show preview
    document.querySelector('.tab-btn[data-tab="api"]').click();
    const resp = await fetch('/api/dataset/' + datasetId + '/preview?rows=5');
    const data = await resp.json();
    const endpoint = apiEndpoints.find(e => e.id === 'dataset_preview');
    if (endpoint) {
        document.getElementById('apiUrlDisplay').textContent = '/api/dataset/' + datasetId + '/preview?rows=5';
        document.getElementById('apiMethodLabel').textContent = 'GET';
        document.getElementById('apiMethodLabel').className = 'api-method-label method-get';
        document.getElementById('apiResponse').textContent = JSON.stringify(data, null, 2);
        document.querySelectorAll('.api-endpoint-item').forEach(el => el.classList.remove('active'));
    }
}

function downloadDataset(datasetId) {
    const fmtSelect = document.getElementById('fmt-' + datasetId);
    const format = fmtSelect ? fmtSelect.value : 'csv';
    window.open('/api/dataset/' + datasetId + '/download?format=' + format, '_blank');
}

document.addEventListener('DOMContentLoaded', loadDatasets);
