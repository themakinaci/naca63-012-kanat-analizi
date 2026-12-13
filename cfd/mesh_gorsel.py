# Mesh goruntuleri icin kesit duzlemleri ve mesh nesneleri
import traceback
L = open(CASE + "_mesh_gorsel_log.txt", "w")
def log(*a): L.write(" ".join(str(x) for x in a) + "\n"); L.flush()
S = solver.settings if hasattr(solver, "settings") else solver
try:
    S.results.surfaces.plane_surface["z_orta"] = {"method": "xy-plane", "z": 1.5}
    S.results.surfaces.plane_surface["x_uc"] = {"method": "yz-plane", "x": 0.3}
    m = S.results.graphics.mesh
    for nm, srf in (("m_z", ["z_orta"]), ("m_x", ["x_uc"])):
        m[nm] = {"surfaces_list": srf, "options": {"nodes": False, "edges": True, "faces": False}}
        try:
            m[nm].coloring.option = "manual"
            m[nm].coloring.manual.edges = "black"
        except Exception as e:
            log("renk ERR", e)
        log(nm, m[nm]())
    pic = S.results.graphics.picture
    pic.use_window_resolution = False
    pic.x_resolution = 1600; pic.y_resolution = 1000
    log("OK")
except Exception:
    log(traceback.format_exc())
L.close()
