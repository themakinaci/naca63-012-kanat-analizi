# Fluent cozucu kurulumu - NACA 63-012 yarim kanat, Re = 5e5, alfa = 5 derece, k-omega SST
# Once p_<ad>.py okunur: CASE (mesh adi), ITER (iterasyon sayisi), MESH_DIR
import os, traceback

LOG = open(CASE + "_solve_log.txt", "w")
def log(*a):
    LOG.write(" ".join(str(x) for x in a) + "\n"); LOG.flush()

def step(title, fn, critical=True):
    log("==> " + title)
    try:
        r = fn(); log("    OK", r if r is not None else ""); return r
    except Exception:
        log(traceback.format_exc())
        if critical: raise

S = solver.settings if hasattr(solver, "settings") else solver
WALLS = ["wing", "te", "tip"]
MU = 1.225 * 1.461e-5          # dinamik viskozite = rho * nu

try:
    step("read mesh", lambda: S.file.read_case(file_name=os.path.join(MESH_DIR, MESH + ".msh.h5")))
    step("mesh check", lambda: S.mesh.check(), critical=False)

    def models():
        S.setup.models.viscous.model = "k-omega"
        S.setup.models.viscous.k_omega_model = "sst"
        return S.setup.models.viscous.k_omega_model()
    step("k-omega SST", models)

    def material():
        air = S.setup.materials.fluid["air"]
        air.density.option = "constant"; air.density.value = 1.225
        air.viscosity.option = "constant"; air.viscosity.value = MU
        return (air.density.value(), air.viscosity.value())
    step("air 1.225 / mu", material)

    def bcs():
        bc = S.setup.boundary_conditions
        log("    zones: vi", list(bc.velocity_inlet.keys()), "po", list(bc.pressure_outlet.keys()),
            "sym", list(bc.symmetry.keys()), "wall", list(bc.wall.keys()))
        vi = bc.velocity_inlet["inlet"]
        vi.momentum.velocity_specification_method = "Components"
        vi.momentum.velocity_components = [7.275, 0.636, 0.0]
        vi.turbulence.turbulence_specification = "Intensity and Viscosity Ratio"
        vi.turbulence.turbulent_intensity = 0.01
        vi.turbulence.turbulent_viscosity_ratio = 10
        po = bc.pressure_outlet["outlet"]
        po.momentum.gauge_pressure = 0
        po.turbulence.turbulence_specification = "Intensity and Viscosity Ratio"
        po.turbulence.turbulent_intensity = 0.01
        po.turbulence.turbulent_viscosity_ratio = 10
        return vi.momentum.velocity_components()
    step("boundary conditions", bcs)

    def refs():
        r = S.setup.reference_values
        r.area = 3.0; r.length = 1.0; r.density = 1.225; r.velocity = 7.3; r.viscosity = MU
        return (r.area(), r.length(), r.density(), r.velocity())
    step("reference values", refs)

    def reports():
        rd = S.solution.report_definitions
        drag_v = [0.9962, 0.0872, 0.0]; lift_v = [-0.0872, 0.9962, 0.0]
        rd.drag["cd"] = {"zones": WALLS, "force_vector": drag_v, "report_output_type": "Drag Coefficient"}
        rd.lift["cl"] = {"zones": WALLS, "force_vector": lift_v, "report_output_type": "Lift Coefficient"}
        rd.drag["drag_n"] = {"zones": WALLS, "force_vector": drag_v, "report_output_type": "Drag Force"}
        rd.lift["lift_n"] = {"zones": WALLS, "force_vector": lift_v, "report_output_type": "Lift Force"}
        rd.force["fy_n"] = {"zones": WALLS, "force_vector": [0.0, 1.0, 0.0]}
        rd.moment["mx_nm"] = {"zones": WALLS, "mom_center": [0.0, 0.0, 0.0], "mom_axis": [1.0, 0.0, 0.0],
                              "report_output_type": "Moment"}
        rf = S.solution.monitor.report_files
        rf["kuvvet"] = {"file_name": CASE + "_report.out", "report_defs": ["cl", "cd", "lift_n", "drag_n", "fy_n", "mx_nm"],
                        "print": True}
        return list(rd.drag.keys()) + list(rd.lift.keys())
    step("report definitions", reports)

    def residuals():
        eq = S.solution.monitor.residual.equations
        for k in eq.keys():
            eq[k].absolute_criteria = 1e-6   # iterasyon sayisi ile duracak; kriter dusuk tutuldu
        return list(eq.keys())
    step("residual criteria", residuals, critical=False)

    def methods():
        m = S.solution.methods
        m.p_v_coupling.flow_scheme = "Coupled"
        # Poly / yuksek en-boy oranli hucreler icin saglam gradyan ayarlari
        m.spatial_discretization.gradient_scheme = "green-gauss-node-based"
        m.warped_face_gradient_correction.enable = True
        m.high_order_term_relaxation.enable = True
        return (m.p_v_coupling.flow_scheme(), m.spatial_discretization.gradient_scheme(),
                m.warped_face_gradient_correction.enable(), m.high_order_term_relaxation.enable())
    step("coupled scheme + gradient", methods)

    step("hybrid init", lambda: S.solution.initialization.hybrid_initialize())
    step("iterate %d" % ITER, lambda: S.solution.run_calculation.iterate(iter_count=ITER))
    step("write case/data", lambda: S.file.write_case_data(file_name=CASE + ".cas.h5"))
    log("SOLVE DONE")
except Exception:
    log("FAILED")
LOG.close()
