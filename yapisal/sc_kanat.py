# Python Script, API Version = V261
# NACA 63-012 kanat, 2 mm kut firar kenari, yarim aciklik 3 m.
# Kati govde uretilir, kok yuzu (z = 0) silinerek ici bos yuzey govdesine (kabuk) cevrilir.
import math
OUT = r"D:\Odev\Kanat\yapisal"
log = open(OUT + r"\sc_log.txt", "w")
def L(*a):
    log.write(" ".join(str(x) for x in a) + "\n"); log.flush()

try:
    ClearAll()
    # Profil: tamsayi mikrometre, sirasi TE ust -> LE -> TE alt (DesignModeler dosyasi)
    rows = []
    for line in open(r"D:\Odev\Kanat\NACA63-012_DM_um.txt"):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        p = s.split()
        if p[0] == "1":
            rows.append((float(p[2]) * 1e-6, float(p[3]) * 1e-6))
    L("nokta", len(rows), rows[0], rows[-1])
    # Ust ve alt yuzeyleri LE noktasindan ayir
    ile = min(range(len(rows)), key=lambda i: rows[i][0])
    upper = rows[:ile + 1]          # TE ust -> LE
    lower = rows[ile:]              # LE -> TE alt
    def pts(seq):
        lst = List[Point]()
        for (x, y) in seq:
            lst.Add(Point.Create(x, y, 0.0))
        return lst
    cu = CurveSegment.Create(NurbsCurve.CreateThroughPoints(False, pts(upper), 1e-7))
    cl = CurveSegment.Create(NurbsCurve.CreateThroughPoints(False, pts(lower), 1e-7))
    p_te_up = Point.Create(upper[0][0], upper[0][1], 0.0)
    p_te_lo = Point.Create(lower[-1][0], lower[-1][1], 0.0)
    cte = CurveSegment.Create(p_te_lo, p_te_up)
    L("TE", p_te_up, p_te_lo)
    boundary = List[ITrimmedCurve]()
    boundary.Add(cu); boundary.Add(cl); boundary.Add(cte)
    prof = Profile(Plane.PlaneXY, boundary)
    solid = Body.ExtrudeProfile(prof, 3.0)
    L("kati hacim", solid.Volume, "yuz", solid.Faces.Count)
    # Kok yuzunu (z = 0 duzlemi) sil -> acik kabuk
    root = [f for f in solid.Faces if abs(f.GetBoundingBox(Matrix.Identity).MaxCorner.Z) < 1e-9]
    L("kok yuzu", len(root))
    keep = List[type(root[0])]()
    for fc in solid.Faces:
        if fc not in root:
            keep.Add(fc)
    shell = solid.CopyFaces(keep)
    L("kabuk yuz", shell.Faces.Count, "alan", sum(f.Area for f in shell.Faces), "kapali mi", shell.IsClosed)
    db = DesignBody.Create(GetRootPart(), "kanat_kabuk", shell)
    L("design body", db.Name, db.Shape.PieceCount if hasattr(db.Shape, "PieceCount") else "")
    DocumentSave.Execute(OUT + r"\kanat_kabuk.scdoc")
    L("KAYDEDILDI")
except Exception as e:
    import traceback
    L("HATA", e)
    L(traceback.format_exc())
log.close()
