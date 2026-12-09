# Phase 1: Mobilize & Pin Maine_Sandbox.gdg
import arcpy
arcpy.env.workspace = r"S:/Maine_ArcPy_Sandbox/outputs/Maine_Sandbox.gdb"
arcpy.env.overwriteOutput = True
arcpy.env.outputCoordinateSystem = arcpy.SpatialReference(26919)
# Phase 2: Buffering DWA Areas, Pubilc Roads, & Railroads
arcpy.analysis.Buffer("Maine_Polygons/Deer_Wintering_Areas", "DWA_Buffer_250m", "250 Meters", dissolve_option = "ALL")
arcpy.analysis.Buffer("Maine_Lines/MaineDOT_Public_Roads", "Roads_Disturb_50m", "50 Meters", dissolve_option = "ALL")
arcpy.analysis.Buffer("Maine_Lines/MaineDOT___Railroads", "Rail_Disturb_50m", "50 Meters", dissolve_option = "ALL")
# Phase 3: Erasing Road Disturbance from DWA
list_of_disturb = ["Roads_Disturb_50m", "Rail_Disturb_50m"]
current_dwa = "DWA_Buffer_250m"
for disturb in list_of_disturb:
    if arcpy.Exists(disturb):
          out_dwa = "DWA_No_" + disturb
          arcpy.analysis.Erase(current_dwa, disturb, out_dwa)
          current_dwa = out_dwa
# Phase 4: Save Final Undisturbed Core Habitat
arcpy.management.CopyFeatures(current_dwa, "DWA_Undisturbed_Core")
print("MDIFW Undisturbed Winter Deer Habitat Complete!")
