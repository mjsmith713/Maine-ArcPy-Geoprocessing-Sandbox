# Phase 1: Mobilize, Set and Lock Coordinate System (EPSG: 26919)
import arcpy
import os

arcpy.env.workspace = r"S:/Maine_ArcPy_Sandbox/outputs/Maine_Sandbox.gdb"
arcpy.env.overwriteOutput = True
arcpy.env.outputCoordinateSystem = arcpy.SpatialReference(26919)

# Phase 2: Maine Townships Spatial Join & Search Cursor w/match_option = "Contains"
arcpy.analysis.SpatialJoin("Maine_Polygons/Maine_Townships","Maine_Points/Maine_Dams","Townships_With_Dams","JOIN_ONE_TO_ONE", match_option = "CONTAINS")
with arcpy.da.SearchCursor("Townships_With_Dams",["TOWN","Join_Count"]) as cursor:
    for row in cursor:
      if row[1] >5: 
         print(f"{row[0]} {row[1]} dams")
# Phase 3: Add Field, Update Cursor of Township Join
arcpy.management.AddField("Townships_With_Dams", "DAM_RISK", "TEXT", field_length = 10)
with arcpy.da.UpdateCursor("Townships_With_Dams",["Join_Count","DAM_RISK"]) as cursor:
   for row in cursor:
        if row[0] >5:
            row[1] = "HIGH" 
        else:
            row[1] = "LOW"
        cursor.updateRow(row)
# Phase 4: Inline Metrology QA & QGIS Export
town_count = arcpy.management.GetCount("Townships_With_Dams")
print("Maine Townships Elevated:", town_count)
desc = arcpy.Describe("Townships_With_Dams")
print("QA Geometry & CRS:", desc.shapeType, desc.spatialReference.name)
print("QA Extent Min", desc.extent.XMin, desc.extent.YMin)
arcpy.conversion.ExportFeature("Townships_With_Dams", r"S:/Maine_ArcPy_Sandbox/outputs/Townships_With_Dams.gpkg")

