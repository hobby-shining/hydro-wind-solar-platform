
import arcpy, os, csv

workspace = r"E:\Users\59278\Documents\试验1\DEM_Data"
arcpy.env.workspace = workspace
arcpy.env.overwriteOutput = True
arcpy.CheckOutExtension("Spatial")

# ======== Step 4: Create station points and extract values ========
print("=== Creating Station Points ===")

# Yichang PV station locations (representative coordinates for 3 zones)
stations = [
    ["ZG_001", "秭归茅坪光伏站", 110.98, 30.83, "西部山区"],
    ["ZG_002", "秭归沙镇溪光伏站", 110.62, 30.96, "西部山区"],
    ["YL_001", "夷陵光伏站", 111.32, 30.77, "中部丘陵"],
    ["YL_002", "夷陵龙泉光伏站", 111.48, 30.73, "中部丘陵"],
    ["YD_001", "宜都光伏站", 111.45, 30.38, "中部丘陵"],
    ["DY_001", "当阳光伏站", 111.79, 30.82, "东部平原"],
    ["DY_002", "当阳半月光伏站", 111.89, 30.68, "东部平原"],
    ["ZJ_001", "枝江光伏站", 111.76, 30.42, "东部平原"],
]

# Create feature class
station_fc = workspace + "\\stations.gdb\\station_points"
gdb = workspace + "\\stations.gdb"
if not arcpy.Exists(gdb):
    arcpy.management.CreateFileGDB(workspace, "stations.gdb")

if arcpy.Exists(station_fc):
    arcpy.management.Delete(station_fc)

arcpy.management.CreateFeatureclass(gdb, "station_points", "POINT", spatial_reference=4326)
# Add fields
arcpy.management.AddField(station_fc, "station_id", "TEXT", field_length=20)
arcpy.management.AddField(station_fc, "station_name", "TEXT", field_length=50)
arcpy.management.AddField(station_fc, "zone", "TEXT", field_length=20)

# Insert points
with arcpy.da.InsertCursor(station_fc, ["SHAPE@", "station_id", "station_name", "zone"]) as cursor:
    for s in stations:
        point = arcpy.Point(s[2], s[3])
        cursor.insertRow([point, s[0], s[1], s[4]])

print(f"Created {len(stations)} station points")

# ======== Step 5: Extract values to points ========
print("\n=== Extracting Raster Values to Points ===")

# List all rasters to extract
rasters = [
    ["dem_fill.tif", "dem_elevation"],
    ["slope_deg.tif", "slope_degree"],
    ["aspect_deg.tif", "aspect_degree"],
    ["hillshade_morning.tif", "hillshade_morning"],
    ["hillshade_afternoon.tif", "hillshade_afternoon"],
    ["tri.tif", "terrain_ruggedness"],
    ["dem_5km_mean.tif", "buffer5km_dem_mean"],
    ["dem_5km_std.tif", "buffer5km_dem_std"],
    ["slope_5km_mean.tif", "buffer5km_slope_mean"],
    ["solar_correction_factor.tif", "solar_correction_factor"],
]

for raster, field_name in rasters:
    raster_path = workspace + "\\" + raster
    if arcpy.Exists(raster_path):
        try:
            arcpy.management.AddField(station_fc, field_name, "DOUBLE")
        except:
            pass  # field might already exist
        arcpy.sa.ExtractMultiValuesToPoints(station_fc, [[raster_path, field_name]], "NONE")
        print(f"  Extracted: {field_name}")

# ======== Step 6: Buffer 5km and zonal statistics ========
print("\n=== 5km Buffer + Zonal Statistics ===")

buffer_fc = workspace + "\\stations.gdb\\station_5km_buffer"
if arcpy.Exists(buffer_fc):
    arcpy.management.Delete(buffer_fc)

arcpy.analysis.Buffer(station_fc, buffer_fc, "5 kilometers")

# Zonal stats for relief (max - min elevation in 5km)
zonal_relief = workspace + "\\zonal_relief.dbf"
arcpy.sa.ZonalStatisticsAsTable(buffer_fc, "station_id", 
    workspace + "\\dem_fill.tif", zonal_relief, "NODATA", "RANGE")
print("  Zonal relief calculated")

# Also calculate aspect and slope distribution
# For aspect: count of south-facing cells (135-225 degrees) as sky view proxy
aspect_raster = arcpy.sa.Raster(workspace + "\\aspect_deg.tif")
south_facing = arcpy.sa.Con((aspect_raster > 135) & (aspect_raster < 225), 1, 0)
zonal_south = workspace + "\\zonal_south_facing.dbf"
arcpy.sa.ZonalStatisticsAsTable(buffer_fc, "station_id", south_facing, 
    zonal_south, "NODATA", "MEAN")
print("  South-facing ratio calculated")

# ======== Step 7: Export to CSV ========
print("\n=== Exporting Results to CSV ===")

csv_path = workspace + "\\station_topography.csv"
fields = ["station_id", "station_name", "zone", "dem_elevation", "slope_degree",
    "aspect_degree", "hillshade_morning", "hillshade_afternoon",
    "terrain_ruggedness", "buffer5km_dem_mean", "buffer5km_dem_std",
    "buffer5km_slope_mean", "solar_correction_factor"]

with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(fields)
    with arcpy.da.SearchCursor(station_fc, fields) as cursor:
        for row in cursor:
            writer.writerow(row)

print(f"Saved: {csv_path}")

# Verify
import pandas as pd
df = pd.read_csv(csv_path, encoding="utf-8-sig")
print(f"\n=== Station Summary ===")
for _, row in df.iterrows():
    print(f"  {row['station_id']:8s} {row['station_name']:10s} "
          f"elev={row['dem_elevation']:.0f}m slope={row['slope_degree']:.1f}deg "
          f"zone={row['zone']}")

print(f"\n=== CSV Stats ===")
print(f"  Stations: {len(df)}")
print(f"  Elevation range: {df['dem_elevation'].min():.0f} - {df['dem_elevation'].max():.0f} m")
print(f"  Slope range: {df['slope_degree'].min():.1f} - {df['slope_degree'].max():.1f} deg")
print(f"  DEM 5km std range: {df['buffer5km_dem_std'].min():.0f} - {df['buffer5km_dem_std'].max():.0f}")
