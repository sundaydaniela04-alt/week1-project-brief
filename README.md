# Daniela Sunday, Pod 3

# Uyo Flood Exposure Mapping

Which wards in Uyo LGA, Akwa Ibom State, fall within 500 metres of a mapped river or stream, and how does each ward's exposed area compare, to identify which wards should be prioritised for flood mitigation planning?

Built over twelve months (September 2026 to August 2027) with GeoDev Lab Africa, Cohort One.

Kindly see the [project brief](docs/01-project-brief.md) for more details.

## The answer, in one line
Using OpenStreetMap alone, the only mapped river lies about 1,924 m outside Uyo LGA, so a 500 m buffer cannot answer the question (see [month-1-summary.md](month-1-summary.md)). After mentor feedback I replaced it with HydroRIVERS: 40 river reaches (61.2 km) fall inside Uyo LGA, and about 60.6 sq km of the 186.5 sq km LGA (32.5%) lies within 500 m of a mapped river. HydroRIVERS only maps larger rivers, so smaller streams are not included.

## What we covered in Month 1
- [Week 1: Project brief](docs/01-project-brief.md)
- [Week 2: Data notes](docs/02-data-notes.md)
- [Week 3: Data preparation](docs/03-data-preparation.md)
- [Week 4: Month 1 summary](month-1-summary.md)

## Study area map
Week 4 (OpenStreetMap only): the single mapped river lies outside the LGA.

![Week 4: OSM river buffer vs Uyo LGA boundary](river_buffer_map.png)

Follow-up (HydroRIVERS): river reaches inside the LGA with a 500 m buffer.

![HydroRIVERS 500 m buffer vs Uyo LGA boundary](hydrorivers_buffer_map.png)

## Month 2: development environment and early Python

Week 5: set up Python, VS Code and the terminal. hello.py runs.

Week 6: set up the project with uv and added pandas. check.py prints the pandas version.

Week 7: analyse.py reads wards.csv, converts each area and classifies each ward.

Week 8: inspect_data.py summarises river length (LENGTH_KM) and catchment area (CATCH_SKM) in uyo_rivers.csv, my HydroRIVERS data for Uyo LGA.

Week 9: summary.py splits the analysis into read_rows, clean_values and summarise, and summarise_all runs on LENGTH_KM and CATCH_SKM in uyo_rivers.csv. 

Follow-up on mentor feedback: the OSM data had only one river, outside Uyo LGA. I replaced it with HydroRIVERS (HydroSHEDS). 40 river reaches (61.2 km) fall inside Uyo LGA, and about 60.6 sq km of the 186.5 sq km LGA (32.5%) lies within 500 m of a mapped river. HydroRIVERS only maps rivers with a catchment of at least 10 sq km, so this is a minimum. See hydrorivers_buffer_map.png. I also corrected the legend on river_buffer_map.png.

### Month 2 reflection

This month I learned that Python is strict about spaces at the start of a line, and a line at the wrong level gives the wrong answer, like count 1 instead of 40. I also learned that a small typing mistake, like an extra dot after summary.py, can stop a command from working. Spaces and indentation are still the fuzziest idea for me, because I am not always sure how far in a line should go inside a function or a loop. My capstone shows that there are 40 river reaches in Uyo LGA, with lengths from 0.46 km to 11.45 km.


## Month 3: geospatial Python and automation

Everything for this month is in [`month-03/`](month-03/). The [Month 3 README](month-03/README.md) explains the Week 14 pipeline, its inputs, outputs and limitations.
- Week 10: GeoPandas. Loaded, checked, joined and mapped my Uyo LGA boundary in code. ([folder](month-03/week-10/))
    - Bounds check: the Uyo LGA boundary (EPSG:32632, x 366,311 to 393,038, y 539,149 to 564,222) sits where I expect Uyo to be, and the clipped waterways layer is empty (0 features), which fits the data gap from Week 4.
    - Join check: joining wards.csv to the wards layer matched 4 of 12 wards on the first try and still 4 of 12 after cleaning names (strip, uppercase, hyphen to space). Cleaning did not help because wards.csv only has data for 4 wards, so the other 8 have no match. I checked the match count before and after cleaning to find this.

- Week 11: CRS and spatial operations. Reprojected to EPSG:32632 and measured the Uyo LGA area, river length, river reaches per 5 km grid cell and the area within 500 m of a river. ([folder](month-03/week-11/))

- Week 12: Rasters. Computed NDVI for Uyo LGA and summarised it per 5 km grid cell. ([folder](month-03/week-12/))
- Week 13: Batch processing. batch_convert.py converts every LGA facility CSV in a folder to a GeoPackage of points and logs each run. egbeda.csv uses different column names (facility, lat, lon), so I rename them in code and leave the raw file untouched. ([folder](month-03/week-13/))
- Week 13: Batch processing. my_batch.py processes every GeoPackage layer in a folder and reprojects it to UTM, and logs each run. ([folder](month-03/week-13/))

- Week 14: Pipeline. One command builds health facility reach, river distance, elevation and NDVI indicators for Uyo area grid cells. ([folder](month-03/week-14/))

### Month 3 reflection
The idea that finally clicked this month is that a script that runs is not the same as a script that is right. My Week 10 join matched only 4 of 12 wards without any error, and in Week 13 a broken file only showed up because I logged it, so now my pipeline logs a warning when a result looks wrong. Putting my functions in one module and letting try and except keep a batch going made my code feel like a tool I can reuse instead of a one-off script. What is still fuzzy is choosing and checking the right coordinate system and building good indicators when the data is thin. My pipeline shows that 7 of my 19 cells contain no health facility and that some cells fall outside my elevation raster, so it describes access to care but cannot yet say how exposed each place is to flooding.
