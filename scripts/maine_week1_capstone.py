# Phase 1: Mobilize & Build Maine_Week1_Capstone.gdb
import arcpy
import os
arcpy.env.overwriteOutput = True
arcpy.management.CreateFileGDB("maine_week1_capstone.gdb")
arcpy.env.workspace = r"S:/Maine_ArcPy_Sandbox/outputs/maine_week1_capstone.gdb"
arcpy.env.CoordinateSystem = arcpy.SpatialReference(26919)

# Phase 2 OS Walk Subfolders & Auto-Sort Shapefiles by Geometry
raw_dir = r"S:/Maine_ArcPy_Sandbox/raw_shapefiles"
for folder, subfolders, files in os.walk(raw_dir):
    for f in files:
        if f.endswith(".shp"):
            shp_path = os.path.join(folder,f)
            clean_name = arcpy.ValidateTableName(os.path.splitext(f)[0],arcpy.env.workspace)
            shape_type = arcpy.Describe(shp_path).shapeType
            if shape_type == "Point":
                arcpy.conversion.FeatureClassToFeatureClass(shp_path, "Maine_Points", clean_name)
            elif shape_type == "Polyline":
                arcpy.conversion.FeatureClassToFeatureClass(shp_path, "Maine_Lines", clean_name)
            elif shape_type == "Polygon":
                arcpy.conversion.FeatureClassToFeatureClass(shp_path, "Maine_Polygons", clean_name)

# Phase 3: 4-Town Kennebec Study-Area Extraction w/Inline Metrolgy QA Inspection
arcpy.management.MakeFeatureLayer("Maine_Polygons/Maine_Town_and_Townships_Boundary_Polygons_Feature","Maine_Towns_Layer")
arcpy.management.SelectLayerByAttributes("Maine_Towns_Layer","NEW SELECTION", ("TOWN IN ('READFIELD','BELGRADE','WAYNE','FAYETTE')")
arcpy.management.CopyFeatures("Maine_Towns_Layer", "Four_Town_Study_Area")
study_area = arcpy.management.GetCount("Four_Town_Study_Area")
desc = arcpy.Describe("Four_Town_Study_Area")
print("QA Geometry & CRS", desc.shape.Type, desc.spatialReference.name)
print("QA Extent Min", desc.extent.XMin, desc.extent.YMin)
arcpy.management.ExportFeatures("Four_Town_Study_Area", r"S:/Maine_Arcpy_Sandbox/outputs/Four_Town_Study_Area")

# Phase 4: Aquatic & Terrestial Priority Corridor (clip, buffer, erase) #Baton Pass
current_study_area = "Four_Town_Study_Area"
list_of_Layers = ["Maine_Polygons/Deer_Wintering_Areas","Maine_Lines/MaineDOT_Public_Roads", "Maine_Polygons/Maine_Brook_Trout_Habitat"]
for layers in list_of_Layers:
    if arcpy.Exists(layers):
    arcpy.analysis.Clip(layers,current_study_area, "study_"+ os.path.basename(layers))

arcpy.analysis.Buffer("Study_Deer_Wintering_Areas", "Study_DWA_250m", "250 Meters", dissolve_option="ALL")
arcpy.analysis.Buffer("Study_MaineDOT_Public_Roads", "Study_Roads_50m", "50 Meters", dissolve_option="ALL")
list_of_disturb = ["Study_Roads_50m"]
current_dwa = "Study_DWA_250m"
for disturb in list_of_disturb:
    if arcpy.Exists(disturb):
    out_dwa = "Study_Clean_" + disturb
    arcpy.analysis.Erase(current_dwa, disturb, out_dwa)
    current_dwa = out_dwa
arcpy.management.CopyFeatures(current_dwa, "Study_DWA_Clean")

arcpy.analysis.Intersect(["Study_Deer_Wintering_Areas_Clean","Study_DWA_Clean"], "Two_For_One_Core_Habitat")
core_habitat = arcpy.management.GetCount("Two_For_One_Core_Habitat")
desc = arcpy.Decribe("Two_For_One_Core_Habitat")
print("QA Geometry & CRS", desc.shapeType, desc.spatialReference.name)
print("QA Extent Min", desc.extent.XMin, desc.extent.YMin)
arcpy.conversion.ExportFeatures("Two_For_One_Core_Habitat",r"S:/Maine_ArcPy_Sandbox/outputs/Two_For_One_Core_Habitat.gpkg")

# Phase 5: Stream Crossing Risk Triage and Final QA
arcpy.analysis.SpatialJoin("Two_For_One_Core_Habitat","Maine_Points/Maine_Crossings","Priority_Capstone_Crossings","JOIN_ONE_TO_ONE",match_option="CONTAINS")
arcpy.management.AddField("Priority_Capstone_Crossings","Priority","TEXT",field length = 12)
with arcpy.da.UpdateCursor("Priority_Capstone_Crossings",["Join_Count","Priority"]) as cursor:
    for row in cursor:
        if row[0] >=1:
            row[1] = "CRITICAL"
        else:
            row[1] = "LOW"
        cursor.updateRow(row)
arcpy.conversion.ExportFeatures("Priority_Capstone_Crossings",r"S:/Maine_Arcpy_Sandbox/ouputs/Priority_Capstone_Crossings.gpkg")
print("Week 1 Maine Connectivity Capstone Complete!")






