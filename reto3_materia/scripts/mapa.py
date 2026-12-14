#!/usr/bin/env python3
"""Mapa satélite (Esri World Imagery) con los puntos de datos/muestreo.csv -> fotos/mapa.png"""
import argparse, csv, glob, io, math, pathlib, urllib.request
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

R = pathlib.Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument("zoom", nargs="?", type=int, default=18)
ap.add_argument("--aspect", type=float, help="ancho/alto deseado del recorte")
ap.add_argument("--out", default="fotos/mapa.png")
A = ap.parse_args()
Z = A.zoom
from matplotlib import font_manager
for f in glob.glob(str(R / "fuentes" / "*.ttf")):
    font_manager.fontManager.addfont(f)
plt.rcParams["font.family"] = "IBM Plex Sans"
zonas = list(csv.DictReader(open(R / "datos" / "muestreo.csv", encoding="utf-8")))
URL = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"


def xy(lat, lon):
    n = 2 ** Z
    return (lon + 180) / 360 * n * 256, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n * 256


P = [xy(float(z["lat"]), float(z["lon"])) for z in zonas]
m = 220  # margen en píxeles
x0, x1 = min(p[0] for p in P) - m, max(p[0] for p in P) + m
y0, y1 = min(p[1] for p in P) - m, max(p[1] for p in P) + m
if A.aspect:  # ampliar el lado corto hasta la proporción pedida
    w, h = x1 - x0, y1 - y0
    if w / h < A.aspect:
        d = (h * A.aspect - w) / 2; x0, x1 = x0 - d, x1 + d
    else:
        d = (w / A.aspect - h) / 2; y0, y1 = y0 - d, y1 + d
tx0, tx1, ty0, ty1 = int(x0 // 256), int(x1 // 256), int(y0 // 256), int(y1 // 256)
mosaic = Image.new("RGB", ((tx1 - tx0 + 1) * 256, (ty1 - ty0 + 1) * 256))
for tx in range(tx0, tx1 + 1):
    for ty in range(ty0, ty1 + 1):
        req = urllib.request.Request(URL.format(z=Z, x=tx, y=ty), headers={"User-Agent": "reto3-materia/1.0"})
        mosaic.paste(Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=30).read())), ((tx - tx0) * 256, (ty - ty0) * 256))
ox, oy = tx0 * 256, ty0 * 256
img = mosaic.crop((int(x0 - ox), int(y0 - oy), int(x1 - ox), int(y1 - oy)))

W, H = img.size
fig, ax = plt.subplots(figsize=(W / 150, H / 150), dpi=150)
ax.imshow(img); ax.axis("off")
for z, (px, py) in zip(zonas, P):
    X, Y = px - x0, py - y0
    ax.scatter([X], [Y], s=260, color="#e53e3e", edgecolor="white", linewidth=2, zorder=3)
    ax.text(X, Y, z["zona"].replace("Z", ""), color="white", fontsize=9, fontweight="bold", ha="center", va="center", zorder=4)
    ax.annotate(f'{z["zona"]}' + (f' · N = {z["piezas"]}' if z.get("piezas") else "") + f'\n{float(z["lat"]):.5f} N\n{float(z["lon"]):.5f} E', (X, Y), xytext=(16, -4),
                textcoords="offset points", fontsize=8, color="white", va="center",
                bbox=dict(fc="black", ec="none", alpha=0.55, pad=2.5))
# barra de escala (100 m) y norte
mpp = 156543.03392 * math.cos(math.radians(float(zonas[0]["lat"]))) / 2 ** Z
L = 100 / mpp
ax.add_patch(plt.Rectangle((20, H - 40), L, 8, color="white", ec="black"))
ax.text(20 + L / 2, H - 50, "100 m", color="white", ha="center", fontsize=9, fontweight="bold")
ax.annotate("N", xy=(W - 35, 30), xytext=(W - 35, 80), color="white", ha="center", fontsize=13, fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color="white", lw=2))
ax.text(W - 6, H - 6, "Imagen: Esri, Maxar, Earthstar Geographics", color="white", fontsize=6, ha="right", va="bottom")
plt.subplots_adjust(0, 0, 1, 1)
out = R / A.out
out.parent.mkdir(exist_ok=True)
fig.savefig(out); print("OK", out, img.size)
