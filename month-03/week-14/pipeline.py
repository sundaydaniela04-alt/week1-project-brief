"""Month 3 pipeline: health facility reach for 5 km cells around Uyo.

Run from the root of your repository:
    uv run month-03/week-14/pipeline.py
"""
import logging
import time
from pathlib import Path

import matplotlib.pyplot as plt

import ward_tools as wt

# ---------- settings: the only part to edit for another area ----------
CELLS = Path("data/processed/uyo_reach_500m.gpkg")
CELLS_LAYER = "uyo_reach_500m"
RIVERS = Path("data/processed/uyo_hydrorivers.gpkg")
FACILITIES_CSV = Path("data/raw/uyo_health_facilities.csv")
DEM = Path("data/raw/uyo_dem.tif")
NDVI = Path("data/processed/uyo_ndvi.tif")
WORKING_CRS = "EPSG:32632"
REACH_M = 2000
OUT_DIR = Path("month-03/week-14/outputs")
INDICATORS = [
    "facilities",
    "nearest_facility_km",
    "pct_beyond_2km",
    "nearest_river_km",
    "mean_elev_m",
    "mean_ndvi",
]
# -----------------------------------------------------------------------

OUT_DIR.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)s  %(message)s",
    handlers=[
        logging.FileHandler(OUT_DIR / "pipeline.log", mode="w"),
        logging.StreamHandler(),
    ],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)
log = logging.getLogger("pipeline")


def load():
    """Read every input and report how many rows each one has."""
    cells = wt.load_layer(CELLS, CELLS_LAYER)
    rivers = wt.load_layer(RIVERS)
    facilities = wt.load_points_from_csv(FACILITIES_CSV)
    log.info(
        "Loaded %d cells, %d river reaches, %d facilities",
        len(cells),
        len(rivers),
        len(facilities),
    )
    return cells, rivers, facilities


def prepare(cells, rivers, facilities):
    """Put every layer in the working CRS and make one point per river reach."""
    cells = wt.prepare(cells, WORKING_CRS)
    rivers = wt.prepare(rivers, WORKING_CRS)
    facilities = wt.prepare(facilities, WORKING_CRS)
    river_pts = wt.river_points(rivers)
    log.info("Reprojected everything to %s", WORKING_CRS)
    return cells, facilities, river_pts


def analyse(cells, facilities, river_pts):
    """Add one indicator column at a time."""
    cells["area_km2"] = (cells.area / 1_000_000).round(2)
    cells = wt.count_points(cells, facilities, "cell_id", "facilities")
    cells = wt.nearest_distance_km(cells, facilities, "nearest_facility_km")
    cells = wt.percent_beyond(cells, facilities, REACH_M, "pct_beyond_2km")
    cells = wt.nearest_distance_km(cells, river_pts, "nearest_river_km")
    cells = wt.zonal_mean(cells, DEM, "mean_elev_m", decimals=1)
    cells = wt.zonal_mean(cells, NDVI, "mean_ndvi", decimals=3)
    log.info("Analysis complete")
    return cells


def check(cells, facilities):
    """Test results against things that must be true, and warn if not."""
    counted = cells["facilities"].sum()
    if counted != len(facilities):
        log.warning(
            "%d facilities fall outside every cell", len(facilities) - counted
        )
    else:
        log.info("Check passed: all %d facilities counted once", counted)

    missing = [c for c in INDICATORS if cells[c].isna().any()]
    if missing:
        log.warning("Missing values in: %s", missing)
    else:
        log.info("Check passed: no missing indicator values")

    pct = cells["pct_beyond_2km"]
    if ((pct < 0) | (pct > 100)).any():
        log.warning("Some percentages are outside 0 to 100")
    else:
        log.info("Check passed: every percentage is between 0 and 100")

    empty = int((cells["facilities"] == 0).sum())
    log.info("%d of %d cells contain no facility", empty, len(cells))


def export(cells, facilities):
    """Write the dataset, a table and a map into the outputs folder."""
    cells.to_file(OUT_DIR / "cell_indicators.gpkg", layer="cell_indicators")
    cells.drop(columns="geometry").to_csv(
        OUT_DIR / "cell_indicators.csv", index=False
    )
    fig, ax = plt.subplots(figsize=(7, 8))
    cells.plot(
        ax=ax,
        column="pct_beyond_2km",
        cmap="YlOrRd",
        legend=True,
        edgecolor="#037E8E",
        legend_kwds={"label": "% of cell beyond 2 km of a health facility"},
    )
    facilities.plot(
        ax=ax, color="#0B1F33", markersize=8, label="Health facility"
    )
    ax.legend(loc="lower left")
    ax.set_title("Health facility reach by 5 km cell, Uyo area")
    ax.set_axis_off()
    fig.savefig(OUT_DIR / "facility_reach_map.png", dpi=150, bbox_inches="tight")
    log.info("Wrote outputs to %s", OUT_DIR)


def main():
    """Run the five stages in order: this is the table of contents."""
    start = time.perf_counter()
    cells, rivers, facilities = load()
    cells, facilities, river_pts = prepare(cells, rivers, facilities)
    cells = analyse(cells, facilities, river_pts)
    check(cells, facilities)
    export(cells, facilities)
    log.info("Pipeline finished in %.1f seconds", time.perf_counter() - start)


if __name__ == "__main__":
    main()
