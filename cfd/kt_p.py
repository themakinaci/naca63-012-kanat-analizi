# p_kanat konturunu post.py'deki ayarlarla yeniden olustur, global range'i raporla ve kapat
import traceback
L = open("kt_p_log.txt", "w")
def log(*a): L.write(" ".join(str(x) for x in a) + "\n"); L.flush()
S = solver.settings if hasattr(solver, "settings") else solver
try:
    g = S.results.graphics.contour
    g["p_kanat"] = {"field": "pressure", "surfaces_list": ["wing", "te", "tip"]}
    log("post.py ayariyla:", g["p_kanat"].range_options())
    log("node_values:", g["p_kanat"].node_values())
    g["p_kanat"].range_options.global_range = False
    log("degistirildi:", g["p_kanat"].range_options())
    pic = S.results.graphics.picture
    pic.use_window_resolution = False
    pic.x_resolution = 1600; pic.y_resolution = 1000
    log("OK")
except Exception:
    log(traceback.format_exc())
L.close()
