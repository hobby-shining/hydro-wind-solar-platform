'use strict';

var apiDatasets = [
    {
        id: 'po1',
        name: '电站运行数据',
        desc: '18个水风光电站的SCADA运行数据，含功率、电流、电压、气象实测',
        fields: '23个字段（timestamp, active_power, ghi_measured...）',
        time: '2023-2026年，15分钟分辨率',
        endpoints: [
            { name: '获取电站列表', url: '/api/stations?category=solar&zone=西部山区', purpose: '按类型和区域筛选电站' },
            { name: '预览运行数据', url: '/api/dataset/po1/preview?rows=10&station_id=ZG_001', purpose: '查看前N行数据' },
            { name: '下载运行数据', url: '/api/dataset/po1/download?format=csv&station_id=ZG_001', purpose: '下载为CSV/JSON/Parquet/XLSX' },
        ]
    },
    {
        id: 'po2',
        name: '气象要素网格数据',
        desc: '宜昌全境3km网格NWP气象数据，来源ERA5+气象局+FY-4A卫星',
        fields: '20个字段（ghi_nwp, temp_2m, wind_speed_10m...）',
        time: '2023-2026年，1小时分辨率',
        endpoints: [
            { name: '预览气象数据', url: '/api/dataset/po2/preview?rows=10', purpose: '查看网格气象数据' },
            { name: '下载气象数据', url: '/api/dataset/po2/download?format=csv', purpose: '下载为CSV/JSON/Parquet' },
        ]
    },
    {
        id: 'po3',
        name: '地形与地理信息数据',
        desc: 'SRTM 30m DEM地形数据，含坡度、坡向、山体阴影、地形相似度',
        fields: '20个字段（dem_elevation, slope_degree, land_cover_type...）',
        time: '静态数据（2024版）',
        endpoints: [
            { name: '预览地形数据', url: '/api/dataset/po3/preview?rows=10', purpose: '查看18个站的地形参数' },
            { name: '下载地形数据', url: '/api/dataset/po3/download?format=xlsx', purpose: '下载为CSV/JSON/XLSX' },
            { name: '获取数据集目录', url: '/api/datasets', purpose: '获取全部数据集的字段定义' },
        ]
    },
];

function initApiEndpoints() {
    var container = document.getElementById('apiDatasetCards');
    if (!container) return;
    if (container.children.length > 0) return;

    var html = '';
    for (var d = 0; d < apiDatasets.length; d++) {
        var ds = apiDatasets[d];
        html += '<div class=\"api-dataset-card\">';
        html += '<div class=\"api-dataset-card-header\"><span class=\"api-dataset-card-name\">' + ds.name + '</span><span class=\"api-dataset-card-badge\">' + ds.time + '</span></div>';
        html += '<div class=\"api-dataset-card-desc\">' + ds.desc + '</div>';
        html += '<div class=\"api-dataset-card-meta\">' + ds.fields + '</div>';
        html += '<div class=\"api-dataset-endpoints\">';
        for (var e = 0; e < ds.endpoints.length; e++) {
            var ep = ds.endpoints[e];
            html += '<div class=\"api-ep-row\">';
            html += '<span class=\"api-ep-label\">' + ep.name + '</span>';
            html += '<span class=\"api-ep-purpose\">' + ep.purpose + '</span>';
            html += '<div class=\"api-ep-actions\">';
            html += '<button class=\"btn btn-xs btn-outline\" data-action=\"preview\" data-url=\"' + ep.url + '\">预览</button>';
            html += '<button class=\"btn btn-xs btn-outline\" data-action=\"copy\" data-url=\"' + ep.url + '\">复制链接</button>';
            html += '</div></div>';
        }
        html += '</div></div>';
    }
    container.innerHTML = html;

    // Attach event listeners via delegation
    container.addEventListener('click', function(e) {
        var btn = e.target.closest('button[data-action]');
        if (!btn) return;
        var action = btn.getAttribute('data-action');
        var url = btn.getAttribute('data-url');
        if (action === 'preview') showPreview(url);
        if (action === 'copy') copyUrl(url, btn);
    });
}

function showPreview(url) {
    var debuggerEl = document.getElementById('apiDebugger');
    debuggerEl.style.display = 'block';
    document.getElementById('apiUrlDisplay').textContent = url;
    document.getElementById('apiMethodLabel').textContent = 'GET';
    document.getElementById('apiResponse').textContent = '加载中...';
    fetch(url).then(function(resp) { return resp.json(); }).then(function(data) {
        var preview = Array.isArray(data) ? data.slice(0, 10) : data;
        document.getElementById('apiResponse').textContent = JSON.stringify(preview, null, 2);
    }).catch(function(err) {
        document.getElementById('apiResponse').textContent = '请求失败: ' + err.message;
    });
    debuggerEl.scrollIntoView({ behavior: 'smooth' });
}

function copyUrl(url, btn) {
    var fullUrl = window.location.origin + url;
    navigator.clipboard.writeText(fullUrl).then(function() {
        btn.textContent = '已复制';
        btn.style.color = '#26a269';
        setTimeout(function() { btn.textContent = '复制链接'; btn.style.color = ''; }, 1500);
    });
}

// Init when API tab becomes visible (called by datasets.js tab switch)
// Also init on DOM ready as fallback
function tryInit() {
    var panel = document.getElementById('panel-api');
    if (panel && panel.classList.contains('active')) {
        initApiEndpoints();
    }
}
document.addEventListener('DOMContentLoaded', tryInit);

// Hook into tab switching: datasets.js calls initApiEndpoints() directly
var origInit = window.initApiEndpoints;
window._apiInitialized = false;
var realInit = initApiEndpoints;
initApiEndpoints = function() {
    if (window._apiInitialized) return;
    window._apiInitialized = true;
    realInit();
};
if (document.getElementById('btnCopyUrl')) {
    document.getElementById('btnCopyUrl').addEventListener('click', function() {
        var url = document.getElementById('apiUrlDisplay').textContent;
        copyUrl(url, this);
    });
}
if (document.getElementById('btnRetryCall')) {
    document.getElementById('btnRetryCall').addEventListener('click', function() {
        var url = document.getElementById('apiUrlDisplay').textContent;
        showPreview(url);
    });
}
