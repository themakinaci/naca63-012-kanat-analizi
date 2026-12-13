# Fluent transcript'lerinden residual ve CL/CD yakinsama grafikleri.  Calistir: python kontrol/yakinsama.py
# Kaynak: cfd/loglar/kaba_tr.txt, cfd/loglar/orta_tr.txt, ince = cfd/eski/ince_tr_ilk500.txt (1-500) + cfd/loglar/fix_tr.txt (501-650)
import os, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
VIRGUL = FuncFormatter(lambda x, _: ("%g" % x).replace(".", ","))

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFD = os.path.join(KOK, "cfd")
SATIR = re.compile(r"^\s*(\d+)((?:\s+-?\d\.\d+e[+-]\d+){12})")
ADLAR = ["continuity", "x-velocity", "y-velocity", "z-velocity", "k", "omega", "mx_nm", "fy_n", "lift_n", "drag_n", "cl", "cd"]

def oku(*dosyalar):
    veri = {}
    for d in dosyalar:
        yol = os.path.join(CFD, "loglar", d)
        if not os.path.exists(yol):
            yol = os.path.join(CFD, d)
        for s in open(yol, encoding="utf-8", errors="ignore"):
            m = SATIR.match(s)
            if m:
                veri[int(m.group(1))] = [float(v) for v in m.group(2).split()]
    it = sorted(veri)
    return it, {a: [veri[i][k] for i in it] for k, a in enumerate(ADLAR)}

MESH = {"Kaba": oku("kaba_tr.txt"), "Orta": oku("orta_tr.txt"),
        "İnce": oku(os.path.join("eski", "ince_tr_ilk500.txt"), "fix_tr.txt")}
RENK = {"Kaba": "#257de0", "Orta": "#f47230", "İnce": "#00b894"}
YAZI, IKINCIL, IZGARA = "#1f1f1f", "#6b6b6b", "#e6e6e6"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": IKINCIL, "axes.labelcolor": YAZI,
                     "xtick.color": IKINCIL, "ytick.color": IKINCIL, "axes.spines.top": False, "axes.spines.right": False})

# 1) CL ve CD yakinsamasi: iki ayri panel (tek eksen kurali)
fig, axs = plt.subplots(2, 1, figsize=(8, 6.2), sharex=True)
for ax, ad, ylab, lim in ((axs[0], "cl", "CL", (0.34, 0.40)), (axs[1], "cd", "CD", (0.017, 0.024))):
    etiket = []
    for m, (it, v) in MESH.items():
        ax.plot(it, v[ad], color=RENK[m], lw=1.6, label=m)
        etiket.append([sum(v[ad][-100:]) / 100, m])
    etiket.sort()
    bosluk = (lim[1] - lim[0]) * 0.07          # etiketler arasi en az mesafe
    etiket[0].append(etiket[0][0])
    for i in range(1, len(etiket)):
        etiket[i].append(max(etiket[i][0], etiket[i - 1][-1] + bosluk))
    for ort, m, yy in etiket:
        ax.text(665, yy, "%s %s" % (m, (("%.4f" if ad == "cl" else "%.5f") % ort).replace(".", ",")),
                va="center", fontsize=8.5, color=YAZI)
    ax.yaxis.set_major_formatter(VIRGUL)
    ax.set_ylim(*lim); ax.set_ylabel(ylab); ax.grid(color=IZGARA, lw=0.8); ax.set_axisbelow(True)
    ax.axvline(500, color=IKINCIL, lw=0.8, ls=":")
axs[0].legend(frameon=False, ncol=3, loc="lower left", bbox_to_anchor=(0.0, 1.0))
axs[1].set_xlabel("İterasyon")
fig.suptitle("CL ve CD yakınsaması (etiketler: son 100 iterasyon ortalaması)", x=0.1, ha="left", fontsize=11, color=YAZI)
fig.subplots_adjust(right=0.80, hspace=0.12, top=0.86)
fig.savefig(os.path.join(CFD, "gorseller", "yakinsama_cl_cd.png"), dpi=160)

# 2) Residual'lar: mesh basina bir panel, ayni log ekseni
RES = ["continuity", "x-velocity", "y-velocity", "z-velocity", "k", "omega"]
RRENK = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"]
fig, axs = plt.subplots(1, 3, figsize=(11, 3.8), sharey=True)
for ax, (m, (it, v)) in zip(axs, MESH.items()):
    for r, c in zip(RES, RRENK):
        ax.semilogy(it, v[r], color=c, lw=1.2, label=r)
    ax.set_title(m, loc="left", fontsize=11, color=YAZI); ax.set_xlabel("İterasyon")
    ax.grid(color=IZGARA, lw=0.8, which="major"); ax.set_axisbelow(True)
    if m == "İnce": ax.axvline(500, color=IKINCIL, lw=0.8, ls=":")
axs[0].set_ylabel("Ölçeklenmiş residual")
axs[2].legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(1.0, 1.0))
fig.subplots_adjust(right=0.86, wspace=0.08, bottom=0.15)
fig.savefig(os.path.join(CFD, "gorseller", "yakinsama_residual.png"), dpi=160)

for m, (it, v) in MESH.items():
    print(m, "iterasyon", it[-1], "son residual:", ", ".join("%s %.1e" % (r, v[r][-1]) for r in RES))
