# Month 3: Geospatial Python and automation

## The question
Which 5 km grid cells in Uyo LGA, Akwa Ibom State, are furthest from a mapped river reach, and how do their elevation and greenness compare?

## What the pipeline does
Five stages (load, prepare, analyse, check, export) in `week-14/pipeline.py`, using reusable functions in `week-14/ward_tools.py`. For each of the 19 grid cells it computes: river points inside the cell, distance to the nearest river reach (km), percentage of the cell beyond 2 km of a river reach, mean elevation from the DEM and mean NDVI. All measurement is in EPSG:32632 (UTM 32N).

## How to run it
1. Clone the repository and run `uv sync` to install the environment.
2. Put the input files in place (see `data-notes.md` for sources).
3. From the repository root: `uv run month-03/week-14/pipeline.py`

## Inputs
| File | Source | Notes |
|---|---|---|
| data/processed/uyo_reach_500m.gpkg | Built in Weeks 11 and 12 | 19 grid cells of 5 km, EPSG:32632 |
| data/processed/uyo_hydrorivers.gpkg | HydroRIVERS | river reaches used to make one point per reach |
| data/raw/uyo_dem.tif | Week 12 DEM | elevation raster |
| data/processed/uyo_ndvi.tif | Computed in Week 12 from Landsat bands 4 and 5 | NDVI raster |

## Outputs
| File | What it holds |
|---|---|
| week-14/outputs/cell_indicators.gpkg | cells with all indicators |
| week-14/outputs/cell_indicators.csv | the same table without geometry |
| week-14/outputs/river_reach_map.png | map of the share of each cell beyond 2 km of a river reach, with legend |
| week-14/outputs/pipeline.log | log of the latest run |

## Findings
Across 19 cells, 39 river points were counted and the nearest river reach is between 0.22 and 4.73 km from each cell centre. On average 32.5% of a cell lies more than 2 km from a river reach, and 2 cells are entirely beyond 2 km. Mean elevation is 58.9 m and mean NDVI is 0.647 across the cells with data.

## Limitations
The river points are one point per HydroRIVERS reach, not real facilities, so reach is about rivers only. The cells are a regular grid with numeric ids, so there is no table joined by name. 4 cells have no elevation value and 0 have no NDVI value because the rasters do not cover them, and the check logs a warning for this. HydroRIVERS is coarse and misses small streams.

## Weekly work
- [Week 10](week-10/) GeoPandas
- [Week 11](week-11/) CRS and spatial operations
- [Week 12](week-12/) Rasters
- [Week 13](week-13/) Batch processing
- [Week 14](week-14/) Pipeline
