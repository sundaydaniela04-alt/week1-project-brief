import geopandas as gpd
import numpy as np
import rasterio
from rasterio.mask import mask

boundary = gpd.read_file("uyo_lga_boundary_utm32n.gpkg", layer="uyo_lga_boundary_utm32n")
boundary = boundary[boundary.geom_type == "Polygon"].to_crs(epsg=32632)
grid = gpd.read_file("data/processed/uyo_grid_counts.gpkg", layer="grid").to_crs(epsg=32632)
cells = gpd.clip(grid, boundary)
cells = cells[cells.geom_type.isin(["Polygon", "MultiPolygon"])].copy().reset_index(drop=True)

means = []
with rasterio.open("data/processed/uyo_ndvi.tif") as src:
    for geom in cells.to_crs(src.crs).geometry:
        values, _ = mask(src, [geom], crop=True, filled=False)
        good = values.compressed()
        good = good[good != -9999]
        means.append(float(good.mean()) if len(good) > 0 else np.nan)
cells["mean_ndvi"] = np.round(means, 3)

reach = gpd.read_file("data/processed/uyo_reach_500m.gpkg", layer="uyo_reach_500m")
cells = cells.merge(reach[["cell_id", "near_pct"]], on="cell_id", how="left")
out = cells[["cell_id", "mean_ndvi", "near_pct"]]
print(out)
out.to_csv("month-03/week-12/my_zonal_ndvi.csv", index=False)

corr = cells["mean_ndvi"].corr(cells["near_pct"])
low = cells.loc[cells["mean_ndvi"].idxmin()]
high = cells.loc[cells["mean_ndvi"].idxmax()]
if corr > 0.3:
    meaning = "greener cells tend to be closer to rivers"
elif corr < -0.3:
    meaning = "cells with more land near rivers tend to be less green"
else:
    meaning = "there is no strong link between greenness and river proximity at this scale"
line = (
    f"- Mean NDVI per 5 km grid cell ranges from {low['mean_ndvi']:.2f} (cell {int(low['cell_id'])}) "
    f"to {high['mean_ndvi']:.2f} (cell {int(high['cell_id'])}). The correlation with the share of each cell "
    f"within 500 m of a river is {corr:.2f} across {len(cells)} cells, so {meaning}."
)
with open("month-03/week-12/zonal_line.txt", "w") as f:
    f.write(line + "\n")
print(line)
