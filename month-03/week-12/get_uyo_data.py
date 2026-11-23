import geopandas as gpd
import rasterio
import planetary_computer
from pystac_client import Client
from rasterio.windows import Window

boundary = gpd.read_file("uyo_lga_boundary_utm32n.gpkg", layer="uyo_lga_boundary_utm32n")
boundary = boundary[boundary.geom_type == "Polygon"]
minx, miny, maxx, maxy = boundary.to_crs(epsg=4326).total_bounds


def crop(src, bounds):
    left, bottom, right, top = bounds
    row_a, col_a = src.index(left, top)
    row_b, col_b = src.index(right, bottom)
    col_a, row_a = max(col_a, 0), max(row_a, 0)
    col_b, row_b = min(col_b, src.width - 1), min(row_b, src.height - 1)
    window = Window(col_a, row_a, col_b - col_a + 1, row_b - row_a + 1)
    data = src.read(1, window=window)
    profile = src.profile
    profile.pop("blockxsize", None)
    profile.pop("blockysize", None)
    profile.update(
        driver="GTiff", tiled=False, count=1, width=int(window.width),
        height=int(window.height), transform=src.window_transform(window),
    )
    return data, profile


dem_url = (
    "https://copernicus-dem-30m.s3.amazonaws.com/"
    "Copernicus_DSM_COG_10_N05_00_E007_00_DEM/Copernicus_DSM_COG_10_N05_00_E007_00_DEM.tif"
)
with rasterio.open(dem_url) as src:
    b = src.bounds
    area = (max(minx, b.left), max(miny, b.bottom), min(maxx, b.right), min(maxy, b.top))
    data, profile = crop(src, area)
with rasterio.open("data/raw/uyo_dem.tif", "w", **profile) as dst:
    dst.write(data, 1)
print("DEM saved:", data.shape)

catalog = Client.open(
    "https://planetarycomputer.microsoft.com/api/stac/v1",
    modifier=planetary_computer.sign_inplace,
)
search = catalog.search(
    collections=["landsat-c2-l2"],
    bbox=[minx, miny, maxx, maxy],
    datetime="2025-12-01/2026-02-28",
    query={"eo:cloud_cover": {"lt": 30}},
)
items = sorted(search.items(), key=lambda i: i.properties["eo:cloud_cover"])
print("Scenes found:", len(items))
for item in items[:8]:
    print(item.id, item.datetime.date(), item.properties["eo:cloud_cover"])

chosen = None
for item in items:
    try:
        for key, out in [("red", "data/raw/uyo_red_b4.tif"), ("nir08", "data/raw/uyo_nir_b5.tif")]:
            with rasterio.open(item.assets[key].href) as src:
                bounds = boundary.to_crs(src.crs).total_bounds
                data, profile = crop(src, bounds)
            with rasterio.open(out, "w", **profile) as dst:
                dst.write(data, 1)
        chosen = item
        break
    except Exception as error:
        print("Skipped", item.id, "-", error)
if chosen is None:
    raise SystemExit("No usable Landsat scene found")

cloud = chosen.properties["eo:cloud_cover"]
day = chosen.datetime.date()
line = (
    f"Scene {chosen.id}, acquired {day}, scene-wide cloud cover {cloud:.1f}%, "
    "Landsat Collection 2 Level-2 surface reflectance, bands 4 (red) and 5 (NIR)."
)
with open("data/raw/uyo_scene_line.txt", "w") as f:
    f.write("- " + line + "\n")
with open("data-notes.md", "a") as f:
    f.write("\n## Week 12 rasters (not committed)\n")
    f.write("- DEM: Copernicus DEM GLO-30, tile N05 E007 (AWS open data), cropped to Uyo LGA: data/raw/uyo_dem.tif.\n")
    f.write("- " + line + " From Microsoft Planetary Computer, cropped to Uyo LGA: data/raw/uyo_red_b4.tif and data/raw/uyo_nir_b5.tif.\n")
print(line)
