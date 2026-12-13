# Ince cozume 650. iterasyondan 200 iterasyon devam (ayarlar case dosyasindan aynen)
import traceback
L = open("devam_log.txt", "w")
def log(*a): L.write(" ".join(str(x) for x in a) + "\n"); L.flush()
S = solver.settings if hasattr(solver, "settings") else solver
try:
    m = S.solution.methods
    log("yontem:", m.p_v_coupling.flow_scheme(), m.spatial_discretization.gradient_scheme(),
        m.warped_face_gradient_correction.enable(), m.high_order_term_relaxation.enable())
    S.solution.monitor.report_files["kuvvet"].file_name = "ince_devam_report.out"
    log("baslangic iterasyonu tamam, cozuluyor")
    S.solution.run_calculation.iterate(iter_count=200)
    S.file.write_case_data(file_name="ince_devam.cas.h5")
    log("DONE")
except Exception:
    log(traceback.format_exc())
L.close()
