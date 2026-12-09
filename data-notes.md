Project CRS: EPSG:32632 (WGS 84 / UTM zone 32N). Uyo LGA sits at about 7.9 E, inside zone 32N (6 E to 12 E). Every area, length and buffer in Week 11 is measured in this CRS.

## Week 12 rasters (not committed)
- DEM: Copernicus DEM GLO-30, tile N05 E007 (AWS open data), cropped to Uyo LGA: data/raw/uyo_dem.tif.
- Scene LC09_L2SP_188056_20251206_02_T1, acquired 2025-12-06, scene-wide cloud cover 22.9%, Landsat Collection 2 Level-2 surface reflectance, bands 4 (red) and 5 (NIR). From Microsoft Planetary Computer, cropped to Uyo LGA: data/raw/uyo_red_b4.tif and data/raw/uyo_nir_b5.tif.


## Week 14 pipeline inputs
- data/processed/uyo_reach_500m.gpkg: 5 km grid cells for Uyo LGA, built in Weeks 11 and 12.
- data/processed/uyo_hydrorivers.gpkg: HydroRIVERS reaches clipped to the area.
- data/raw/uyo_dem.tif: DEM from Week 12.
- data/processed/uyo_ndvi.tif: NDVI computed in Week 12 from Landsat bands 4 and 5.


## Week 14: health facilities (added)
- data/raw/uyo_health_facilities.csv: extract of GRID3 NGA Health Facilities v2.0 (national file), keeping the 90 facilities that fall inside the 19 grid cells. Accessed December 2026. Check the GRID3 dataset page for the licence and citation. The national file is not committed because of its size.
- OpenStreetMap was tried first through the Overpass service but held almost no health facilities for this area (one pharmacy), so it was not used.
