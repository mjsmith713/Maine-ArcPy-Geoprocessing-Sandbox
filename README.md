# Maine ArcPy Geoprocessing & File Geodatabase Automation Sandbox

## Overview
A modular suite of **ArcPy** automation scripts (`EPSG:26919` / NAD83 UTM Zone 19N) designed to standardize enterprise File Geodatabase (`Maine_Sandbox.gdb`) ingestion, geometry-based routing, wildlife habitat disturbance modeling, and aquatic barrier QA/QC across Maine spatial datasets.

## Automated Workflows (`/scripts`)

1. **`scenario_1_ingest.py` — Automated Shapefile Ingestion & Geometry Routing**
   * Recursively scans raw shapefile directories, sanitizes output feature class names via `arcpy.ValidateTableName()`, inspects geometry primitives (`arcpy.Describe().shapeType`), and automatically routes features into structured Feature Datasets (`Maine_Points`, `Maine_Lines`, `Maine_Polygons`).

2. **`scenario_2_deer_corridor.py` — MDIFW Deer Wintering Area (DWA) Undisturbed Core Modeling**
   * Executes multi-ring proximity buffering (`250m` DWA buffers; `50m` MaineDOT public road and railroad disturbance buffers) followed by iterative `arcpy.analysis.Erase` operations to isolate undisturbed winter deer habitat cores.

3. **`scenario_3_dam_barriers.py` — Brook Trout Aquatic Barrier Selection & Metrology QA**

4. **`scenario_4_habitat_intersect.py` — Wildlife Habitat Intersection & Spatial Overlap Modeling**
   * Executes polygon overlay intersections (`arcpy.analysis.Intersect`) across Maine wildlife habitat and land-use boundaries (`EPSG:26919`) to isolate critical habitat overlap zones and quantify affected acreage.

5. **`scenario_5_township_join.py` — Township Infrastructure Aggregation & Cursor Classification**
   * Executes a spatial containment join (`arcpy.analysis.SpatialJoin`, `match_option="CONTAINS"`) aggregating Maine dam counts (`Join_Count`) onto township boundaries (`Maine_Townships`), filters high-density municipalities via `arcpy.da.SearchCursor`, appends a `DAM_RISK` schema column (`AddField`), and classifies each township (`HIGH` vs. `LOW`)
     
   * Executes a spatial containment join (`arcpy.analysis.SpatialJoin`, `match_option="CONTAINS"`) aggregating Maine dam counts (`Join_Count`) onto township boundaries (`Maine_Townships`), filters high-density municipalities via `arcpy.da.SearchCursor`, appends a `DAM_RISK` schema column (`AddField`), and classifies each township (`HIGH` vs. `LOW`) using `arcpy.da.UpdateCursor`.

   * Performs spatial proximity queries (`SelectLayerByLocation`) on Maine dam infrastructure, exports priority brook trout barrier features, and executes automated `arcpy.Describe` geometry, CRS (`EPSG:26919`), and bounding-extent QA validation checks.

## Technical Highlights
* **Programmatic Schema Hygiene:** Uses `arcpy.ValidateTableName()` and geometry-type inspection to prevent file geodatabase naming collisions and mixed-geometry errors.
* **Inline QA/QC Verification:** Integrates `arcpy.Describe` extent and spatial reference assertions directly into geoprocessing pipelines.
