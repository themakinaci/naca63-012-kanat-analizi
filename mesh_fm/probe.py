import os, traceback
L = open("probe_log.txt", "w")
def log(*a): L.write(" ".join(str(x) for x in a) + "\n"); L.flush()
T = workflow.TaskObject
try:
    workflow.InitializeWorkflow(WorkflowType="Watertight Geometry")
    T["Import Geometry"].Arguments.set_state({"FileName": os.path.abspath("kanat.agdb"), "LengthUnit": "m",
        "CadImportOptions": {"OneZonePer": "face"}})
    log("import", T["Import Geometry"].Execute())
    T["Generate the Surface Mesh"].Arguments.set_state({"CFDSurfaceMeshControls": {"MinSize": 0.004, "MaxSize": 1.0, "GrowthRate": 1.25, "CurvatureNormalAngle": 24}})
    log("surf", T["Generate the Surface Mesh"].Execute())
    mu = meshing_utilities
    log("MU methods:", [m for m in dir(mu) if not m.startswith("_")])
    for call in ["mu.get_face_zones(filter='*')", "mu.get_labels(object_name='kanat')", "mu.get_face_zones_of_object(object_name='kanat')", "mu.get_face_zones_of_object(objects=['kanat'])"]:
        try: log(call, "->", eval(call))
        except Exception as e: log(call, "ERR", e)
    try:
        ids = mu.get_face_zones(filter='*')
        for z in ids:
            try: log("zone", z, mu.convert_zone_ids_to_name_strings(zone_id_list=[z]), mu.get_face_zone_area(face_zone_id=z))
            except Exception as e: log("zone", z, "ERR", e)
    except Exception as e: log("zone loop ERR", e)
except Exception:
    log(traceback.format_exc())
log("END")
L.close()
