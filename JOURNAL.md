# Engineering & Metrology Log — Maine Spatial Pipelines (ArcPy)

## Entry 1 — Geodatabase Architecture & Geometry Routing (`scenario_1_ingest.py`)
- **Objective:** Eliminate manual shapefile handling by creating `Maine_Sandbox.gdb` locked to **NAD83 / UTM Zone 19N (EPSG:26919)** with geometry-sorted Feature Datasets (`Maine_Points`, `Maine_Lines`, `Maine_Polygons`).
- **Key Lesson:** Used `os.walk` + `arcpy.ValidateTableName` + `arcpy.Describe().shapeType` to automatically scrub invalid characters (like hyphens in `MaineDOT_-_Railroads.shp`) and route every `.shp` into its matching geometry drawer.

## Entry 2 — MDIFW Winter Deer Corridor Protection (`scenario_2_deer_corridor.py`)
- **Objective:** Buffer `Deer_Wintering_Areas` (`250m`) and subtract `50m` road and railroad disturbance corridors (`MaineDOT_Public_Roads`, `MaineDOT___Railroads`).
- **QA Catch:** Discovered a loop overwrite trap—erasing multiple disturbance layers against the original input inside a `for` loop overwrites earlier passes. Solved by passing an evolving `current_dwa` variable between passes (`current_dwa -> out_dwa -> current_dwa`) guarded by `arcpy.Exists()`.

## Entry 3 — Brook Trout Dam Barrier Audit & Metrology QA (`scenario_3_dam_barriers.py`)
- **Objective:** Identify `Dams` within `100m` of `Maine_Brook_Trout_Habitat` using `MakeFeatureLayer` + `SelectLayerByLocation` (`WITHIN_A_DISTANCE`).
- **QA Discipline:** Established 4 inline metrology inspection gauges (`GetCount`, `Describe().shapeType`, `spatialReference.name`, and UTM 19N bounding-box checks via `extent.XMin`/`YMin`) plus GeoPackage export (`ExportFeatures`) for visual verification in QGIS.

## Entry 4 — Heritage Fish Waters & Critical Habitat Overlap (`scenario_4_habitat_intersect.py`)
- **Objective:** Intersect `Maine_Heritage_Fish_Waters` and `Critical_Habitat` (`arcpy.analysis.Intersect`) and compute exact overlap acreage (`CalculateGeometryAttributes` in `ACRES`).

## Entry 5 — Week 1 Thursday Midterm (`maine_week1_midterm.py`)
- **Objective:** Consolidated Chapters 1–4 into a single 68-line end-to-end automated pipeline—ingesting raw shapefiles at the top, running all three spatial workflows sequentially in the middle, and exporting QA-verified `.gpkg` deliverables at the bottom.
