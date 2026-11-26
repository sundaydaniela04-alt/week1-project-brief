# Week 12: Rasters with Rasterio

## What is in this folder
- Nine guided scripts: inspect_raster.py, read_values.py, pixel_coords.py, sample_points.py, ndvi.py, plot_raster.py, clip_raster.py, zonal_stats.py and reproject_raster.py. They use the Ibadan North teaching DEM and Landsat bands.
- ndvi_map.png is the output of plot_raster.py.
- get_uyo_data.py downloads and crops a DEM and a Landsat scene for my own area, Uyo LGA.
- Challenge scripts on my own Uyo data: my_inspect.py, my_index.py and my_zonal.py.
- my_map.png is my NDVI map, and my_zonal_ndvi.csv holds the mean NDVI per 5 km grid cell.
- No raster files are committed. data-notes.md in the main folder says where each raster came from.

## How to run
From the repository root, run each script with uv run, for example: uv run month-03/week-12/my_index.py
Run get_uyo_data.py first, then my_inspect.py, my_index.py and my_zonal.py in that order.

## What I found
- Scene LC09_L2SP_188056_20251206_02_T1, acquired 2025-12-06, scene-wide cloud cover 22.9%, Landsat Collection 2 Level-2 surface reflectance, bands 4 (red) and 5 (NIR).
- my_inspect.py: width times resolution is 0.205556 and right minus left is 0.205556, so they agree.
- Mean NDVI per 5 km grid cell ranges from 0.49 (cell 10) to 0.79 (cell 17). The correlation with the share of each cell within 500 m of a river is -0.26 across 19 cells, so there is no strong link between greenness and river proximity at this scale.

## What went wrong
- read_values.py first printed a smallest value of -9999.0. That is the nodata value, not a real elevation. Reading with masked=True gave the real smallest value, 138.9 m.
- My first NDVI run on Uyo gave a maximum of 1.744, which is impossible because NDVI must stay between -1 and 1. Some cells had negative reflectance after scaling. I now leave those cells out of the calculation, and the range is back inside -1 to 1.

## Limitation of my method
Cloud cover is reported for the whole Landsat scene, not just Uyo, so some cloud or haze can still sit over my area and lower the NDVI there. Also, one 30 m pixel is too coarse to show small streams or gardens.
