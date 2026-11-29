# Week 13: Batch processing

## What is in this folder
- paths_demo.py, batch_convert.py: guided scripts (batch_convert.py converts every LGA facility CSV to a GeoPackage of points)
- batch_summary.csv, batch_run.log: outputs of batch_convert.py
- my_batch.py: my own batch script, reprojects every GeoPackage in data/raw/uyo_layers/ to EPSG:32632
- my_batch_summary.csv, my_batch_run.log: outputs of my_batch.py

## How to run
From the repository root:
    uv run month-03/week-13/batch_convert.py
    uv run month-03/week-13/my_batch.py

## What I found
batch_convert.py converted 5 of 6 LGA files on the first run. The second run skipped them (safe to run twice). my_batch.py reprojected the Uyo LGA boundary (2 features).

## What broke and what the log said
- egbeda.csv uses facility, lat and lon instead of name, latitude and longitude. The log said: Failed on egbeda.csv: missing columns ['latitude', 'longitude']. I fixed it in code with a rename, so the raw file stays as supplied.
- broken_layer.gpkg is a deliberately broken file I made (plain text saved as .gpkg). The log said it is not a recognised file format. The batch carried on and marked it failed.
- uyo_waterways_analysis_ready.gpkg failed with "layer has no features". This is the real data gap from Week 4: the one OSM river lies outside Uyo LGA, so clipping leaves nothing.
