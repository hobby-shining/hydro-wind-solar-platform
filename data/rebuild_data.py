# -*- coding: utf-8 -*-
import json, os, random, math
import numpy as np
from datetime import datetime, timedelta

DATA_DIR = r'E:\水风光数据平台\static\data'
os.makedirs(DATA_DIR, exist_ok=True)
random.seed(42)
np.random.seed(42)

STATIONS = [
    {"id":"SX_001","name":"三峡水电站","type":"水力发电","category":"hydro","zone":"西部山区","latitude":30.7833,"longitude":110.2333,"altitude":175.0,"installed_capacity":22500,"description":"长江三峡工程，世界最大水电站"},
    {"id":"GZB_001","name":"葛洲坝水电站","type":"水力发电","category":"hydro","zone":"中部丘陵","latitude":30.6833,"longitude":111.2833,"altitude":66.0,"installed_capacity":2715,"description":"长江干流反调节水库"},
    {"id":"QJ_001","name":"清江隔河岩水电站","type":"水力发电","category":"hydro","zone":"西部山区","latitude":30.4333,"longitude":111.0833,"altitude":200.0,"installed_capacity":1200,"description":"清江流域梯级龙头电站"},
    {"id":"QJ_002","name":"清江高坝洲水电站","type":"水力发电","category":"hydro","zone":"中部丘陵","latitude":30.3500,"longitude":111.3333,"altitude":80.0,"installed_capacity":252,"description":"清江最下游反调节电站"},
    {"id":"XLD_001","name":"溪洛渡水电站","type":"水力发电","category":"hydro","zone":"西部山区","latitude":28.2333,"longitude":103.6167,"altitude":600.0,"installed_capacity":13860,"description":"金沙江下游巨型水电站"},
    {"id":"WF_001","name":"百里荒风电场","type":"风力发电","category":"wind","zone":"西部山区","latitude":30.7500,"longitude":110.8500,"altitude":1200.0,"installed_capacity":99,"description":"宜昌首个高山风电场，年均风速6.2m/s"},
    {"id":"WF_002","name":"大老岭风电场","type":"风力发电","category":"wind","zone":"西部山区","latitude":30.8833,"longitude":110.7000,"altitude":1450.0,"installed_capacity":80,"description":"西陵峡口高山风电场"},
    {"id":"WF_003","name":"宜都宋山风电场","type":"风力发电","category":"wind","zone":"中部丘陵","latitude":30.3167,"longitude":111.3167,"altitude":380.0,"installed_capacity":50,"description":"长江南岸丘陵风电场"},
    {"id":"WF_004","name":"当阳风电场","type":"风力发电","category":"wind","zone":"东部平原","latitude":30.7500,"longitude":111.8333,"altitude":90.0,"installed_capacity":60,"description":"江汉平原边缘滩涂风电场"},
    {"id":"WF_005","name":"枝江百里洲风电场","type":"风力发电","category":"wind","zone":"东部平原","latitude":30.4000,"longitude":111.7833,"altitude":35.0,"installed_capacity":48,"description":"长江江心洲低风速分散式风电"},
    {"id":"ZG_001","name":"秭归茅坪光伏站","type":"光伏发电","category":"solar","zone":"西部山区","latitude":30.8300,"longitude":110.9800,"altitude":950.0,"installed_capacity":50,"description":"西部山区·分布式山地光伏（海拔850-1200m，坡度25-40°）"},
    {"id":"ZG_002","name":"秭归沙镇溪光伏站","type":"光伏发电","category":"solar","zone":"西部山区","latitude":30.9600,"longitude":110.6200,"altitude":1100.0,"installed_capacity":40,"description":"西部山区·分布式山地光伏（海拔850-1200m，坡度25-40°）"},
    {"id":"YL_001","name":"夷陵光伏站","type":"光伏发电","category":"solar","zone":"中部丘陵","latitude":30.7700,"longitude":111.3200,"altitude":250.0,"installed_capacity":80,"description":"中部丘陵·集中式山丘光伏（海拔100-350m，缓坡）"},
    {"id":"YL_002","name":"夷陵龙泉光伏站","type":"光伏发电","category":"solar","zone":"中部丘陵","latitude":30.7300,"longitude":111.4800,"altitude":180.0,"installed_capacity":30,"description":"中部丘陵·集中式山丘光伏（海拔100-350m，缓坡）"},
    {"id":"YD_001","name":"宜都光伏站","type":"光伏发电","category":"solar","zone":"中部丘陵","latitude":30.3800,"longitude":111.4500,"altitude":150.0,"installed_capacity":60,"description":"中部丘陵·集中式山丘光伏（海拔100-350m，缓坡）"},
    {"id":"DY_001","name":"当阳光伏站","type":"光伏发电","category":"solar","zone":"东部平原","latitude":30.8200,"longitude":111.7900,"altitude":65.0,"installed_capacity":100,"description":"东部平原·大型平原光伏电站（海拔40-80m，地势平坦）"},
    {"id":"DY_002","name":"当阳半月光伏站","type":"光伏发电","category":"solar","zone":"东部平原","latitude":30.6800,"longitude":111.8900,"altitude":55.0,"installed_capacity":45,"description":"东部平原·大型平原光伏电站（海拔40-80m，地势平坦）"},
    {"id":"ZJ_001","name":"枝江光伏站","type":"光伏发电","category":"solar","zone":"东部平原","latitude":30.4200,"longitude":111.7600,"altitude":45.0,"installed_capacity":55,"description":"东部平原·大型平原光伏电站（海拔40-80m，地势平坦）"},
]

print(f"[STEP1] {len(STATIONS)} stations defined")
