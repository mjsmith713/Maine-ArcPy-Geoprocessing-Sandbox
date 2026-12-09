# Phase 1: Mobilize & Set Coordinate System & Spatial Reference (CRS:26919)
import arcpy
arcpy.env.workspace = r"S:/Maine_ArcPy_Sandbox/outputs/Maine_Sandbox.gdb"
arcpy.env.overwriteOutput = True
arcpy.env.outputCoordinateSystem = arcpy.SpatialReference(26919)
# Phase 2: Create Feature Layer & Select Barrier Dams
arcpy.management.MakeFeatureLayer("Maine_Points/Dams", "Dams_Layer")
arcpy.management.SelectLayerByLocation("Dams_Layer","WITHIN_A_DISTANCE","Maine_Polygons/Maine_Brook_Trout_Habitat", "100 Meters")
# Phase 3: Export Priority Barrier Dams & Report Count
arcpy.management.CopyFeatures("Dams_Layer", "Priority_Trout_Barrier_Dams")
dam_count = arcpy.management.GetCount("Priority_Trout_Barrier_Dams")
print("Priority Brook Trout Barrier Dams Found:", dam_count)
# Phase 4: Inline Metrology QA Inspection
desc = arcpy.Describe("Priority_Trout_Barrier_Dams")
print("QA Geometry & CRS:", desc.shapeType, desc.spatialReference.name)
print("QA Extent Min:", desc.extent.XMin, desc.extent.YMin)
arcpy.conversion.ExportFeatures("Priority_Trout_Barrier_Dams",r"S:/Maine_ArcPy_Sandbox/outputs/Priority_Trout_Barrier_Dams.gpkg")
