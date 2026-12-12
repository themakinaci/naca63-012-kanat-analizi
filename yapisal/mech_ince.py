# Mechanical (Static Structural) scripti - 2 mm Al kabuk kanat
# Workbench batch icinden SendCommand ile ya da Mechanical > Automation > Scripting konsoluna yapistirilarak calisir.
import os, traceback
OUT = r"D:\Odev\Kanat\yapisal"
SIZES = [0.0145, 0.0105]
NAMES = ["orta", "ince"]
f = open(os.path.join(OUT, "mech_sonuc_orta_ince.txt"), "w")
def L(*a):
    f.write(" ".join(str(x) for x in a) + "\n"); f.flush()

try:
    analysis = Model.Analyses[0]
    geo = Model.Geometry
    bodies = geo.GetChildren(DataModelObjectCategory.Body, True)
    L("govde sayisi", len(bodies))
    for b in bodies:
        b.Thickness = Quantity("2 [mm]")
        b.Material = "Aluminum Alloy"
        L("govde", b.Name, "kalinlik", b.Thickness, "malzeme", b.Material)

    # Geometri varliklari: kok kenarlari (z = 0) ve tum yuzler
    gb = DataModel.GeoData.Assemblies[0].Parts[0].Bodies[0]
    root_ids = [e.Id for e in gb.Edges
                if all(abs(v.Z) < 1e-6 for v in e.Vertices) and abs(e.Centroid[2]) < 1e-6]
    face_ids = [fc.Id for fc in gb.Faces]
    L("kok kenar", len(root_ids), "yuz", len(face_ids), "toplam alan", sum(fc.Area for fc in gb.Faces))

    sel_root = ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities); sel_root.Ids = root_ids
    sel_face = ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities); sel_face.Ids = face_ids
    ns_root = Model.AddNamedSelection(); ns_root.Name = "kok"; ns_root.Location = sel_root
    ns_face = Model.AddNamedSelection(); ns_face.Name = "kanat_yuzleri"; ns_face.Location = sel_face

    fixed = analysis.AddFixedSupport(); fixed.Location = ns_root

    # Imported Load klasoru (External Data baglantisindan gelir)
    ilg = [c for c in analysis.Children if c.GetType().Name == "ImportedLoadGroup"]
    L("imported load group", len(ilg))
    ip = ilg[0].AddImportedPressure()
    ip.Location = ns_face

    sol = analysis.Solution
    td = sol.AddTotalDeformation()
    es = sol.AddEquivalentStress()
    fr = sol.AddForceReaction(); fr.BoundaryConditionSelection = fixed
    mr = sol.AddMomentReaction(); mr.BoundaryConditionSelection = fixed
    try:
        # Fluent'teki gibi moment global orijine (0,0,0) gore toplansin
        mr.Summation = MomentsAtSummationPointType.OrientationSystem
        L("moment toplama noktasi", mr.Summation)
    except Exception as e:
        L("moment summation ayarlanamadi (varsayilan centroid; Mx icin fark yok)", e)

    mesh = Model.Mesh
    mesh.ElementOrder = ElementOrder.Linear
    for name, h in zip(NAMES, SIZES):
        mesh.ElementSize = Quantity("%g [m]" % h)
        mesh.GenerateMesh()
        L("== mesh", name, "h =", h, "dugum", mesh.Nodes, "eleman", mesh.Elements)
        if mesh.Elements > 62000:  # kabuk + basinc yuzey elemanlari toplami Student 128k sinirini asmasin
            L("   128k dugum sinirini asiyor, atlandi"); continue
        L("   import load..."); ip.ImportLoad(); L("   cozuluyor...")
        sol.Solve(True)
        L("   durum", sol.Status)
        L("   toplam deformasyon max [m]", td.Maximum)
        L("   esdeger gerilme max [Pa]", es.Maximum)
        L("   tepki kuvveti X Y Z [N]", fr.XAxis, fr.YAxis, fr.ZAxis, "toplam", fr.Total)
        L("   tepki momenti X Y Z [N m]", mr.XAxis, mr.YAxis, mr.ZAxis, "toplam", mr.Total)
        for obj, tag in ((td, "deformasyon"), (es, "gerilme"), (ip, "basinc")):
            try:
                obj.Activate()
                Graphics.Camera.SetFit()
                Graphics.ExportImage(os.path.join(OUT, "%s_%s.png" % (name, tag)), GraphicsImageExportFormat.PNG)
            except Exception as e:
                L("   resim hatasi", tag, e)
    L("MECH DONE")
except Exception:
    L("HATA"); L(traceback.format_exc())
f.close()
