import traceback
L = open("fix_log.txt", "w")
def log(*a): L.write(" ".join(str(x) for x in a) + "\n"); L.flush()
S = solver.settings if hasattr(solver, "settings") else solver
try:
    S.file.read_case_data(file_name="ince.cas.h5")
    m = S.solution.methods
    m.spatial_discretization.gradient_scheme = "green-gauss-node-based"
    log("gradient", m.spatial_discretization.gradient_scheme())
    m.warped_face_gradient_correction.enable = True
    log("wfgc", m.warped_face_gradient_correction())
    m.high_order_term_relaxation.enable = True
    log("hotr", m.high_order_term_relaxation.enable())
    S.solution.monitor.report_files["kuvvet"].file_name = "fix_report.out"
    S.solution.run_calculation.iterate(iter_count=150)
    S.file.write_case_data(file_name="ince_fix.cas.h5")
    log("DONE")
except Exception:
    log(traceback.format_exc())
L.close()
