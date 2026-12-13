# Phase 1: Mobilize, Set, and Lock Coordinate System (26919)
import arcpy
import os
arcpy.env.workspace = r"S;/Maine_ArPy_Sandbox/outputs/Maine_Sandbox.gdb" 
arcpy.env.overwriteOutput = True
arcpy.env.outputCoordinateSystem = arcpy.SpatialReference(26919)

# Phase 2: Create Layer, Extract Study Area, Export Feature Inline QA Metrology Inspection
arcpy.management.MakeFeatureLayer("Maine_Polygons/Maine_Town_and_Townships_Boundary_Polygons_Feature", "Maine_Townships_Layer")
arcpy.management.SelectLayerByAttribute("Maine_Townships_Layer","NEW_SELECTION","TOWN IN ('READFIELD','BELGRADE','WAYNE','FAYETTE')")
arcpy.management.CopyFeatures("Maine_Townships_Layer", "Four_Town_Study_Area")
study_area = arcpy.management.GetCount("Four_Town_Study_Area")
desc = arcpy.Describe ("Four_Town_Study_Area")
print("QA Geometry & CRS", desc.shapeType, desc.spatialReference.name)
print("QA Extent Min", desc.extent.XMin, desc.extent.YMin)
arcpy.conversion.ExportFeatures("Four_Town_Study_Area", r"S:/Maine_ArcPy_Sandbox/outputs/Four_Town_Study_Area.gpkg")

towns_layer = "Maine_Townships_Layer"
list_of_towns = ["READFIELD","BELGRADE","WAYNE","FAYETTE"]
for town in list_of_towns:
    where_sql = f"TOWN = '{town}'" 
    arcpy.management.SelectByAttribute(towns_layer, "ADD_TO_SELECTION", where_sql)
arcpy.management.CopyFeatures(towns_layer,"Four_Town_Study_Area")


    
