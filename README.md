# 水风光数据开放平台

宜昌地区水风光电站数据开放平台，提供数据集下载、数据接口服务和应用导航。

## 快速开始

### 1. 安装依赖

pip install -r requirements.txt

### 2. 生成示例数据（首次使用）

python data/generate_mock.py

### 3. 启动服务

python app.py 5000

### 4. 打开浏览器

http://127.0.0.1:5000/

局域网内其他成员通过你的 IP 地址访问，例如 http://192.168.1.100:5000/

## 项目结构

`
├── app.py                  # Flask 后端主程序（路由、API、下载）
├── requirements.txt        # Python 依赖清单
├── 启动网站.bat             # Windows 一键启动脚本
├── data/
│   └── generate_mock.py    # 模拟数据生成脚本
├── templates/
│   └── index.html          # 前端页面模板
├── static/
│   ├── css/
│   │   └── style.css       # 样式表
│   ├── js/
│   │   ├── sidebar.js      # 左侧树形导航
│   │   ├── datasets.js     # 数据集下载面板
│   │   ├── api.js          # 数据接口面板
│   │   └── apps.js         # 应用跳转面板
│   └── data/
│       ├── stations.json   # 电站元数据（18站）
│       ├── datasets.json   # 数据集目录（3数据集63字段）
│       └── mock_row_data.json  # 示例数据（96行）
`

## API 接口

| 端点 | 说明 |
|------|------|
| GET /api/stations | 获取电站列表，支持 ?category= & ?zone= 筛选 |
| GET /api/stations/:id | 获取单个电站详情 |
| GET /api/datasets | 获取数据集目录及字段定义 |
| GET /api/dataset/:id/preview?rows=10 | 预览数据 |
| GET /api/dataset/:id/download?format=csv | 下载数据文件（csv/json/parquet/xlsx） |

## 数据说明

- **P0-1 电站运行数据**：覆盖18个水风光电站的SCADA数据，15分钟分辨率
- **P0-2 气象要素网格数据**：宜昌全境3km网格NWP数据，1小时分辨率
- **P0-3 地形与地理信息数据**：SRTM 30m DEM及衍生产品，站点级

当前使用模拟数据。接入真实数据时，替换 static/data/ 下的 JSON 文件，或修改 app.py 的数据读取逻辑。
