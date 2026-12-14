#!/usr/bin/env python3
"""Análisis de partículas (micro/mesoplásticos) siguiendo los pasos del Tutorial ImageJ del Reto 3.

Pasos (igual que en ImageJ):
  II   Escala ........ --ruler X1,X2,MM  (dos puntos de la regla en píxeles y la distancia real en mm)
                       o --px-mm N       (píxeles por milímetro)
  III  Recorte ....... --roi X,Y,W,H     (zona donde están las partículas, sin la regla)
       Subtract Background (rolling ball aprox. con un desenfoque grande)
  IV   Threshold ..... Otsu automático (o --thr valor 0-255); --fondo claro|oscuro
  V    Analyze Particles con límite de tamaño --min-area (mm²) y Feret's diameter
  VI   Distribution .. histograma del diámetro de Feret

Salidas en --out:
  <nombre>_1_original_escala.png   foto real con barra de escala
  <nombre>_2_particulas.png        imagen umbralizada (partículas rojas sobre negro) con números
  <nombre>_3_histograma.png        histograma de Feret
  <nombre>_resultados.csv          tabla tipo "Results" de ImageJ
"""
import argparse, os, csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from skimage import io, color, filters, measure, morphology, util


def feret(region):
    """Diámetro de Feret máximo y mínimo (calipers) a partir del casco convexo."""
    coords = region.coords.astype(float)
    if len(coords) < 3:
        return 1.0, 1.0, 0.0
    from scipy.spatial import ConvexHull
    try:
        hull = coords[ConvexHull(coords).vertices]
    except Exception:
        hull = coords
    d = np.sqrt(((hull[:, None, :] - hull[None, :, :]) ** 2).sum(-1))
    i, j = np.unravel_index(d.argmax(), d.shape)
    fmax = d[i, j] + 1  # +1 px: ImageJ mide bordes de píxel, no centros
    dy, dx = hull[j] - hull[i]
    ang = np.degrees(np.arctan2(-dy, dx)) % 180
    # MinFeret: anchura mínima entre pares de rectas paralelas (rotating calipers simplificado)
    best = np.inf
    for k in range(len(hull)):
        p, q = hull[k], hull[(k + 1) % len(hull)]
        e = q - p
        n = np.linalg.norm(e)
        if n == 0:
            continue
        normal = np.array([-e[1], e[0]]) / n
        proj = hull @ normal
        best = min(best, proj.max() - proj.min())
    fmin = (best if np.isfinite(best) else 0) + 1
    return fmax, fmin, ang


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("imagen")
    ap.add_argument("--out", default="resultados")
    ap.add_argument("--nombre")
    ap.add_argument("--ruler", help="X1,X2,MM")
    ap.add_argument("--px-mm", type=float)
    ap.add_argument("--roi", help="X,Y,W,H en píxeles de la imagen original")
    ap.add_argument("--fondo", choices=["oscuro", "claro"], default="oscuro")
    ap.add_argument("--thr", type=float, help="umbral manual 0-255 (por defecto Otsu)")
    ap.add_argument("--min-area", type=float, default=0.05, help="mm², excluye artefactos")
    ap.add_argument("--max-area", type=float, default=1e9, help="mm²")
    ap.add_argument("--incluir-bordes", action="store_true", help="no excluir partículas que tocan el borde")
    ap.add_argument("--cierre", type=int, default=3, help="radio (px) para cerrar contornos abiertos")
    ap.add_argument("--bins", type=int, default=12)
    ap.add_argument("--titulo", default="")
    a = ap.parse_args()

    if a.ruler:
        x1, x2, mm = map(float, a.ruler.split(","))
        pxmm = abs(x2 - x1) / mm
    elif a.px_mm:
        pxmm = a.px_mm
    else:
        raise SystemExit("Falta la escala: --ruler X1,X2,MM o --px-mm N")

    nombre = a.nombre or os.path.splitext(os.path.basename(a.imagen))[0]
    os.makedirs(a.out, exist_ok=True)
    img = io.imread(a.imagen)
    if img.ndim == 2:
        img = np.stack([img] * 3, -1)
    img = util.img_as_float(img[..., :3])

    x0 = y0 = 0
    crop = img
    if a.roi:
        x0, y0, w, h = map(int, a.roi.split(","))
        crop = img[y0:y0 + h, x0:x0 + w]

    # Señal: diferencia de color (ΔE en CIELAB) respecto al color medio del fondo.
    # Detecta igual las piezas claras, oscuras, de color o translúcidas.
    lab_img = color.rgb2lab(crop)
    bg_lab = np.median(lab_img.reshape(-1, 3), axis=0)
    sig = np.sqrt(((lab_img - bg_lab) ** 2).sum(-1))
    sig = filters.gaussian(sig, sigma=1.5)
    # Subtract Background (≈ rolling ball): restar variaciones lentas de iluminación
    bg = filters.gaussian(sig, sigma=max(crop.shape[:2]) / 15)
    sig = np.clip(sig - bg, 0, None)
    sig8 = (np.clip(sig / np.percentile(sig, 99.9), 0, 1) * 255).astype(np.uint8)
    thr = a.thr if a.thr is not None else filters.threshold_otsu(sig8)
    mask = sig8 > thr
    mask = morphology.remove_small_objects(mask, max_size=3)
    mask = morphology.closing(mask, morphology.disk(a.cierre))
    from scipy import ndimage
    mask = ndimage.binary_fill_holes(mask)  # piezas translúcidas: rellenar el interior
    if not a.incluir_bordes:  # "Exclude on edges" de ImageJ
        from skimage.segmentation import clear_border
        mask = clear_border(mask, buffer_size=2)

    lab = measure.label(mask)
    rows = []
    keep = np.zeros_like(mask)
    for r in measure.regionprops(lab):
        area = r.area / pxmm**2
        if not (a.min_area <= area <= a.max_area):
            continue
        fmax, fmin, ang = feret(r)
        keep[lab == r.label] = True
        cy, cx = r.centroid
        rows.append(dict(n=len(rows) + 1, area_mm2=round(area, 3),
                         perimetro_mm=round(r.perimeter / pxmm, 3),
                         feret_mm=round(fmax / pxmm, 3), min_feret_mm=round(fmin / pxmm, 3),
                         feret_angulo=round(ang, 1),
                         x_mm=round((cx + x0) / pxmm, 2), y_mm=round((cy + y0) / pxmm, 2),
                         clase="microplástico (<5 mm)" if fmax / pxmm < 5 else
                               ("mesoplástico (5-25 mm)" if fmax / pxmm <= 25 else "macroplástico (>25 mm)"),
                         _cx=cx, _cy=cy))

    # CSV
    csvp = os.path.join(a.out, f"{nombre}_resultados.csv")
    with open(csvp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=[k for k in rows[0] if not k.startswith("_")] if rows else ["n"])
        w.writeheader()
        for r in rows:
            w.writerow({k: v for k, v in r.items() if not k.startswith("_")})

    # 1. Original con barra de escala (y recuadro de la ROI)
    H, W = img.shape[:2]
    fig, ax = plt.subplots(figsize=(W / 150, H / 150), dpi=150)
    ax.imshow(img); ax.axis("off")
    if a.roi:
        ax.add_patch(plt.Rectangle((x0, y0), crop.shape[1], crop.shape[0], fill=False, ec="yellow", lw=1.5, ls="--"))
    bar = 10 * pxmm if 10 * pxmm < W * 0.4 else 5 * pxmm
    lbl = "10 mm" if bar == 10 * pxmm else "5 mm"
    bx, by = W * 0.04, H * 0.06
    ax.add_patch(plt.Rectangle((bx, by), bar, H * 0.012, color="white", ec="black", lw=0.8))
    ax.text(bx + bar / 2, by + H * 0.05, lbl, color="white", ha="center", fontsize=10, fontweight="bold",
            bbox=dict(fc="black", ec="none", alpha=0.6, pad=2))
    plt.subplots_adjust(0, 0, 1, 1)
    fig.savefig(os.path.join(a.out, f"{nombre}_1_original_escala.png")); plt.close(fig)

    # 2. Threshold: partículas rojas sobre negro, con contorno y número (estilo ImageJ)
    vis = np.zeros(crop.shape[:2] + (3,))
    vis[keep] = [1, 0, 0]
    vis[mask & ~keep] = [0.35, 0, 0]  # descartadas por tamaño
    h, w = crop.shape[:2]
    fig, ax = plt.subplots(figsize=(w / 150, h / 150), dpi=150)
    ax.imshow(vis); ax.axis("off")
    for c in measure.find_contours(keep.astype(float), 0.5):
        ax.plot(c[:, 1], c[:, 0], color="yellow", lw=0.5)
    fs = max(5, min(10, w / 120))
    for r in rows:
        ax.text(r["_cx"], r["_cy"], str(r["n"]), color="cyan", fontsize=fs, ha="center", va="center", fontweight="bold")
    ax.text(5, 5, f"N = {len(rows)}", color="white", fontsize=fs * 1.6, va="top", fontweight="bold")
    plt.subplots_adjust(0, 0, 1, 1)
    fig.savefig(os.path.join(a.out, f"{nombre}_2_particulas.png")); plt.close(fig)

    # 3. Histograma Feret
    fer = [r["feret_mm"] for r in rows]
    fig, ax = plt.subplots(figsize=(6, 4), dpi=200)
    if fer:
        ax.hist(fer, bins=a.bins, color="#2b6cb0", edgecolor="white")
        ax.axvline(np.mean(fer), color="#c53030", ls="--", lw=1.2, label=f"media = {np.mean(fer):.2f} mm")
        ax.legend(frameon=False)
    ax.set_xlabel("Diámetro de Feret (mm)"); ax.set_ylabel("Nº de partículas")
    ax.set_title(a.titulo or f"Distribución de tamaños — {nombre} (N = {len(rows)})", fontsize=10)
    ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(a.out, f"{nombre}_3_histograma.png")); plt.close(fig)

    if fer:
        print(f"{nombre}: N={len(rows)}  escala={pxmm:.2f} px/mm  umbral={thr:.0f}  "
              f"Feret media={np.mean(fer):.2f} mm  mediana={np.median(fer):.2f}  min={min(fer):.2f}  max={max(fer):.2f}")
    else:
        print(f"{nombre}: N=0 (revisa --thr, --fondo o --min-area)")


if __name__ == "__main__":
    main()
