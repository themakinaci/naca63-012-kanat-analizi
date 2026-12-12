# Fluent Meshing watertight is akisi - NACA 63-012 yarim kanat
# Kullanim: params.py dosyasi bu scriptten once okunur (NAME, WING_SIZE, ...).
import traceback, json, os

PHASE = globals().get("PHASE", 0)   # 0: hepsi, 1: yuzeye kadar, 2: yuzeyden sonrasi
LOG = open(NAME + "_wt_log.txt", "a" if PHASE == 2 else "w")
PHASE1 = {"init", "import", "split tip", "local sizing", "tip sizing", "surface mesh"}
def log(*a):
    LOG.write(" ".join(str(x) for x in a) + "\n"); LOG.flush()

def step(title, fn):
    if (PHASE == 1 and title not in PHASE1) or (PHASE == 2 and title in PHASE1):
        return None
    log("==> " + title)
    try:
        r = fn()
        log("    OK", r)
        return True
    except Exception:
        log(traceback.format_exc())
        raise

T = workflow.TaskObject
try:
    step("init", lambda: workflow.InitializeWorkflow(WorkflowType="Watertight Geometry"))

    def imp():
        T["Import Geometry"].Arguments.set_state({
            "FileName": os.path.abspath("kanat.agdb"),
            "CadImportOptions": {"OneZonePer": "face"},
            "LengthUnit": "m",
        })
        return T["Import Geometry"].Execute()
    step("import", imp)

    # Kanat ucu yuzunu (z = 3 m'de duz yuz) 'wing' etiketinden ayirip 'tip' yap.
    # Boylece sinir tabakasi uca degil, sadece kanat govdesi + firar kenarina buyur.
    def split_tip():
        mu = meshing_utilities
        tip = None
        for name in ["origin-wing", "origin-wing.1", "origin-wing.2", "origin-wing.3"]:
            try:
                zid = mu.convert_zone_name_strings_to_ids(zone_name_list=[name])
                bb = mu.get_bounding_box_of_zone_list(zone_id_list=zid)
                log("   ", name, zid, bb)
                lo, hi = bb[0], bb[1]
                if abs(hi[2] - lo[2]) < 1e-4 and abs(lo[2] - 3.0) < 1e-3:
                    tip = name
            except Exception as e:
                log("   ", name, "ERR", e)
        if tip is None:
            raise RuntimeError("uc yuzu bulunamadi")
        mu.remove_labels_on_face_zones(face_zone_name_list=[tip], label_name_list=["wing"])
        mu.add_labels_on_face_zones(face_zone_name_list=[tip], label_name_list=["tip"])
        return tip
    if SPLIT_TIP:
        step("split tip", split_tip)

    def sizing():
        T["Add Local Sizing"].Arguments.set_state({
            "AddChild": "yes",
            "BOIControlName": "wing_face",
            "BOIExecution": "Face Size",
            "BOIFaceLabelList": ["wing", "tip"] if SPLIT_TIP else ["wing"],
            "BOIGrowthRate": GROWTH,
            "BOISize": WING_SIZE,
        })
        return T["Add Local Sizing"].AddChildAndUpdate()
    step("local sizing", sizing)

    def tip_sizing():
        T["Add Local Sizing"].Arguments.set_state({
            "AddChild": "yes",
            "BOIControlName": "tip_face",
            "BOIExecution": "Face Size",
            "BOIFaceLabelList": ["tip"],
            "BOIGrowthRate": GROWTH,
            "BOISize": TIP_SIZE,
        })
        return T["Add Local Sizing"].AddChildAndUpdate()
    if SPLIT_TIP and TIP_SIZE:
        step("tip sizing", tip_sizing)

    def surf():
        T["Generate the Surface Mesh"].Arguments.set_state({
            "CFDSurfaceMeshControls": {
                "MinSize": MIN_SIZE,
                "MaxSize": MAX_SIZE,
                "GrowthRate": GROWTH,
                "CurvatureNormalAngle": CURV_ANGLE,
                "SizeFunctions": "Curvature & Proximity",
                "CellsPerGap": 1,
                "ScopeProximityTo": "edges",
            },
        })
        return T["Generate the Surface Mesh"].Execute()
    step("surface mesh", surf)

    def relabel():
        mu = meshing_utilities
        ids = mu.get_face_zones(filter="wing*")
        log("    wing zones:", ids, mu.convert_zone_ids_to_name_strings(zone_id_list=ids))
        out = {}
        for z in ids:
            nm = mu.convert_zone_ids_to_name_strings(zone_id_list=[z])[0]
            lo, hi = mu.get_bounding_box_of_zone_list(zone_id_list=[z])
            log("     ", z, nm, lo, hi, "labels:", mu.get_labels_on_face_zones(face_zone_id_list=[z]))
            if abs(hi[2] - lo[2]) < 1e-4 and abs(lo[2] - 3.0) < 1e-3:
                kind = "tip"
            elif lo[0] > 0.99:
                kind = "te"
            else:
                kind = "wing"
            out[nm] = kind
            if kind != "wing":
                try: mu.remove_labels_on_face_zones(face_zone_name_list=[nm], label_name_list=["wing"])
                except Exception as e: log("      remove ERR", e)
                mu.add_labels_on_face_zones(face_zone_name_list=[nm], label_name_list=[kind])
                mu.rename_face_zone(zone_id=z, new_name=kind)
        log("    after:", [(z, mu.convert_zone_ids_to_name_strings(zone_id_list=[z]), mu.get_labels_on_face_zones(face_zone_id_list=[z])) for z in mu.get_face_zones(filter="*")])
        return out
    if PHASE == 2:
        step("relabel wing zones", relabel)

    def desc():
        T["Describe Geometry"].Arguments.set_state({
            "SetupType": "The geometry consists of only fluid regions with no voids",
            "CappingRequired": "No",
            "WallToInternal": "No",
            "InvokeShareTopology": "No",
            "Multizone": "No",
        })
        T["Describe Geometry"].UpdateChildTasks(SetupTypeChanged=False)
        return T["Describe Geometry"].Execute()
    step("describe geometry", desc)

    def bnd():
        T["Update Boundaries"].Arguments.set_state({
            "BoundaryLabelList": ["inlet", "outlet", "symmetry", "wing"] + EXTRA_WALLS,
            "BoundaryLabelTypeList": ["velocity-inlet", "pressure-outlet", "symmetry", "wall"] + ["wall"] * len(EXTRA_WALLS),
        })
        return T["Update Boundaries"].Execute()
    step("update boundaries", bnd)

    step("update regions", lambda: T["Update Regions"].Execute())

    def bl():
        T["Add Boundary Layers"].Arguments.set_state({
            "BLControlName": "wing_bl",
            "OffsetMethodType": "uniform",
            "NumberOfLayers": N_LAYERS,
            "FirstHeight": FIRST_H,
            "Rate": BL_RATE,
            "FaceScope": {"GrowOn": "selected-labels"},
            "BlLabelList": BL_LABELS,
            "LocalPrismPreferences": LOCAL_PRISM,
        })
        return T["Add Boundary Layers"].AddChildAndUpdate(DeferUpdate=False)
    step("boundary layers", bl)

    try:
        pp = T["Generate the Volume Mesh"].Arguments.PrismPreferences
        for k in ["StairStep", "PrismStairStepOptions", "PrismKeepFirstLayer", "IgnoreInflation", "MergeBoundaryLayers", "PrismMaxAspectRatio", "NormalSmoothRelaxationFactor", "StairstepExposedQuads"]:
            a = getattr(pp, k)
            try: av = a.allowed_values()
            except Exception as e: av = "?"
            log("   pref", k, a(), av)
    except Exception as e:
        log("pref ERR", e)

    def vol():
        T["Generate the Volume Mesh"].Arguments.set_state({
            "VolumeFill": "poly-hexcore",
            "VolumeFillControls": {"HexMaxCellLength": HEX_MAX},
            "VolumeMeshPreferences": {"QualityMethod": "Orthogonal", "QualityWarningLimit": 0.1},
            "PrismPreferences": PRISM_PREFS,
        })
        return T["Generate the Volume Mesh"].Execute()
    step("volume mesh", vol)
    try:
        log("worst:", meshing_utilities.print_worst_quality_cell(cell_zone_list=["solid"], measure="Orthogonal Quality"))
    except Exception as e:
        log("worst ERR", e)

    def improve():
        T["Generate the Volume Mesh"].InsertNextTask(CommandName="ImproveVolumeMesh")
        T["Improve Volume Mesh"].Arguments.set_state({
            "QualityMethod": "Orthogonal",
            "CellQualityLimit": IMPROVE_LIMIT,
            **({"VMImprovePreferences": IMPROVE_PREFS} if globals().get("IMPROVE_PREFS") else {}),
        })
        log("improve args", T["Improve Volume Mesh"].Arguments())
        return T["Improve Volume Mesh"].Execute()
    if IMPROVE_LIMIT:
        step("improve volume mesh", improve)
    log("ALL DONE" if PHASE != 1 else "PHASE1 DONE")
except Exception:
    log("FAILED")
LOG.close()
