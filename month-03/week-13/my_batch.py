"""Reproject every GeoPackage in a folder to one UTM zone.

Run from the root of your repository:
    uv run month-03/week-13/my_batch.py
"""
import logging
import time
from pathlib import Path

import geopandas as gpd
import pandas as pd

INPUT_FOLDER = Path("data/raw/uyo_layers")
OUTPUT_FOLDER = Path("data/processed/my_reprojected")
SUMMARY_FILE = Path("month-03/week-13/my_batch_summary.csv")
LOG_FILE = Path("month-03/week-13/my_batch_run.log")
TARGET_CRS = "EPSG:32632"
OVERWRITE = False

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)s  %(message)s",
    handlers=[logging.FileHandler(LOG_FILE), logging.StreamHandler()],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)


def reproject_layer(path):
    """Read the first layer of a file and return it in TARGET_CRS."""
    layers = gpd.list_layers(path)
    layer = gpd.read_file(path, layer=layers["name"].iloc[0])
    if layer.crs is None:
        raise ValueError("layer has no CRS, cannot reproject")
    if layer.empty:
        raise ValueError("layer has no features")
    return layer.to_crs(TARGET_CRS)


def process_one(path):
    """Reproject one file and save it, unless the output already exists."""
    out_path = OUTPUT_FOLDER / f"{path.stem}.gpkg"
    if out_path.exists() and not OVERWRITE:
        logging.info("Skipping %s, output already exists", path.name)
        return {"file": path.name, "status": "skipped", "features": None}
    layer = reproject_layer(path)
    layer.to_file(out_path, layer="reprojected")
    logging.info("Reprojected %s: %d features", path.name, len(layer))
    return {"file": path.name, "status": "done", "features": len(layer)}


def main():
    start = time.perf_counter()
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    results = []
    for path in sorted(INPUT_FOLDER.glob("*.gpkg")):
        try:
            results.append(process_one(path))
        except Exception as error:
            logging.error("Failed on %s: %s", path.name, error)
            results.append(
                {"file": path.name, "status": "failed", "features": None}
            )
    summary = pd.DataFrame(results)
    summary["features"] = summary["features"].astype("Int64")
    summary.to_csv(SUMMARY_FILE, index=False)
    elapsed = time.perf_counter() - start
    logging.info("Finished %d files in %.1f seconds", len(results), elapsed)
    print(summary)


if __name__ == "__main__":
    main()
