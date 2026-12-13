# Sonuclarin bagimsiz el hesabi kontrolleri.  Calistir: python kontrol/el_hesabi.py
# Girdiler: profil dosyasi, Fluent ince mesh kanat basinci (cfd/veri/ince_wing_p.csv),
# Mechanical ince mesh tepkileri (yapisal/sonuc/mech_sonuc_orta_ince.txt).
import csv, math, os
import numpy as np

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
yol = lambda *p: os.path.join(KOK, *p)
integ = np.trapezoid if hasattr(np, "trapezoid") else np.trapz

rho, U, S = 1.225, 7.3, 3.0
q = 0.5 * rho * U**2
print("1) Tasima, CL'den")
CL_ince = 0.38243
print("   q = %.2f Pa,  L = CL*q*S = %.2f N  (Fluent ince: 37,45 N)" % (q, CL_ince * q * S))

print("2) Kanat yuzey basinci araligi (Fluent ince -> Mechanical'a aktarilan)")
p = []
with open(yol("cfd", "veri", "ince_wing_p.csv")) as f:
    r = csv.reader(f); next(r)
    for satir in r:
        try: p.append(float(satir[4]))
        except (ValueError, IndexError): pass
p = np.array(p)
print("   dugum %d,  min %.1f Pa (Cp %.2f),  max %.1f Pa (Cp %.2f)" % (len(p), p.min(), p.min() / q, p.max(), p.max() / q))

print("3) Kordo yonunde basinc merkezi (Mechanical tepkileri)")
Fy, Mx, Mz = 37.504395, 50.854097, 9.303872   # yapisal/mech_sonuc_orta_ince.txt, ince 10,5 mm
print("   x_cp = Mz/Fy = %.3f m  (XFLR5 3B XCP: 0,241 m)" % (Mz / Fy))
print("   z_cp = Mx/Fy = %.3f m = yarim acikligin %%%.1f'i" % (Mx / Fy, 100 * Mx / Fy / 3.0))

print("4) Ince cidarli kiris yaklasimi (2 mm Al kabuk)")
pts = []
for satir in open(yol("geometri", "NACA63-012_DM_um_kut.txt")):
    s = satir.split()
    if len(s) == 5 and s[0] == "1":
        pts.append((float(s[2]) / 1e6, float(s[3]) / 1e6))
pts = np.array(pts + [(1.0, -0.001), (1.0, 0.001)])        # firar kenari yuzu ile kapat
t, E, L = 0.002, 71e9, 3.0                                  # Ansys Aluminum Alloy: E = 71 GPa
x, y = pts[:, 0], pts[:, 1]
dx, dy = np.diff(x), np.diff(y); ds = np.hypot(dx, dy); ym = (y[:-1] + y[1:]) / 2
yc = (ds * ym).sum() / ds.sum()
I = (t * ds * ((ym - yc)**2 + dy**2 / 12)).sum()
print("   cevre %.3f m,  I = %.3e m^4" % (ds.sum(), I))
F = 37.42
for ad, sekil in (("duzgun yayili", lambda z: np.ones_like(z)), ("eliptik", lambda z: np.sqrt(1 - (z / L)**2))):
    z = np.linspace(0, L, 3001); w = sekil(z); w = w / integ(w, z) * F
    M = np.array([integ(w[i:] * (z[i:] - z[i]), z[i:]) for i in range(len(z))])
    k = M / (E * I)
    th = np.concatenate([[0], np.cumsum((k[1:] + k[:-1]) / 2 * np.diff(z))])
    d = np.concatenate([[0], np.cumsum((th[1:] + th[:-1]) / 2 * np.diff(z))])
    print("   %-14s kok momenti %.1f N*m, uc sehimi %.3f mm" % (ad, M[0], d[-1] * 1e3))
ymax = np.abs(y - yc).max()
print("   kokte egilme gerilmesi (Mx = %.2f N*m): %.2f MPa" % (Mx, Mx * ymax / I / 1e6))
print("   (Mechanical: uc 0,234 mm; tekil kok kosesinde maks. 0,87 MPa)")
