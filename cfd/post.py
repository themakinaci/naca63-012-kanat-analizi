# Son islem nesneleri: z = 1.5 m duzlemi ve konturlar
import traceback
L = open(CASE + "_post_log.txt", "w")
def log(*a): L.write(" ".join(str(x) for x in a) + "\n"); L.flush()
S = solver.settings if hasattr(solver, "settings") else solver
try:
    S.results.surfaces.plane_surface["z_orta"] = {"method": "xy-plane", "z": 1.5}
    S.results.surfaces.plane_surface["z_kok"] = {"method": "xy-plane", "z": 0.3}
    g = S.results.graphics.contour
    g["p_kanat"] = {"field": "pressure", "surfaces_list": ["wing", "te", "tip"]}
    g["v_orta"] = {"field": "velocity-magnitude", "surfaces_list": ["z_orta"]}
    g["p_orta"] = {"field": "pressure", "surfaces_list": ["z_orta"]}
    g["yplus"] = {"field": "y-plus", "surfaces_list": ["wing", "te", "tip"]}
    for nm, lo, hi in (("v_orta", 0.0, 12.0), ("yplus", 0.0, 5.0)):
        try:
            g[nm].range_options = {"auto_range": False, "minimum": lo, "maximum": hi, "clip_to_range": False}
            log("range", nm, g[nm].range_options())
        except Exception as e:
            log("range ERR", nm, e)
    pic = S.results.graphics.picture
    try:
        pic.use_window_resolution = False
        pic.x_resolution = 1600; pic.y_resolution = 1000
        log("pic", pic.x_resolution(), pic.y_resolution())
    except Exception as e:
        log("pic ERR", e)
    log("OK", list(g.keys()))
except Exception:
    log(traceback.format_exc())
L.close()
