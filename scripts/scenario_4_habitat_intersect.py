# Phase 1: Mobilize & Pin Maine_Sandbox.gdb
import arcpy
arcpy.env.workspace = r"S:/Maine_ArcPy_Sandbox/outputs/Maine_Sandbox.gdb"
arcpy.env.overwriteOutput = True
arcpy.env.outputCoordinateSystem = arcpy.SpatialReference(26919)
# Phase 2: Intersect Heritage Fish Waters and Critical Habitat
arcpy.analysis.Intersect(["Maine_Polygons/Maine_Heritage_Fish_Waters", "Maine_Polygons/Critical_Habitat"],"Heritage_Critical_Overlap")
# Phase 3: Calculate Overlap Habitat Acreage
arcpy.management.CalculateGeometryAttributes("Heritage_Critical_Overlap", [["Overlap_Acres","AREA"]], "ACRES")
# Phase 4: Inline Metrology QA & QGIS Export
overlap_count = arcpy.management.GetCount("Heritage_Critical_Overlap")
print("Heritage & Critical Habitat Overlap Polygon:",overlap_count)
arcpy.conversion.ExportFeatures("Heritage_Critical_Overlap", r"S:/Maine_ArcPy_Sandbox/outputs/Heritage_Critical_Overlap.gpkg")



