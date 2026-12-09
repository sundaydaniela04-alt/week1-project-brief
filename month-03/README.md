# Month 3: Geospatial Python and automation

## The question
Which 5 km grid cells around Uyo, Akwa Ibom State, are furthest from a health facility, and how close are they to a mapped river, how high and how green?

## What the pipeline does
Five stages (load, prepare, analyse, check, export) in `week-14/pipeline.py`, using reusable functions in `week-14/ward_tools.py`. For each of the 19 grid cells it computes: health facilities inside the cell, distance to the nearest facility (km), percentage of the cell beyond 2 km of any facility, distance to the nearest river reach (km), mean elevation and mean NDVI. All measurement is in EPSG:32632 (UTM 32N).

## How to run it
1. Clone the repository and run `uv sync` to install the environment.
2. Put the input files in place (see `data-notes.md` for sources).
3. From the repository root: `uv run month-03/week-14/pipeline.py`

## Inputs
| File | Source | Notes |
|---|---|---|
| data/processed/uyo_reach_500m.gpkg | Built in Weeks 11 and 12 | 19 grid cells of 5 km, EPSG:32632 |
| data/raw/uyo_health_facilities.csv | GRID3 NGA Health Facilities v2.0, filtered to the grid cells (accessed Dec 2026) | 90 facilities; type column holds ownership type |
| data/processed/uyo_hydrorivers.gpkg | HydroRIVERS | one point per river reach for river distance |
| data/raw/uyo_dem.tif | Week 12 DEM | elevation raster |
| data/processed/uyo_ndvi.tif | Computed in Week 12 from Landsat bands 4 and 5 | NDVI raster |

## Outputs
| File | What it holds |
|---|---|
| week-14/outputs/cell_indicators.gpkg | cells with all indicators |
| week-14/outputs/cell_indicators.csv | the same table without geometry |
| week-14/outputs/facility_reach_map.png | map of the share of each cell beyond 2 km of a facility, with facility points and a legend |
| week-14/outputs/pipeline.log | log of the latest run, including the checks |

## Findings
90 health facilities fall inside the 19 cells, and 7 of 19 cells contain none. The nearest facility to a cell centre is 2.32 km away on average and up to 10.58 km away (cell 6). On average 34.5% of a cell lies more than 2 km from any facility, and 4 cells are entirely beyond 2 km. The nearest river reach is between 0.22 and 4.73 km from cell centres. Mean elevation is 58.9 m (4 cells have no value) and mean NDVI is 0.647.

## Limitations
My Week 1 brief asked about wards, but I could not find ward boundaries for Uyo LGA, so the pipeline uses 5 km grid cells, and no table is joined by name. The 5 km grid extends past the LGA, so some facilities are in neighbouring LGAs. Distances are straight lines from cell centres, not travel time. The GRID3 register may be incomplete or out of date. 4 cells have no elevation value because the DEM does not cover them, and the pipeline logs a warning. HydroRIVERS is coarse and misses small streams. Facility reach describes access to care, not flood exposure itself.

## Weekly work
- [Week 10](week-10/) GeoPandas
- [Week 11](week-11/) CRS and spatial operations
- [Week 12](week-12/) Rasters
- [Week 13](week-13/) Batch processing
- [Week 14](week-14/) Pipeline
