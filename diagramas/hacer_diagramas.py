"""Genera los diagramas del proyecto (funcionalidad, arquitectura y flujo) como PNG."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse, Polygon

AZUL, SUAVE, GRIS = "#1F2A44", "#E8EDF7", "#5A6472"
AQUI = os.path.dirname(os.path.abspath(__file__))


def lienzo(w, h, titulo):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, w * 10); ax.set_ylim(0, h * 10); ax.axis("off")
    ax.set_title(titulo, color=AZUL, fontsize=14, fontweight="bold")
    return fig, ax


def caja(ax, x, y, w, h, txt, redondo=False, fc=SUAVE):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=%d" % (6 if redondo else 1),
                                fc=fc, ec=AZUL, lw=1.4))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=9, color=AZUL)


def rombo(ax, cx, cy, w, h, txt):
    ax.add_patch(Polygon([(cx, cy + h / 2), (cx + w / 2, cy), (cx, cy - h / 2), (cx - w / 2, cy)],
                         fc="white", ec=AZUL, lw=1.4))
    ax.text(cx, cy, txt, ha="center", va="center", fontsize=8.5, color=AZUL)


def flecha(ax, x1, y1, x2, y2, txt=""):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color=AZUL, lw=1.3))
    if txt:
        ax.text((x1 + x2) / 2 + 2, (y1 + y2) / 2 + 1.5, txt, fontsize=8, color=GRIS)


# 1. Casos de uso
fig, ax = lienzo(10, 7, "Diagrama de casos de uso — Bienestar Digital")
ax.add_patch(plt.Rectangle((30, 5), 65, 60, fc="white", ec=GRIS, lw=1.2))
ax.text(62, 62, "Sistema Bienestar Digital", ha="center", color=GRIS, fontsize=10)
casos = [("Registrar un día", 52), ("Validar datos", 42), ("Ver historial", 32),
         ("Ver análisis y recomendaciones", 22), ("Borrar registros", 12)]
for t, y in casos:
    ax.add_patch(Ellipse((62, y), 48, 7.5, fc=SUAVE, ec=AZUL, lw=1.3))
    ax.text(62, y, t, ha="center", va="center", fontsize=9, color=AZUL)
ax.text(10, 38, "Usuario", ha="center", color=AZUL, fontweight="bold")
ax.plot([10, 10], [40, 48], color=AZUL); ax.plot([5, 15], [44, 44], color=AZUL)
ax.add_patch(plt.Circle((10, 51), 3, fc="white", ec=AZUL))
for t, y in casos:
    if t != "Validar datos":
        flecha(ax, 16, 45, 38, y)
flecha(ax, 62, 48, 62, 45.8, "")
ax.text(70, 47, "«include»", fontsize=8, color=GRIS, style="italic")
fig.savefig(os.path.join(AQUI, "casos_de_uso.png"), dpi=150, bbox_inches="tight"); plt.close(fig)

# 2. Arquitectura
fig, ax = lienzo(10, 6, "Arquitectura de tres capas")
caja(ax, 20, 44, 60, 10, "PRESENTACIÓN — app.py\nmenú, entradas y mensajes (print / input)")
caja(ax, 20, 26, 60, 10, "LÓGICA — logica.py\nvalidar, calcular, clasificar, recomendar")
caja(ax, 20, 8, 60, 10, "DATOS — datos.py\ncatálogo y archivo registros.json")
flecha(ax, 50, 44, 50, 37.5); flecha(ax, 50, 26, 50, 19.5)
ax.text(84, 40, "cada capa solo\nhabla con la contigua", fontsize=8, color=GRIS)
fig.savefig(os.path.join(AQUI, "arquitectura.png"), dpi=150, bbox_inches="tight"); plt.close(fig)

print("ok")
