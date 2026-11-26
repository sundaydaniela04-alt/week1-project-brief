import matplotlib.pyplot as plt
import numpy as np
import rasterio

with rasterio.open("data/raw/uyo_red_b4.tif") as src:
    red_raw = src.read(1).astype("float32")
    profile = src.profile
with rasterio.open("data/raw/uyo_nir_b5.tif") as src:
    nir_raw = src.read(1).astype("float32")

red = red_raw * 0.0000275 - 0.2
nir = nir_raw * 0.0000275 - 0.2
has_data = (red_raw > 0) & (nir_raw > 0)
valid = has_data & (red > 0) & (nir > 0)
print("Cells dropped for negative reflectance:", int((has_data & ~valid).sum()))

ndvi = np.full(red.shape, -9999, dtype="float32")
total = nir + red
ok = valid & (total != 0)
ndvi[ok] = (nir[ok] - red[ok]) / total[ok]
print("NDVI range:", round(float(ndvi[ok].min()), 3), "to", round(float(ndvi[ok].max()), 3))
print("Mean NDVI:", round(float(ndvi[ok].mean()), 3))
print("Valid cells:", int(ok.sum()), "of", ndvi.size)

profile.update(dtype="float32", nodata=-9999, count=1)
with rasterio.open("data/processed/uyo_ndvi.tif", "w", **profile) as dst:
    dst.write(ndvi, 1)
print("Saved data/processed/uyo_ndvi.tif")

shown = np.ma.masked_equal(ndvi, -9999)
fig, ax = plt.subplots(figsize=(7, 7))
image = ax.imshow(shown, cmap="RdYlGn", vmin=-0.2, vmax=0.9)
fig.colorbar(image, ax=ax, label="NDVI")
ax.set_title("NDVI, Uyo LGA (Landsat)")
ax.set_axis_off()
fig.savefig("month-03/week-12/my_map.png", dpi=150, bbox_inches="tight")
print("Saved my_map.png")
