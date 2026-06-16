'use strict';

const apps = [
    {
        name: '光伏功率预测系统',
        desc: '基于时序Transformer + 地形相似度迁移学习的光伏功率预测模型，支持15分钟级日前预测。',
        icon: 'solar',
        url: '#',
        status: '已上线'
    },
    {
        name: '水风光协同调度平台',
        desc: '多能互补优化调度系统，统筹水电调峰、风电消纳和光伏发电的最优组合策略。',
        icon: 'hydro',
        url: '#',
        status: '已上线'
    },
    {
        name: '风电场尾流分析工具',
        desc: '基于CFD模拟的风电场尾流效应计算与优化布局工具，提升风电场整体发电效率。',
        icon: 'wind',
        url: '#',
        status: '开发中'
    },
    {
        name: '宜昌新能源GIS地图',
        desc: '基于ArcGIS的宜昌地区水风光电站地理信息可视化和空间分析平台。',
        icon: 'map',
        url: '#',
        status: '已上线'
    },
    {
        name: '气象数据下载中心',
        desc: 'ERA5再分析数据的自动下载与预处理工具，支持宜昌区域的批量数据获取。',
        icon: 'wind',
        url: '#',
        status: '已上线'
    },
    {
        name: '数据集标注与管理',
        desc: '面向水风光预测研究的数据质量标注、异常检测和版本管理工具。',
        icon: 'solar',
        url: '#',
        status: '开发中'
    },
    {
        name: 'OSGeo中国中心',
        desc: '开源空间信息基金会中国门户，汇聚QGIS、GDAL、GeoServer等开源GIS软件、遥感数据处理工具与开放地图资源。',
        icon: 'map',
        url: 'https://osgeo.cn/',
        status: '已上线'
    },
];

const iconTemplates = {
    hydro: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 12h2l2-6 2 6 2-6 2 6 2-6 2 6h2"/><path d="M2 16h20"/></svg>',
    wind: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9.59 4.59A2 2 0 1111 8H2m10.59 11.41A2 2 0 1014 16H2m15.73-8.27A2.5 2.5 0 1119.5 12H2"/></svg>',
    solar: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>',
    map: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="1 6 1 22 8 18 16 22 23 18 23 2 16 6 8 2 1 6"/><line x1="8" y1="2" x2="8" y2="18"/><line x1="16" y1="6" x2="16" y2="22"/></svg>'
};

function initApps() {
    const grid = document.getElementById('appGrid');
    grid.innerHTML = apps.map(app => {
        const statusColor = app.status === '已上线' ? '#26a269' : '#b06000';
        return '<div class="app-card">' +
            '<div class="app-card-header">' +
            '  <div class="app-card-icon ' + app.icon + '">' + (iconTemplates[app.icon] || '') + '</div>' +
            '  <div class="app-card-name">' + app.name + '</div>' +
            '</div>' +
            '<div class="app-card-desc">' + app.desc + '</div>' +
            '<div class="app-card-footer">' +
            '  <div class="app-card-status"><span class="dot" style="background:' + statusColor + '"></span> ' + app.status + '</div>' +
            '  <button class="btn btn-outline btn-sm" onclick="window.open(\'' + app.url + '\')">访问</button>' +
            '</div>' +
        '</div>';
    }).join('');
}

document.addEventListener('DOMContentLoaded', initApps);
