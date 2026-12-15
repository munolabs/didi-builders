"""Respaldo en imagen: 4 gráficos + tarjeta de hallazgos con la marca DiDi, unidos en un PNG.

Úsalo solo si piden una imagen (para pegar en un chat o en un documento).
La salida por defecto del skill es un dashboard interactivo.

Uso: python3 graficos_png.py <carpeta_con_csv> <carpeta_de_salida>
Espera campanas_limpio.csv y comentarios_clasificados.csv (kit del Taller DiDi Builders).
"""
import sys
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.patches as patches
import seaborn as sns
from PIL import Image

SRC = sys.argv[1].rstrip("/") + "/"
OUT = sys.argv[2]

# Estilo primero, fuente después (como pide el skill)
plt.style.use("seaborn-v0_8-whitegrid")
plt.rcParams.update({
    "figure.dpi": 150, "font.size": 11, "axes.titlesize": 13, "axes.titleweight": "bold",
    "axes.labelsize": 11, "xtick.labelsize": 10, "ytick.labelsize": 10, "legend.fontsize": 10,
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"], "axes.unicode_minus": False,
})
# Paleta de la guía marca-didi
BLUE, ORANGE, GREY, INK, SUB = "#0056EF", "#FC4C02", "#9A8F96", "#3C2F38", "#6E626B"
from matplotlib.colors import LinearSegmentedColormap
DIDI_SEQ = LinearSegmentedColormap.from_list("didi", ["#FFF4EF", "#FC4C02"])

d = pd.read_csv(SRC + "campanas_limpio.csv", parse_dates=["fecha"])
p = d[d.campana == "Adquisición pasajeros"]
k = p.dropna(subset=["inversion_cop"])
g = k.groupby(["ciudad", "canal"])[["inversion_cop", "primer_viaje"]].sum()
cpv = (g.inversion_cop / g.primer_viaje).unstack()
col_order = cpv.mean().sort_values().index.tolist()
row_order = ["Bogotá", "Medellín", "Cali", "Barranquilla", "Cartagena", "Bucaramanga", "Pereira"]
cpv = cpv.loc[row_order, col_order]

fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle("Campañas de adquisición de pasajeros · sep–nov 2026", fontsize=18, fontweight="bold", x=0.02, ha="left", y=0.995)
fig.text(0.02, 0.962, "Datos sintéticos del kit del Taller DiDi Builders · data/processed/campanas_limpio.csv y comentarios_clasificados.csv",
         fontsize=10.5, color=SUB, ha="left")

# A · Heatmap
ax = axes[0, 0]
sns.heatmap(cpv / 1000, annot=True, fmt=".1f", cmap=DIDI_SEQ, linewidths=0.6, ax=ax,
            cbar_kws={"label": "COP miles por primer viaje"}, annot_kws={"fontsize": 10})
ax.set_title("Meta cuesta 6× más que Apple Search Ads por primer viaje", loc="left")
ax.set_ylabel("")
ax.tick_params(axis="x", rotation=0)
ax.set_xticklabels([t.get_text().replace("Google ", "Google\n").replace("Apple ", "Apple\n") for t in ax.get_xticklabels()])
for (r, c, lab) in [("Barranquilla", "TikTok", "TikTok B/quilla"), ("Medellín", "Google Search", "")]:
    ax.add_patch(patches.Rectangle((col_order.index(c), row_order.index(r)), 1, 1, fill=False, edgecolor=INK, lw=2.5))
ax.set_xlabel("Recuadros: atípicos de TikTok y de Google Search. Meta Cali (39,0) está inflado por la semana sin medición;\nsin ella queda en 33,6. Cifras en miles de COP.", fontsize=9, color=SUB, labelpad=10)

# B · TikTok: CTR vs conversión
ax = axes[0, 1]
r = p[p.canal == "TikTok"].groupby("ciudad")[["impresiones", "clics", "registros", "primer_viaje"]].sum()
r["ctr"] = r.clics / r.impresiones * 100
r["conv"] = r.primer_viaje / r.registros * 100
others = r.drop("Barranquilla")
ax.scatter(others.ctr, others.conv, s=110, color=GREY, edgecolor="white", zorder=3, label="Otras 6 ciudades")
ax.scatter(r.loc["Barranquilla", "ctr"], r.loc["Barranquilla", "conv"], s=180, color=ORANGE, marker="D",
           edgecolor=INK, zorder=4, label="Barranquilla")
ax.annotate(f"Barranquilla\nCTR {r.loc['Barranquilla','ctr']:.1f}% · conversión {r.loc['Barranquilla','conv']:.1f}%".replace(".", ","),
            (r.loc["Barranquilla", "ctr"], r.loc["Barranquilla", "conv"]), xytext=(-150, 60), textcoords="offset points",
            fontsize=10, arrowprops=dict(arrowstyle="->", color=INK))
ax.annotate("Bogotá, Medellín, Cali,\nCartagena, Bucaramanga, Pereira", (others.ctr.mean(), others.conv.mean()),
            xytext=(30, -50), textcoords="offset points", fontsize=10, color=SUB, arrowprops=dict(arrowstyle="->", color=SUB))
ax.set_xlim(0, 3.5); ax.set_ylim(0, 50)
ax.set_xlabel("CTR (%)"); ax.set_ylabel("Registro → primer viaje (%)")
ax.set_title("TikTok Barranquilla atrae el doble de clics y convierte un tercio", loc="left")
ax.legend(loc="lower right", frameon=True)
for s in ("top", "right"): ax.spines[s].set_visible(False)

# C · Meta Cali
ax = axes[1, 0]
m = d[(d.ciudad == "Cali") & (d.canal == "Meta")].groupby("fecha")[["inversion_cop", "instalaciones"]].sum()
m = m.loc["2026-10-20":"2026-11-30"]
ax.axvspan(pd.Timestamp("2026-11-10"), pd.Timestamp("2026-11-16"), color="#f3c9c3", alpha=0.6, lw=0)
ax.plot(m.index, m.instalaciones, color=BLUE, lw=2.2, label="Instalaciones (eje izq.)")
ax2 = ax.twinx()
ax2.plot(m.index, m.inversion_cop / 1e6, color=ORANGE, lw=2, ls="--", label="Inversión, COP millones (eje der.)")
ax.set_ylim(0, 450); ax2.set_ylim(0, 4.5)
ax.set_ylabel("Instalaciones por día"); ax2.set_ylabel("Inversión por día (COP millones)")
ax2.grid(False)
ax.text(pd.Timestamp("2026-11-13"), 420, "10–16 nov:\ngasto ×1,8 e\ninstalaciones en 0", ha="center", va="top", fontsize=10, color="#9b2c1f")
ax.set_title("Meta Cali: el gasto sube y las instalaciones caen a cero", loc="left")
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, loc="lower left", frameon=True)
ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%d-%b"))
for s in ("top",): ax.spines[s].set_visible(False)

# D · Comentarios
ax = axes[1, 1]
c = pd.read_csv(SRC + "comentarios_clasificados.csv")
t = c.tema.value_counts().sort_values()
colors = [ORANGE if i == "Cupón no aplicó" else GREY for i in t.index]
labels = [x.replace("Conductores: registro y condiciones", "Conductores: registro\ny condiciones").replace("Buen servicio del conductor", "Buen servicio\ndel conductor") for x in t.index]
bars = ax.barh(labels, t.values, color=colors, hatch=None)
for b, v in zip(bars, t.values):
    ax.text(v + 1.2, b.get_y() + b.get_height() / 2, f"{v}", va="center", fontsize=10)
bars[list(t.index).index("Cupón no aplicó")].set_hatch("//")
ax.set_xlim(0, 110)
ax.set_xlabel("Comentarios (noviembre 2026, n = 420)")
ax.set_title("La queja #1 es el cupón que no aplicó: 93 de 420", loc="left")
cu = c[c.tema == "Cupón no aplicó"]
ax.text(108, 0.2, f"Todos entre el {pd.to_datetime(cu.fecha).min():%d} y el {pd.to_datetime(cu.fecha).max():%d} de nov;\n32 nombran VIAJA50 explícitamente",
        ha="right", va="bottom", fontsize=9.5, color=SUB)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="y", visible=False)

plt.tight_layout(rect=(0, 0, 1, 0.95))
plt.subplots_adjust(hspace=0.36, wspace=0.42)
plt.savefig(OUT + "/graficos.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close()

# Tarjeta de hallazgos
fig, ax = plt.subplots(figsize=(16, 11), dpi=150)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
INK2, ACCENT, DANGER, SUCCESS = "#3C2F38", "#0056EF", "#FC4C02", "#3AA537"
BG, LINE = "#FFFFFF", "#E9E8E9"
ax.text(50, 95, "Cuatro hallazgos antes de mover presupuesto", ha="center", fontsize=24, fontweight="bold", color=INK2)
ax.text(50, 91, "Campañas de adquisición de pasajeros, sep–nov 2026 · datos sintéticos del kit del taller", ha="center", fontsize=11, color=SUB)
ax.plot([15, 85], [88, 88], color=LINE, lw=1)
apple = cpv["Apple Search Ads"].mean(); meta = cpv["Meta"].mean()
cards = [
    (4, 50, 44, 33, "1", SUCCESS, "Apple Search Ads es el canal más barato", f"COP {apple/1000:.1f} mil".replace(".", ","),
     "por primer viaje, promedio de las 7 ciudades", f"Meta promedia COP {meta/1000:.1f} mil: unas {meta/apple:.0f} veces más.\nRevisar volumen disponible antes de mover presupuesto.".replace(".", ",", 1)),
    (52, 50, 44, 33, "2", DANGER, "TikTok Barranquilla no convierte", "13,1%",
     "de registros llega a primer viaje (Bogotá: 42,3%)", "Tiene el CTR más alto de TikTok, pero su primer viaje\ncuesta COP 34.758 contra 21.451 en Bogotá."),
    (4, 13, 44, 33, "3", DANGER, "Meta Cali: falla de medición", "0",
     "instalaciones del 10 al 16 de nov", "El gasto subió 1,8× y los clics siguieron llegando.\nEsa semana no se debe usar como base de comparación."),
    (52, 13, 44, 33, "4", ACCENT, "El cupón es la queja número uno", "93 / 420",
     "comentarios de noviembre, del 17 al 26", "Revisar condiciones y vigencia de VIAJA50 y del\ncupón de bienvenida en esas fechas."),
]
for x, y, w, h, badge, color, title, kpi, kl, body in cards:
    ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.2", lw=1.5, edgecolor=LINE, facecolor=BG, zorder=1))
    ax.add_patch(patches.Rectangle((x + 0.5, y + 1), 0.6, h - 2, facecolor=color, zorder=2))
    ax.text(x + 3.5, y + h - 4, badge, fontsize=22, fontweight="bold", color=color, va="top")
    ax.text(x + 9, y + h - 4.5, title, fontsize=14, fontweight="bold", color=INK2, va="top")
    ax.text(x + 3.5, y + h - 13, kpi, fontsize=28, fontweight="bold", color=color, va="top")
    ax.text(x + 3.5, y + h - 19.5, kl, fontsize=10, color=SUB, va="top")
    ax.text(x + 3.5, y + h - 23, body, fontsize=10.5, color=INK2, va="top", linespacing=1.6)
ax.add_patch(patches.FancyBboxPatch((4, 2), 92, 6, boxstyle="round,pad=0.3,rounding_size=1", lw=0, facecolor=INK2))
ax.text(50, 5, "Medir hasta el primer viaje y validar la medición antes de recortar o escalar un canal.",
        ha="center", va="center", fontsize=13, fontweight="bold", color="white")
plt.savefig(OUT + "/hallazgos.png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close()

# Unir verticalmente
a, b = Image.open(OUT + "/graficos.png"), Image.open(OUT + "/hallazgos.png")
W = max(a.width, b.width)
def pad(im):
    if im.width == W: return im
    n = Image.new("RGB", (W, im.height), (255, 255, 255)); n.paste(im, ((W - im.width) // 2, 0)); return n
a, b = pad(a.convert("RGB")), pad(b.convert("RGB"))
gap = 30
out = Image.new("RGB", (W, a.height + b.height + gap), (255, 255, 255))
out.paste(a, (0, 0)); out.paste(b, (0, a.height + gap))
out.save(OUT + "/campanas-graficos-y-hallazgos.png")
print("ok", a.size, b.size, out.size, f"apple={apple:.0f} meta={meta:.0f} ratio={meta/apple:.2f}")
