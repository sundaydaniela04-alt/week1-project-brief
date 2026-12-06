# Month 3: Geospatial Python and automation

## The question
Which 5 km grid cells in Uyo LGA, Akwa Ibom, lie within 500 m of a mapped river, and how green and how high are they?

## What the pipeline does
Five stages (load, prepare, analyse, check, export) built from reusable functions in `month-03/week-14/ward_tools.py`. The full pipeline is still being finished.

## How to run
From the repository root: `uv run month-03/week-14/pipeline.py` (in progress).

## Inputs
| File | Source | Notes |
|---|---|---|
| data/processed/uyo_reach_500m.gpkg | Built in Weeks 11 and 12 from OSM rivers | 19 grid cells, EPSG:32632 |
| data/raw/uyo_dem.tif | Week 12 teaching DEM | elevation raster |

## Outputs
In progress.

## Findings
In progress.

## Limitations
The only mapped river lies outside the LGA, so river-based indicators are weak.

## Weekly work
- [Week 10](week-10/) GeoPandas
- [Week 11](week-11/) CRS and spatial operations
- [Week 12](week-12/) Rasters
- [Week 13](week-13/) Batch processing
- [Week 14](week-14/) Pipeline
