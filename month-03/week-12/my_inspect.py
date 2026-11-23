import rasterio

with rasterio.open("data/raw/uyo_dem.tif") as src:
    print("Width x height:", src.width, "x", src.height)
    print("Bands:", src.count)
    print("Data type:", src.dtypes)
    print("CRS:", src.crs)
    print("Pixel size:", src.res)
    print("Bounds:", src.bounds)
    print("Nodata:", src.nodata)
    print("Transform:")
    print(src.transform)
    b = src.bounds
    wide = round(src.width * src.res[0], 6)
    across = round(b.right - b.left, 6)
    tall = round(src.height * src.res[1], 6)
    down = round(b.top - b.bottom, 6)
    print("width x resolution:", wide, "| right minus left:", across)
    print("height x resolution:", tall, "| top minus bottom:", down)
    agree = abs(wide - across) < 1e-5 and abs(tall - down) < 1e-5
    word = "agree" if agree else "do not agree"
    line = f"- my_inspect.py: width times resolution is {wide} and right minus left is {across}, so they {word}."
    with open("month-03/week-12/inspect_line.txt", "w") as f:
        f.write(line + "\n")
