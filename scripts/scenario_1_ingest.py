# Phase 1: Mobilize & Set Metrology Datum Controls
from geopandas.io import file

import arcpy
import os
arcpy.env.overwriteOutput = True
arcpy.management.CreateFileGDB(r"S:/Maine_ArcPy_Sandbox/outputs","Maine_Sandbox.gdb")
arcpy.env.workspace = r"S:/Maine_ArcPy_Sandbox/outputs/Maine_Sandbox.gdb"
arcpy.env.outputCoordinateSystem = arcpy.SpatialReference(26919)
# Phase 2: Create Geometry-Sorted Feature Datasets
arcpy.management.CreateFeatureDataset(arcpy.env.workspace, "Maine_Points", arcpy.SpatialReference(26919))
arcpy.management.CreateFeatureDataset(arcpy.env.workspace, "Maine_Lines", arcpy.SpatialReference (26919))
arcpy.management.CreateFeatureDataset(arcpy.env.workspace, "Maine_Polygons", arcpy.SpatialReference (26919))
# Phase 3: Walk Subfolders & Auto-Sort Shapefiles by Geometry
raw_dir = r"S:/Maine_ArcPy_Sandbox/raw_shapefiles"
for folder, subfolders, files in os.walk(raw_dir):
    for f in files:
        if f.endswith(".shp"):
            shp_path = os.path.join(folder, f)
            clean_name = arcpy.ValidateTableName(os.path.splitext(f)[0], arcpy.env.workspace)
            shape_type = arcpy.Describe(shp_path).shapeType
            if shape_type == "Point":
                arcpy.conversion.FeatureClassToFeatureClass(shp_path, "Maine_Points", clean_name)
            elif shape_type == "Polyline"
                arcpy.conversion.FeatureClassToFeatureClass(shp_path, "Maine_Lines", clean_name)
            elif shape_type == "Polygon":
                arcpy.conversion.FeatureClassToFeatureClass(shp_path, "Maine_Polygons", clean_name)