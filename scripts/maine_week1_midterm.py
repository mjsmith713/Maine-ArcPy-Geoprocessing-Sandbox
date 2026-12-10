# Phase 1:  Mobilize, Set Metrology Datum Controls & Build Maine_Midterm.gdb
import arcpy
import os
arcpy.env.overwriteOutput = True
arcpy.env.CreateFileGDB(r"S:/Maine_ArcPy_Sandbox/scripts","maine_week1_midterm.gdb")
arcpy.env.workspace = (r"S:/Maine_Arcpy_Sandbox/scripts/maine_week1_midterm")
# Phase 2: Create & Lock Coordinate System
arcpy.env.outputCoordinateSystem = arcpy.SpatialReference(26919)
# Phase 3: Create Geometry-Sorted Feature Datasets
arcpy.management.CreateFeatureDataset(arcpy.env.workspace, "Maine_Points", arcpy.SpatialReference(26919))
arcpy.management.CreateFeatureDataset(arcpy.env.workspace, "Maine_Polygons", arcpy.SpatialReference(26919))
arcpy.management.CreateFeatureDataset(arcpy.env.workspace, "Maine_Lines", arcpy.SpatialReference(26919))
# Phase 4: Walk Subfolders & Auto-Sort Shapefiles
raw_dir = r"S:/Maine_Arcpy_Sandbox/raw_shapefiles"
for folder, subfolder, files in os.walk(raw_dir):
    for f in files:
        if f.endswith(".shp"):
            shp_path = os.path.join (folder,f)
            clean_name = arcpy.ValidateTableName(os.path.splitext(f)[0], arcpy.env.workspace)
            shape_type = arcpy.Describe(shp_path).shapeType
            if shape_type == "Point":
                        arcpy.conversion.FeatureClassToFeatureClass(shp_path, "Maine_Points", clean_name)
            elif shape_type == "Polyline"
                arcpy.conversion.FeatureClassToFeatureClass(shp_path, "Maine_Lines", clean_name)
            elif shape_type == "Polygon":
                arcpy.conversion.FeatureClassToFeatureClass(shp_path, "Maine_Polygons", clean_name)
            print(f"Imported {clean_name}->{shape_type}")
# Phase 5: MDIFW Winter Deer Habitat Corridor Protection (Baton Pass) Inline Metrology QA Inpection
arcpy.analysis.Buffer ("Maine_Polygons/Deer_Wintering_Areas","DWA_Buffer_250m", "250 Meters",dissolve_option="ALL")
arcpy.analysis.Buffer("Maine_Lines/MaineDOT_Public_Roads","Roads_Disturb_50m", "50 Meters", dissolve_option="ALL")
arcpy.analysis.Buffer("Maine_Lines/MaineDOT___Railroads","Rail_Disturb_50m","50 Meters",dissolve_option="ALL")
list_of_disturb = ["Rail_Disturb_50m","Roads_Disturb_50m"]
current_dwa = "DWA_Buffer_250m"
for disturb in list_of_disturb:
     if arcpy.Exists(disturb):
        out_dwa = "DWA_No_" + disturb
        arcpy.analysis.Erase(current_dwa, disturb, out_dwa)
        current_dwa = out_dwa
arcpy.management.CopyFeatures(current_dwa, "DWA_Undisturbed_Core")
dwa_count = arcpy.management.GetCount("DWA_Undisturbed_Core")
print("DWA Undisturbed Cores Found:", dwa_count)
desc = arcpy.Describe("DWA_Undisturbed_Core")
print("QA Geometry & CRS:", desc.shapeType, desc.spatialreference.name)
print("QA Extent Min:", desc.extent.XMin, desc.extent.YMin)
arcpy.conversion.ExportFeatures("DWA_Undisturbed_Core", r"S:/Maine_ArcPy_Sandbox/outputs/DWA_Undisturbed_Core.gpkg")
print("MDIFW Undisturbed Winter Deer Habitat Complete!")
# Phase 6: Brook Trout Dam Audit & Heritage Habitat Intersect & Inline Metrology QA Inspection
arcpy.management.MakeFeatureLayer("Maine_Points/Dams", "Dams_Layer")
arcpy.management.SelectLayerByLocation("Dams_Layer","WITHIN_A_DISTANCE", "Maine_Polygons/Maine_Brook_Trout_Habitat","100 Meters")
arcpy.management.CopyFeatures("Dams_Layer","Priority_Trout_Barrier_Dams")
dam_count = arcpy.management.GetCount("Priority_Trout_Barrier_Dams")
print("Priority Trout Barrier Dams Found:", dam_count)
desc = arcpy.Describe("Priority_Trout_Barrier_Dams")
print("QA Geomtry & CRS:", desc.shapeType, desc.spatialReference.name)
print("QA Extent Min:", desc.extent.XMin, desc.extent.YMin)
arcpy.conversion.ExportFeatures("Priority_Trout_Barrier_Dams",r"S:/Maine_ArcPy_Sandbox/outputs.Priority_Trout_Barrier_Dams.gpkg")

# Phase 7: Heritage Fish Waters & Critical Habitat Overlap & Inline Metrology QA Inspection
arcpy.analysis.Intersect(["Maine_Polygons/Maine_Heritage_Fish_Waters","Maine_Polygons/Critical_Habitat"],"Heritage_Critical_Overlap")
arcpy.analysis.CalculateGeometryAttributes("Heritage_Critical_Overlap",[["Overlap_Acres","AREA"]],"ACRES")
overlap_count =arcpy.management.GetCount("Heritage_Critical_Overlap")
desc = arcpy.Describe("Heritage_Critical_Overlap")
print("QA Geometry & CRS:", desc.shapeType, desc.spatialReference.name)
print("QA Extent Min:", desc.extent.XMin, desc.extent.YMin)
arcpy.conversion.ExportFeatures("Heritage_Critical_Overlap", r"S:/Maine_ArcPy_Sandbox/outputs/Heritage_Critical_Overlap.gpkg")
print("Week 1 Midterm Master Pipeline Complete!")





