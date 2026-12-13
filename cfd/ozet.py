# Fluent cozumlerinden sayilari toplar: python ozet.py kaba orta ince
import sys, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def bul(ad):
    """Calisma klasorunde yoksa depodaki alt klasorlere bakar (veri/, loglar/)."""
    for d in (".", "veri", "loglar"):
        if os.path.exists(os.path.join(d, ad)):
            return os.path.join(d, ad)
    return ad

def report(case):
    rows = []
    for line in open(bul(case + "_report.out")):
        p = line.split()
        if p and p[0].isdigit():
            rows.append([float(x) for x in p])
    return rows   # iter cl cd lift_n drag_n fy_n mx_nm

def wall_forces(case):
    """wall-forces tablolarindan Net satirini (basinc, viskoz, toplam vektorleri) okur."""
    t = open(bul(case + "_tr.txt"), encoding="utf-8", errors="ignore").read()
    out = {}
    for m in re.finditer(r"wall-forces yes ([-\d. ]+?) no(.*?)\nNet\s+\(([^)]*)\)\s+\(([^)]*)\)\s+\(([^)]*)\)", t, re.S):
        d = tuple(float(v) for v in m.group(1).split())
        out[d] = [tuple(float(v) for v in m.group(k).split()) for k in (3, 4, 5)]
    return out

def surf(case, key):
    t = open(bul(case + "_tr.txt"), encoding="utf-8", errors="ignore").read()
    i = t.find(key)
    seg = t[i:i + 1500].split("\n>")[0]
    return {m.group(1): float(m.group(2)) for m in re.finditer(r"^\s+(wing|te|tip|Net)\s+([-\d.eE+]+)\s*$", seg, re.M)}

def cells(case):
    t = open(bul(case + "_tr.txt"), encoding="utf-8", errors="ignore").read()
    m = re.search(r"([\d,]+) cells", t)
    return m.group(1) if m else "?"

for c in sys.argv[1:]:
    if not os.path.exists(bul(c + "_report.out")):
        print(c, ": rapor yok"); continue
    r = report(c); last = r[-1]; n = len(r)
    w = r[-100:] if n >= 100 else r
    def var(i):
        vals = [x[i] for x in w]; m = sum(vals) / len(vals)
        return 100 * (max(vals) - min(vals)) / abs(m) if m else float("nan")
    print("=== %s : %d iterasyon" % (c, int(last[0])))
    print("  CL = %.5f   CD = %.5f   L/D = %.2f" % (last[1], last[2], last[1] / last[2]))
    print("  Tasima = %.3f N  Surukleme = %.4f N  Fy(toplam) = %.3f N  Mx = %.3f N.m" % (last[3], last[4], last[5], last[6]))
    print("  son 100 iterasyonda degisim: CL %.3f%%  CD %.3f%%  Mx %.3f%%" % (var(1), var(2), var(6)))
    m = lambda i: sum(x[i] for x in r[-100:]) / len(r[-100:])
    print("  son 100 it. ortalamasi: CL %.5f  CD %.5f  Tasima %.3f N  Surukleme %.4f N  Mx %.3f N.m" % (m(1), m(2), m(3), m(4), m(6)))
    wf = wall_forces(c)
    if (0.0, 1.0, 0.0) in wf:
        p, v, tot = wf[(0.0, 1.0, 0.0)]
        print("  Dikey kuvvet (0,1,0): basinc %.4f N, viskoz %.4f N, toplam %.4f N" % (p[1], v[1], tot[1]))
    print("  y+ alan ort.:", surf(c, "Area-Weighted Average"))
    print("  y+ max     :", surf(c, "Maximum of Facet Values"))
