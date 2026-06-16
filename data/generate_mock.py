
import json, os, random, math
import numpy as np
from datetime import datetime, timedelta

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'static', 'data')
os.makedirs(DATA_DIR, exist_ok=True)
random.seed(42)
np.random.seed(42)

STATIONS = [
    {'id':'SX_001','name':'三峡水电站','type':'水力发电','category':'hydro','zone':'西部山区','latitude':30.7833,'longitude':110.2333,'altitude':175.0,'installed_capacity':22500,'description':'长江三峡工程，世界最大水电站'},
    {'id':'GZB_001','name':'葛洲坝水电站','type':'水力发电','category':'hydro','zone':'中部丘陵','latitude':30.6833,'longitude':111.2833,'altitude':66.0,'installed_capacity':2715,'description':'长江干流，三峡下游反调节水库'},
    {'id':'QJ_001','name':'清江隔河岩水电站','type':'水力发电','category':'hydro','zone':'西部山区','latitude':30.4333,'longitude':111.0833,'altitude':200.0,'installed_capacity':1200,'description':'清江流域梯级开发龙头电站'},
    {'id':'QJ_002','name':'清江高坝洲水电站','type':'水力发电','category':'hydro','zone':'中部丘陵','latitude':30.3500,'longitude':111.3333,'altitude':80.0,'installed_capacity':252,'description':'清江梯级最下游反调节电站'},
    {'id':'XLD_001','name':'溪洛渡水电站','type':'水力发电','category':'hydro','zone':'西部山区','latitude':28.2333,'longitude':103.6167,'altitude':600.0,'installed_capacity':13860,'description':'金沙江下游巨型水电站'},
    {'id':'WF_001','name':'百里荒风电场','type':'风力发电','category':'wind','zone':'西部山区','latitude':30.7500,'longitude':110.8500,'altitude':1200.0,'installed_capacity':99,'description':'宜昌市首个高山风电场，年均风速6.2m/s'},
    {'id':'WF_002','name':'大老岭风电场','type':'风力发电','category':'wind','zone':'西部山区','latitude':30.8833,'longitude':110.7000,'altitude':1450.0,'installed_capacity':80,'description':'西陵峡口高山风电场'},
    {'id':'WF_003','name':'宜都宋山风电场','type':'风力发电','category':'wind','zone':'中部丘陵','latitude':30.3167,'longitude':111.3167,'altitude':380.0,'installed_capacity':50,'description':'长江南岸丘陵风电场'},
    {'id':'WF_004','name':'当阳风电场','type':'风力发电','category':'wind','zone':'东部平原','latitude':30.7500,'longitude':111.8333,'altitude':90.0,'installed_capacity':60,'description':'江汉平原边缘滩涂风电场'},
    {'id':'WF_005','name':'枝江百里洲风电场','type':'风力发电','category':'wind','zone':'东部平原','latitude':30.4000,'longitude':111.7833,'altitude':35.0,'installed_capacity':48,'description':'长江江心洲低风速分散式风电'},
    {'id':'ZG_001','name':'秭归茅坪光伏站','type':'光伏发电','category':'solar','zone':'西部山区','latitude':30.8300,'longitude':110.9800,'altitude':450.0,'installed_capacity':50,'description':'秭归县茅坪镇集中式光伏'},
    {'id':'ZG_002','name':'秭归沙镇溪光伏站','type':'光伏发电','category':'solar','zone':'西部山区','latitude':30.9600,'longitude':110.6200,'altitude':380.0,'installed_capacity':40,'description':'秭归县沙镇溪镇集中式光伏'},
    {'id':'YL_001','name':'夷陵光伏站','type':'光伏发电','category':'solar','zone':'中部丘陵','latitude':30.7700,'longitude':111.3200,'altitude':200.0,'installed_capacity':80,'description':'夷陵区集中式光伏电站'},
    {'id':'YL_002','name':'夷陵龙泉光伏站','type':'光伏发电','category':'solar','zone':'中部丘陵','latitude':30.7300,'longitude':111.4800,'altitude':150.0,'installed_capacity':30,'description':'夷陵区龙泉镇分布式光伏'},
    {'id':'YD_001','name':'宜都光伏站','type':'光伏发电','category':'solar','zone':'中部丘陵','latitude':30.3800,'longitude':111.4500,'altitude':120.0,'installed_capacity':60,'description':'宜都市集中式光伏电站'},
    {'id':'DY_001','name':'当阳光伏站','type':'光伏发电','category':'solar','zone':'东部平原','latitude':30.8200,'longitude':111.7900,'altitude':60.0,'installed_capacity':100,'description':'当阳市集中式光伏电站'},
    {'id':'DY_002','name':'当阳半月光伏站','type':'光伏发电','category':'solar','zone':'东部平原','latitude':30.6800,'longitude':111.8900,'altitude':50.0,'installed_capacity':45,'description':'当阳市半月镇分布式光伏'},
    {'id':'ZJ_001','name':'枝江光伏站','type':'光伏发电','category':'solar','zone':'东部平原','latitude':30.4200,'longitude':111.7600,'altitude':40.0,'installed_capacity':55,'description':'枝江市集中式光伏电站'},
]

print(f'Stations defined: {len(STATIONS)}')
print('OK')
DATASETS = [
    {
        'id': 'po1',
        'name': '电站运行数据集',
        'description': '覆盖水风光三类电站的实时运行数据，含有功功率、电压电流、气象实测等核心字段。时间分辨率15分钟，跨度2023-2026年。',
        'time_range': '2023-01 至 2026-12',
        'resolution': '15分钟',
        'formats': ['csv', 'json', 'parquet', 'xlsx'],
        'applicable_station_types': ['水力发电', '风力发电', '光伏发电'],
        'fields': [
            {'name':'timestamp','type':'TEXT','unit':'','desc':'时间戳(YYYY-MM-DD HH:MM:SS, UTC+8)'},
            {'name':'station_id','type':'TEXT','unit':'','desc':'电站唯一编码'},
            {'name':'active_power','type':'FLOAT','unit':'kW','desc':'有功功率 预测目标'},
            {'name':'reactive_power','type':'FLOAT','unit':'kVar','desc':'无功功率'},
            {'name':'dc_current','type':'FLOAT','unit':'A','desc':'直流电流(光伏)'},
            {'name':'dc_voltage','type':'FLOAT','unit':'V','desc':'直流电压(光伏)'},
            {'name':'ac_current','type':'FLOAT','unit':'A','desc':'交流电流'},
            {'name':'ac_voltage','type':'FLOAT','unit':'V','desc':'交流电压'},
            {'name':'power_factor','type':'FLOAT','unit':'','desc':'功率因数'},
            {'name':'ghi_measured','type':'FLOAT','unit':'W/m2','desc':'GHI实测值(核心输入)'},
            {'name':'panel_temp','type':'FLOAT','unit':'C','desc':'组件背板温度'},
            {'name':'ambient_temp','type':'FLOAT','unit':'C','desc':'环境温度'},
            {'name':'wind_speed','type':'FLOAT','unit':'m/s','desc':'风速'},
            {'name':'wind_direction','type':'FLOAT','unit':'deg','desc':'风向'},
            {'name':'humidity','type':'FLOAT','unit':'%','desc':'相对湿度'},
            {'name':'river_flow','type':'FLOAT','unit':'m3/s','desc':'入库流量(水电)'},
            {'name':'water_head','type':'FLOAT','unit':'m','desc':'水头(水电)'},
            {'name':'data_quality','type':'INT','unit':'','desc':'数据质量 0=正常 1=可疑 2=异常 3=缺失'},
        ],
    },
    {
        'id': 'po2',
        'name': '气象要素网格数据集',
        'description': '覆盖宜昌全境的NWP再分析网格气象数据，空间分辨率3kmx3km，时间分辨率1小时。来源ECMWF ERA5 + 中国气象局地面观测站。',
        'time_range': '2023-01 至 2026-12',
        'resolution': '1小时 / 3km网格',
        'formats': ['csv', 'json', 'parquet'],
        'applicable_station_types': ['水力发电', '风力发电', '光伏发电'],
        'fields': [
            {'name':'timestamp','type':'TEXT','unit':'','desc':'时间(YYYY-MM-DD HH:00:00)'},
            {'name':'grid_id','type':'TEXT','unit':'','desc':'网格编码(grid_xxxx_yyyy)'},
            {'name':'grid_lat_center','type':'FLOAT','unit':'deg','desc':'网格中心纬度'},
            {'name':'grid_lon_center','type':'FLOAT','unit':'deg','desc':'网格中心经度'},
            {'name':'forecast_horizon','type':'INT','unit':'h','desc':'预报时效'},
            {'name':'ghi_nwp','type':'FLOAT','unit':'W/m2','desc':'GHI NWP预测值'},
            {'name':'dni_nwp','type':'FLOAT','unit':'W/m2','desc':'DNI NWP预测值'},
            {'name':'dhi_nwp','type':'FLOAT','unit':'W/m2','desc':'DHI NWP预测值'},
            {'name':'temp_2m','type':'FLOAT','unit':'C','desc':'2米气温'},
            {'name':'wind_u_10m','type':'FLOAT','unit':'m/s','desc':'10米U风分量(东向)'},
            {'name':'wind_v_10m','type':'FLOAT','unit':'m/s','desc':'10米V风分量(北向)'},
            {'name':'wind_speed_10m','type':'FLOAT','unit':'m/s','desc':'10米合成风速'},
            {'name':'wind_dir_10m','type':'FLOAT','unit':'deg','desc':'10米风向'},
            {'name':'humidity_2m','type':'FLOAT','unit':'%','desc':'2米相对湿度'},
            {'name':'pressure_msl','type':'FLOAT','unit':'hPa','desc':'海平面气压'},
            {'name':'cloud_cover_total','type':'FLOAT','unit':'','desc':'总云量(0-1)'},
            {'name':'precipitation','type':'FLOAT','unit':'mm/h','desc':'降水量'},
            {'name':'nwp_qc_flag','type':'INT','unit':'','desc':'NWP质量控制标记'},
        ],
    },
    {
        'id': 'po3',
        'name': '地形与地理信息数据集',
        'description': '基于SRTM 30m DEM的地形数据及衍生参数，含各电站点位地形特征、5km缓冲区统计、山体阴影、太阳辐射地形修正系数、土地覆盖及电站间地形相似度矩阵。',
        'time_range': '静态数据 (2024版SRTM)',
        'resolution': '30m / 站点级',
        'formats': ['csv', 'json', 'xlsx'],
        'applicable_station_types': ['水力发电', '风力发电', '光伏发电'],
        'fields': [
            {'name':'station_id','type':'TEXT','unit':'','desc':'电站编码'},
            {'name':'dem_elevation','type':'FLOAT','unit':'m','desc':'DEM提取海拔'},
            {'name':'slope_degree','type':'FLOAT','unit':'deg','desc':'坡度'},
            {'name':'aspect_degree','type':'FLOAT','unit':'deg','desc':'坡向(0=北,180=南)'},
            {'name':'terrain_ruggedness','type':'FLOAT','unit':'','desc':'地形粗糙度(TRI)'},
            {'name':'topographic_position','type':'TEXT','unit':'','desc':'地形位置:山顶/坡地/谷底/平地'},
            {'name':'sky_view_factor','type':'FLOAT','unit':'','desc':'天空可视因子(0-1)'},
            {'name':'hillshade_morning','type':'FLOAT','unit':'','desc':'上午山体阴影(0-1)'},
            {'name':'hillshade_afternoon','type':'FLOAT','unit':'','desc':'下午山体阴影(0-1)'},
            {'name':'buffer5km_dem_mean','type':'FLOAT','unit':'m','desc':'5km平均海拔'},
            {'name':'buffer5km_dem_std','type':'FLOAT','unit':'m','desc':'5km海拔标准差'},
            {'name':'buffer5km_slope_mean','type':'FLOAT','unit':'deg','desc':'5km平均坡度'},
            {'name':'buffer5km_relief','type':'FLOAT','unit':'m','desc':'5km地形起伏度'},
            {'name':'land_cover_type','type':'TEXT','unit':'','desc':'GlobeLand30分类'},
            {'name':'urban_ratio_5km','type':'FLOAT','unit':'','desc':'5km建设用地比例'},
            {'name':'forest_ratio_5km','type':'FLOAT','unit':'','desc':'5km林地比例'},
            {'name':'albedo','type':'FLOAT','unit':'','desc':'地表反照率'},
            {'name':'solar_correction_factor','type':'FLOAT','unit':'','desc':'辐照度地形修正系数'},
            {'name':'annual_solar_potential','type':'FLOAT','unit':'kWh/m2/a','desc':'年太阳辐射潜能'},
            {'name':'composite_similarity','type':'FLOAT','unit':'','desc':'电站间综合地形相似度'},
        ],
    },
]

def _solar_daily(hour, peak=800.0):
    if 6 <= hour <= 18:
        angle = math.pi * (hour - 6) / 12.0
        cloud = np.random.normal(1.0, 0.3)
        return max(0, peak * math.sin(angle) * max(0, cloud))
    return 0.0

def _temp_daily(hour, base=20.0):
    return base + 8.0 * math.sin(math.pi * (hour - 8) / 12.0) + np.random.normal(0, 1.5)

def _wind_daily(hour, base=5.0):
    return abs(base + 1.5 * math.sin(math.pi * (hour - 14) / 12.0) + np.random.normal(0, 1.2))

def generate_po1_rows():
    base_time = datetime(2025, 6, 1, 0, 0, 0)
    rows = []
    station_ids = [s['id'] for s in STATIONS]
    for i in range(24):
        t = base_time + timedelta(minutes=15 * i)
        hour = t.hour + t.minute / 60.0
        ghi = _solar_daily(hour)
        temp = _temp_daily(hour, base=28.0)
        ws = _wind_daily(hour)
        sid = random.choice(station_ids)
        station = next(s for s in STATIONS if s['id'] == sid)
        cap = station['installed_capacity']
        if station['category'] == 'solar':
            power = max(0, ghi * cap * 0.00012 + np.random.normal(0, 5))
            river_flow, water_head = None, None
        elif station['category'] == 'hydro':
            power = cap * (0.3 + 0.6 * abs(math.sin(hour * math.pi / 12))) + np.random.normal(0, cap * 0.02)
            river_flow = 8000 + 6000 * math.sin((hour - 6) * math.pi / 12) + np.random.normal(0, 500)
            water_head = station['altitude'] * 0.6 + np.random.normal(0, 2)
            ghi = None
        else:
            power = max(0, cap * (ws / 15.0) ** 3 * 0.9 + np.random.normal(0, 3))
            river_flow, water_head = None, None
        row = {
            'timestamp': t.strftime('%Y-%m-%d %H:%M:%S'),
            'station_id': sid,
            'active_power': round(power, 2),
            'reactive_power': round(power * (0.05 + 0.1 * random.random()), 2),
            'dc_current': round(power / 480.0, 2) if station['category'] == 'solar' else None,
            'dc_voltage': round(480 + np.random.normal(0, 3), 1) if station['category'] == 'solar' else None,
            'ac_current': round(power / 380.0, 2),
            'ac_voltage': round(380 + np.random.normal(0, 2), 1),
            'power_factor': round(0.85 + 0.1 * random.random(), 3),
            'ghi_measured': round(ghi, 1) if ghi is not None else None,
            'panel_temp': round(temp + 15.0, 1) if station['category'] == 'solar' else None,
            'ambient_temp': round(temp, 1),
            'wind_speed': round(ws, 2),
            'wind_direction': round((45.0 + np.random.normal(0, 30)) % 360, 1),
            'humidity': round(65.0 - 15 * (hour - 6) / 12 + np.random.normal(0, 5), 1),
            'river_flow': round(river_flow, 1) if river_flow is not None else None,
            'water_head': round(water_head, 1) if water_head is not None else None,
            'data_quality': 0 if random.random() > 0.05 else random.randint(1, 3),
        }
        rows.append(row)
    return rows

def generate_po2_rows():
    base_time = datetime(2025, 6, 1, 0, 0, 0)
    rows = []
    grids = [
        ('GRID_1102_3105', 30.75, 111.25),
        ('GRID_1103_3105', 30.75, 111.50),
        ('GRID_1102_3106', 30.50, 111.25),
        ('GRID_1103_3106', 30.50, 111.50),
        ('GRID_1101_3104', 31.00, 110.75),
        ('GRID_1104_3107', 30.25, 111.75),
    ]
    for i in range(12):
        t = base_time + timedelta(hours=i)
        hour = t.hour + t.minute / 60.0
        ghi = _solar_daily(hour)
        temp = _temp_daily(hour, base=26.0)
        ws = _wind_daily(hour, base=4.0)
        gid, glat, glon = random.choice(grids)
        row = {
            'timestamp': t.strftime('%Y-%m-%d %H:00:00'),
            'grid_id': gid,
            'grid_lat_center': glat,
            'grid_lon_center': glon,
            'forecast_horizon': random.choice([0, 1, 3, 6, 12]),
            'ghi_nwp': round(ghi * (0.9 + 0.2 * random.random()), 1),
            'dni_nwp': round(ghi * (0.75 + 0.15 * random.random()), 1),
            'dhi_nwp': round(ghi * (0.15 + 0.1 * random.random()), 1),
            'temp_2m': round(temp, 1),
            'wind_u_10m': round(ws * math.cos(random.uniform(0, 2 * math.pi)), 2),
            'wind_v_10m': round(ws * math.sin(random.uniform(0, 2 * math.pi)), 2),
            'wind_speed_10m': round(ws, 2),
            'wind_dir_10m': round(45 + np.random.uniform(-30, 30), 1),
            'humidity_2m': round(60 + np.random.normal(0, 8), 1),
            'pressure_msl': round(1013.0 + np.random.normal(0, 3), 1),
            'cloud_cover_total': round(max(0, min(1, 1 - ghi / 800.0 + np.random.uniform(-0.15, 0.15))), 2),
            'precipitation': round(max(0, np.random.exponential(0.3)), 1),
            'nwp_qc_flag': 0 if random.random() > 0.08 else random.randint(1, 2),
        }
        rows.append(row)
    return rows

def generate_po3_rows():
    land_types = ['林地', '耕地', '草地', '建设用地', '水体', '灌丛', '裸地']
    topo_positions = ['山顶', '坡地', '谷底', '平地']
    rows = []
    for s in STATIONS:
        is_mountain = s['zone'] == '西部山区'
        is_plain = s['zone'] == '东部平原'
        elev = s['altitude'] + np.random.normal(0, 15)
        slope = np.random.normal(25, 8) if is_mountain else (np.random.normal(8, 3) if is_plain else np.random.normal(15, 5))
        slope = max(0, slope)
        aspect = np.random.uniform(0, 360)
        forest_r = 0.6 + np.random.uniform(-0.2, 0.2) if is_mountain else 0.2 + np.random.uniform(-0.1, 0.1)
        urban_r = 0.02 + np.random.uniform(0, 0.05) if is_plain else 0.0
        row = {
            'station_id': s['id'],
            'dem_elevation': round(elev, 1),
            'slope_degree': round(slope, 1),
            'aspect_degree': round(aspect, 1),
            'terrain_ruggedness': round(slope * 0.8 + np.random.uniform(0, 3), 2),
            'topographic_position': random.choice(topo_positions),
            'sky_view_factor': round(0.7 + np.random.uniform(-0.2, 0.3), 3),
            'hillshade_morning': round(0.3 + np.random.uniform(0, 0.7), 3),
            'hillshade_afternoon': round(0.3 + np.random.uniform(0, 0.7), 3),
            'buffer5km_dem_mean': round(elev + np.random.normal(0, 50), 1),
            'buffer5km_dem_std': round(30 + np.random.uniform(0, 80) if is_mountain else 5 + np.random.uniform(0, 15), 1),
            'buffer5km_slope_mean': round(slope * 0.9 + np.random.uniform(0, 2), 1),
            'buffer5km_relief': round(80 + np.random.uniform(0, 120) if is_mountain else 10 + np.random.uniform(0, 30), 1),
            'land_cover_type': random.choice(land_types),
            'urban_ratio_5km': round(urban_r, 3),
            'forest_ratio_5km': round(forest_r, 3),
            'albedo': round(0.15 + np.random.uniform(-0.05, 0.10), 2),
            'solar_correction_factor': round(0.85 + np.random.uniform(0, 0.15), 3),
            'annual_solar_potential': round(1200 + np.random.uniform(-200, 200), 1),
            'composite_similarity': None,
        }
        rows.append(row)
    for i, r in enumerate(rows):
        r['composite_similarity'] = 1.0 if i == 0 else round(0.3 + 0.7 * random.random(), 3)
    return rows


def main():
    mock_data = {
        'po1': generate_po1_rows(),
        'po2': generate_po2_rows(),
        'po3': generate_po3_rows(),
    }

    stations_path = os.path.join(DATA_DIR, 'stations.json')
    with open(stations_path, 'w', encoding='utf-8') as f:
        json.dump(STATIONS, f, ensure_ascii=False, indent=2)
    print(f'[OK] stations.json ({len(STATIONS)} stations)')

    datasets_path = os.path.join(DATA_DIR, 'datasets.json')
    with open(datasets_path, 'w', encoding='utf-8') as f:
        json.dump(DATASETS, f, ensure_ascii=False, indent=2)
    print(f'[OK] datasets.json ({len(DATASETS)} datasets)')

    mock_path = os.path.join(DATA_DIR, 'mock_row_data.json')
    with open(mock_path, 'w', encoding='utf-8') as f:
        json.dump(mock_data, f, ensure_ascii=False, indent=2)
    po1_rows = len(mock_data['po1'])
    po2_rows = len(mock_data['po2'])
    po3_rows = len(mock_data['po3'])
    print(f'[OK] mock_row_data.json (po1:{po1_rows} po2:{po2_rows} po3:{po3_rows})')

if __name__ == '__main__':
    main()
