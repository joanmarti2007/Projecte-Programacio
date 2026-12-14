#!/usr/bin/env python3
"""Genera gráficos, memoria (A4) y póster (A2) del Reto 3 a partir de datos/ y salida/imagej/.

Uso:  python3 scripts/generar.py         (desde reto3_materia/)
"""
import csv, json, os, glob, html, base64, mimetypes, collections, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker

R = pathlib.Path(__file__).resolve().parent.parent
D, S, F = R / "datos", R / "salida", R / "fotos"
G = S / "graficos"
G.mkdir(parents=True, exist_ok=True)

grupo = json.load(open(D / "grupo.json", encoding="utf-8"))
zonas = list(csv.DictReader(open(D / "muestreo.csv", encoding="utf-8")))
piezas = list(csv.DictReader(open(D / "densidad.csv", encoding="utf-8")))
textos = json.load(open(D / "textos.json", encoding="utf-8")) if (D / "textos.json").exists() else {}

# --- Clasificación por densidad (Anexo del enunciado, Granta EduPack 2021 R2 nivel 2) ---
FRACCIONES = [
    ("1.0", "< 1,0 g/cm³", "Flota en agua del grifo", "PP, PB, PE"),
    ("1.1", "1,0 – 1,1 g/cm³", "Flota en NaCl 17,5 g/100 ml", "PA 12, ABS, PA 11, SB, PS, PA amorfa, ASA, SAN"),
    ("1.2", "1,1 – 1,2 g/cm³", "Flota en NaCl 37,5 g/100 ml", "PA 6, PA 66, PMMA, PA 46"),
    (">1.2", "> 1,2 g/cm³", "Se hunde en todas", "PVC, PET, PC, POM, PBT, PTFE, PVDF, PPS, EP, UP…"),
]
DENS_REF = [  # densidades típicas de polímeros comunes (g/cm³)
    ("PP", 0.89, 0.91), ("LDPE", 0.91, 0.93), ("HDPE", 0.94, 0.97), ("ABS", 1.03, 1.07),
    ("PS", 1.04, 1.06), ("PA 6", 1.12, 1.14), ("PA 66", 1.13, 1.15), ("PMMA", 1.17, 1.20),
    ("PC", 1.19, 1.21), ("PET", 1.33, 1.39), ("PVC", 1.30, 1.45), ("POM", 1.41, 1.43),
]
PROBABLE = {"1.0": "PE / PP", "1.1": "PS / ABS", "1.2": "PA / PMMA", ">1.2": "PET / PVC"}
COL = {"1.0": "#2b6cb0", "1.1": "#38a169", "1.2": "#d69e2e", ">1.2": "#c53030"}


def frac(p):
    v = p.get("flota_en", "").strip().replace(",", ".")
    return v if v in COL else (">1.2" if v.startswith(">") else v)


def b64(path):
    if not path or not os.path.exists(path):
        return ""
    mt = mimetypes.guess_type(str(path))[0] or "image/png"
    return f"data:{mt};base64," + base64.b64encode(open(path, "rb").read()).decode()


def e(x):
    return html.escape(str(x))


# --- Gráfico densidades ---
cnt = {t: collections.Counter(frac(p) for p in piezas if p["tipo"].strip().lower().startswith(t))
       for t in ("micro", "meso")}
fig, ax = plt.subplots(figsize=(6.4, 3.6), dpi=200)
xs = range(len(FRACCIONES))
w = 0.38
for i, (t, lab) in enumerate((("micro", "Microplásticos (<5 mm)"), ("meso", "Mesoplásticos (5-25 mm)"))):
    vals = [cnt[t].get(k, 0) for k, *_ in FRACCIONES]
    bars = ax.bar([x + (i - 0.5) * w for x in xs], vals, w, label=lab,
                  color=["#4c8bd6", "#e08a3c"][i], edgecolor="white")
    ax.bar_label(bars, [v if v else "" for v in vals], fontsize=8, padding=2)
ax.set_xticks(list(xs), [f[1] for f in FRACCIONES], fontsize=8)
ax.set_ylabel("Nº de piezas")
ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=8)
ax.set_title("Separación por flotación en soluciones salinas", fontsize=10)
fig.tight_layout(); fig.savefig(G / "densidades.png"); plt.close(fig)

# --- Gráfico referencia de densidades con las soluciones ---
fig, ax = plt.subplots(figsize=(6.4, 3.6), dpi=200)
for i, (n, lo, hi) in enumerate(DENS_REF):
    ax.plot([lo, hi], [i, i], lw=7, solid_capstyle="butt",
            color=COL["1.0" if hi < 1 else "1.1" if hi <= 1.1 else "1.2" if hi <= 1.2 else ">1.2"])
    ax.text(hi + 0.01, i, n, va="center", fontsize=8)
for d, lab in ((1.0, "agua"), (1.025, "agua de mar"), (1.1, "NaCl 1,1"), (1.2, "NaCl 1,2")):
    ax.axvline(d, color="#555" if d != 1.025 else "#3182ce", ls=":" if d == 1.025 else "--", lw=0.9)
    ax.text(d, len(DENS_REF) - 0.2, lab, rotation=90, fontsize=7, ha="right", va="top", color="#333")
ax.set_yticks([]); ax.set_xlabel("Densidad (g/cm³)")
ax.set_xlim(0.85, 1.55)
ax.spines[["top", "right", "left"]].set_visible(False)
ax.set_title("Densidad de polímeros comunes frente a las soluciones de separación", fontsize=10)
fig.tight_layout(); fig.savefig(G / "referencia_densidades.png"); plt.close(fig)

# --- Mapa de puntos (si no hay captura de Google Maps en fotos/mapa.*) ---
mapa = next(iter(sorted(glob.glob(str(F / "mapa.*")))), None)
if not mapa and zonas:
    fig, ax = plt.subplots(figsize=(6, 4.5), dpi=200)
    lat = [float(z["lat"]) for z in zonas]; lon = [float(z["lon"]) for z in zonas]
    ax.scatter(lon, lat, s=60, color="#c53030", zorder=3)
    for z, x, y in zip(zonas, lon, lat):
        ax.annotate(f'{z["zona"]}\n{float(z["lat"]):.5f}, {float(z["lon"]):.5f}', (x, y),
                    textcoords="offset points", xytext=(6, 6), fontsize=7)
    ax.set_xlabel("Longitud (°E)"); ax.set_ylabel("Latitud (°N)")
    ax.set_title(f'Puntos de muestreo — {grupo["playa"]}', fontsize=10)
    ax.grid(alpha=0.3); ax.set_aspect(1 / 0.75)
    ax.ticklabel_format(useOffset=False, style="plain")
    fig.tight_layout(); mapa = str(G / "mapa_puntos.png"); fig.savefig(mapa); plt.close(fig)

# --- Resultados ImageJ (salida/imagej/<nombre>_*.png / .csv) ---
ij = []
for c in sorted(glob.glob(str(S / "imagej" / "*_resultados.csv"))):
    n = os.path.basename(c)[: -len("_resultados.csv")]
    rows = list(csv.DictReader(open(c, encoding="utf-8")))
    fer = [float(r["feret_mm"]) for r in rows]
    ij.append(dict(nombre=n, N=len(rows),
                   media=sum(fer) / len(fer) if fer else 0, mx=max(fer, default=0), mn=min(fer, default=0),
                   micro=sum(f < 5 for f in fer), meso=sum(5 <= f <= 25 for f in fer),
                   img1=(F / f"{n}_escala_recorte.jpg") if (F / f"{n}_escala_recorte.jpg").exists() else S / "imagej" / f"{n}_1_original_escala.png",
                   fer=fer,
                   img2=S / "imagej" / f"{n}_2_particulas.png",
                   img3=S / "imagej" / f"{n}_3_histograma.png"))

# --- Piezas por zona ---
if zonas and any(z.get("piezas") for z in zonas):
    fig_, ax = plt.subplots(figsize=(6.4, 3.2), dpi=200)
    b = ax.bar([z["zona"] for z in zonas], [int(z["piezas"] or 0) for z in zonas], color="#2b6cb0", edgecolor="white")
    ax.bar_label(b, [f"N = {int(z['piezas'] or 0)}" for z in zonas], fontsize=8, padding=2)
    ax.set_ylabel("Nº de piezas"); ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_title("Partículas recogidas en cada punto de muestreo", fontsize=10)
    fig_.tight_layout(); fig_.savefig(G / "piezas_por_zona.png"); plt.close(fig_)

# --- Histograma conjunto de Feret ---
if ij:
    fig_, ax = plt.subplots(figsize=(6.4, 3.6), dpi=200)
    allf = [f for r in ij for f in r["fer"]]
    bins = list(range(0, int(max(allf)) + 2))
    cols = {"micro": "#4c8bd6", "meso": "#e08a3c"}
    ax.hist([r["fer"] for r in ij], bins=bins, stacked=True, edgecolor="white",
            color=[cols["micro" if "micro" in r["nombre"] else "meso"] for r in ij],
            label=[f'{r["nombre"].capitalize()} (N = {r["N"]})' for r in ij])
    ax.axvline(5, color="#c53030", ls="--", lw=1.2)
    ax.text(5.1, ax.get_ylim()[1] * 0.95, "5 mm", color="#c53030", fontsize=8, va="top")
    ax.set_xlabel("Diámetro de Feret (mm)"); ax.set_ylabel("Nº de partículas")
    ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    ax.spines[["top", "right"]].set_visible(False); ax.legend(frameon=False, fontsize=8)
    ax.set_title("Distribución de tamaños (diámetro de Feret)", fontsize=10)
    fig_.tight_layout(); fig_.savefig(G / "feret_total.png"); plt.close(fig_)
mal = [(r["nombre"], sum(f >= 5 for f in r["fer"]), r["N"]) for r in ij if "micro" in r["nombre"] and any(f >= 5 for f in r["fer"])]

# --- Cifras clave ---
N_micro = sum(int(z.get("microplasticos") or 0) for z in zonas) or sum(p["tipo"].startswith("micro") for p in piezas)
N_meso = sum(int(z.get("mesoplasticos") or 0) for z in zonas) or sum(p["tipo"].startswith("meso") for p in piezas)
n_fr = collections.Counter(frac(p) for p in piezas)
tot = len(piezas) or 1
pct_flota = 100 * sum(frac(p) == "1.0" for p in piezas) / tot
PIES = json.load(open(D / "pies_foto.json", encoding="utf-8")) if (D / "pies_foto.json").exists() else {}
fotos_dens = sorted(glob.glob(str(F / "densidad_*.*")))

T = dict(  # textos por defecto; se pueden sobrescribir con datos/textos.json
    abstract=(f"Se recogieron micro- (<5 mm) y mesoplásticos (5–25 mm) en {len(zonas)} puntos de la playa de "
              f"{grupo['playa']} (Barcelona). Las partículas se contaron y midieron con ImageJ (diámetro de Feret) "
              f"y se separaron por densidad mediante flotación en agua y dos soluciones de NaCl (1,1 y 1,2 g/cm³). "
              + (f"El {pct_flota:.0f} % de las piezas flotó en agua (<1 g/cm³), lo que apunta a poliolefinas (PE y PP)."
               if pct_flota >= 50 else
               f"Ninguna pieza flotó en agua; la mayoría tiene una densidad de 1,0–1,1 g/cm³ (PS/ABS) y "
               f"{n_fr.get('>1.2', 0)} supera 1,2 g/cm³ (PET/PVC).")),
    discusion=(("La mayoría de fragmentos flotó en agua (<1 g/cm³), lo que apunta a PE y PP, los polímeros más "
                "usados en envases y los que flotan en agua de mar (≈1,025 g/cm³), por lo que el oleaje los deposita en la arena. "
                if pct_flota >= 50 else
                f"Ningún fragmento flotó en agua del grifo, así que no encontramos PE ni PP, los polímeros más abundantes en "
                f"los estudios de playas. {n_fr.get('1.1', 0)} de las {len(piezas)} piezas flotaron a 1,1 g/cm³ "
                f"(compatibles con PS o ABS), {n_fr.get('1.2', 0)} a 1,2 g/cm³ (PA, PMMA) y {n_fr.get('>1.2', 0)} se hundieron "
                "en todas las soluciones (PET, PVC). Son fragmentos rígidos y de colores vivos, típicos de objetos duros "
                "(juguetes de playa, tapones, carcasas, vasos de PS) más que de films o envases blandos. Al ser más densos que "
                "el agua de mar, es probable que se hayan fragmentado en la propia playa o que el oleaje los haya arrastrado "
                "por el fondo de la zona de rompiente hasta la orilla. " if piezas else "")
               + "La separación por densidad solo acota familias de polímeros: aditivos y cargas minerales (CaCO₃, talco, "
               "pigmentos) aumentan la densidad, y las burbujas de aire o la arena incrustada en las grietas la alteran, por lo "
               "que habría que confirmar con otros ensayos (llama, Beilstein, FTIR). Si la sal no se disuelve del todo, la "
               "solución queda por debajo de la densidad prevista. En ImageJ, las partículas que se tocan se cuentan como una "
               "sola y las transparentes se confunden con el fondo, lo que subestima N y sobrestima el tamaño medio."),
    tamano=(" ".join(f"De las {n} partículas separadas como microplásticos, {k} tienen un diámetro de Feret de 5 mm o más, "
                     "así que según la definición serían mesoplásticos pequeños. Al separarlas a ojo con la regla se tiende a "
                     "medir la anchura y no la dimensión máxima, que es lo que mide el diámetro de Feret; el análisis de imagen "
                     "corrige esta clasificación." for _, k, n in mal)),
    conclusiones=(f"Se identificaron {N_micro} microplásticos y {N_meso} mesoplásticos en {len(zonas)} puntos de "
                  f"muestreo. " + (f"El {pct_flota:.0f} % de las piezas tiene densidad <1 g/cm³ (PE/PP). " if pct_flota >= 50 else
                  f"Ninguna tiene densidad <1 g/cm³: predominan polímeros de 1,0–1,1 g/cm³ (PS/ABS). ") + "El análisis de "
                  "imagen con ImageJ permite contar y medir de forma rápida y reproducible, siempre que la foto "
                  "tenga un fondo uniforme y las partículas estén separadas. La presencia de fragmentos secundarios "
                  "(con bordes erosionados y decolorados) indica la degradación de residuos mayores mal gestionados."),
)
T.update(textos)

# ---------------------------------------------------------------- HTML común
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
*{box-sizing:border-box} body{font-family:Inter,Helvetica,Arial,sans-serif;color:#1a202c;margin:0}
h1,h2,h3{margin:0 0 .4em} table{border-collapse:collapse;width:100%} th,td{border:1px solid #cbd5e0;padding:4px 6px;text-align:left}
th{background:#edf2f7} img{max-width:100%;display:block} figcaption{font-size:.8em;color:#4a5568;margin-top:3px}
.dot{display:inline-block;width:.8em;height:.8em;border-radius:50%;vertical-align:middle;margin-right:4px}
"""


def tabla_frac():
    h = "<table><tr><th>Fracción</th><th>Ensayo</th><th>Polímeros posibles (Anexo)</th><th>Micro</th><th>Meso</th></tr>"
    for k, rng, ens, pol in FRACCIONES:
        h += (f'<tr><td><span class="dot" style="background:{COL[k]}"></span>{rng}</td><td>{ens}</td>'
              f'<td>{pol}</td><td>{cnt["micro"].get(k, 0)}</td><td>{cnt["meso"].get(k, 0)}</td></tr>')
    return h + "</table>"


def tabla_piezas():
    h = "<table><tr><th>Muestra</th><th>Tipo</th><th>Zona</th><th>Color</th><th>Forma</th><th>Densidad aprox.</th><th>Polímero probable</th></tr>"
    m = {k: (rng, pol) for k, rng, _, pol in FRACCIONES}
    for p in piezas:
        k = frac(p); rng, pol = m.get(k, ("?", "?"))
        pol = p.get("polimero") or PROBABLE.get(k, "?")
        h += (f'<tr><td>{e(p["muestra"])}</td><td>{e(p["tipo"])}</td><td>{e(p.get("zona",""))}</td><td>{e(p.get("color",""))}</td>'
              f'<td>{e(p.get("forma",""))}</td><td>{rng}</td><td>{e(pol)}</td></tr>')
    return h + "</table>"


def tabla_zonas():
    h = "<table><tr><th>Zona</th><th>Descripción</th><th>Coordenadas GPS</th><th>Nº de piezas (N)</th></tr>"
    for z in zonas:
        h += (f'<tr><td>{e(z["zona"])}</td><td>{e(z["descripcion"])}</td><td>{float(z["lat"]):.5f} N, {float(z["lon"]):.5f} E</td>'
              f'<td>{e(z.get("piezas") or "—")}</td></tr>')
    tot_z = sum(int(z.get("piezas") or 0) for z in zonas)
    return h + f"<tr><th colspan=3>Total</th><th>{tot_z}</th></tr></table>"


def tabla_ij():
    h = "<table><tr><th>Imagen</th><th>N</th><th>Feret medio (mm)</th><th>Mín–máx (mm)</th><th>&lt;5 mm</th><th>5–25 mm</th></tr>"
    for r in ij:
        h += (f'<tr><td>{e(r["nombre"])}</td><td>{r["N"]}</td><td>{r["media"]:.2f}</td>'
              f'<td>{r["mn"]:.2f}–{r["mx"]:.2f}</td><td>{r["micro"]}</td><td>{r["meso"]}</td></tr>')
    return h + "</table>"


def fig(path, cap, style=""):
    return f'<figure style="margin:0;{style}"><img src="{b64(path)}"><figcaption>{cap}</figcaption></figure>' if path and os.path.exists(path) else ""


REFS = """<ol style="font-size:.85em">
<li>Boucher, J. y Friot, D. (2017). <i>Primary Microplastics in the Oceans: a Global Evaluation of Sources</i>. IUCN.</li>
<li>Sánchez-Vidal, A. (UB). <i>Surfing for Science</i>. https://litter.shinyapps.io/surfingforscience/</li>
<li>Torrejón, A. y Carreras, J. (2022). <i>Proyectos I. Krab</i>.</li>
<li>Koch, M. (2022). <i>Tutorial ImageJ</i>. Elisava, asignatura Materia.</li>
<li>Schneider, C. A., Rasband, W. S. y Eliceiri, K. W. (2012). NIH Image to ImageJ: 25 years of image analysis. <i>Nature Methods</i>, 9, 671–675. ImageJ online: https://ij.imjoy.io/</li>
<li>Sigma-Aldrich. Ficha técnica Sodium Chloride (solubilidad 375 mg/ml a 25 °C).</li>
<li>Granta EduPack 2021 R2, nivel 2 (densidades de polímeros).</li>
<li>Elisava (2026). <i>Práctica 3: Identificación de polímeros</i> y <i>Aula 8: Polímeros</i>. Asignatura Materia.</li>
</ol>"""

INTRO = """<p>Los <b>microplásticos</b> son partículas de polímeros sintéticos de menos de 5 mm; llamamos <b>mesoplásticos</b> a los
fragmentos de entre 5 y 25 mm. Se distinguen los <b>microplásticos primarios</b>, liberados ya con ese tamaño (pellets
industriales, microesferas de cosméticos y productos de limpieza, abrasión de neumáticos o textiles sintéticos), y los
<b>secundarios</b>, que se forman cuando residuos plásticos mayores se fragmentan en el medio por fotodegradación UV,
oxidación, abrasión mecánica con la arena y el oleaje y otros procesos de meteorización [1].</p>
<p>El Mediterráneo es uno de los mares con mayor concentración de plásticos flotantes del mundo: es un mar semicerrado,
con costas muy pobladas y turísticas y poca renovación de agua. En Barcelona, proyectos de ciencia ciudadana como
<i>Surfing for Science</i> (UB) muestrean la superficie del agua y la arena para cuantificar esta contaminación [2].
Las playas actúan a la vez como receptoras (el mar deposita en la línea de marea lo que flota) y como fuente (residuos
abandonados en la arena que se fragmentan y acaban en el mar).</p>
<p>Los microplásticos preocupan porque son ingeridos por organismos marinos, adsorben contaminantes orgánicos y
metales, transportan especies invasoras y entran en la cadena trófica. Para el diseñador industrial, entender qué
polímeros acaban en el medio y por qué es clave para elegir materiales, diseñar para el reciclaje y reducir el
uso de plásticos de un solo uso.</p>
<p>Identificar el tipo de polímero de un fragmento erosionado no es sencillo: el color y la forma originales se han
perdido. Un método accesible es la <b>separación por densidad</b>: cada polímero tiene una densidad característica, así
que sumergiendo las piezas en líquidos de densidad conocida (agua y soluciones de NaCl) podemos agruparlas en familias
(PE/PP &lt; 1 g/cm³; PS/ABS 1–1,1; PA/PMMA 1,1–1,2; PET/PVC &gt; 1,2 g/cm³).</p>"""

OBJ = """<ul>
<li>Recoger 10 muestras de microplásticos y 10 de mesoplásticos en una playa de Barcelona, georreferenciando los puntos de muestreo.</li>
<li>Contar las partículas y determinar su distribución de tamaños (diámetro de Feret) mediante análisis de imagen con ImageJ.</li>
<li>Separar los fragmentos por densidad con agua y soluciones salinas de NaCl y relacionarlos con los polímeros más probables.</li>
<li>Reflexionar sobre el origen de los plásticos encontrados y las limitaciones de los métodos empleados.</li>
</ul>"""

METODOS = f"""<h3>Materiales y equipos</h3>
<ul><li>Muestreo: guantes, pinzas, tamiz/colador de cocina (luz de malla ≈1 mm), bolsas zip etiquetadas, regla, móvil con Google Maps (GPS).</li>
<li>Laboratorio: vasos de precipitados, agua del grifo, NaCl, balanza, varilla, pinzas, papel absorbente, fondo negro mate y regla para las fotos.</li>
<li>Software: ImageJ (versión online ij.imjoy.io) para el análisis de partículas; hoja de cálculo para las tablas y gráficas.</li></ul>
<h3>Toma de muestras</h3>
<p>{('El ' + e(grupo['fecha_muestreo']) + ' se') if grupo.get('fecha_muestreo') else 'Se'} muestreó la playa de {e(grupo['playa'])} en {len(zonas)} puntos (Tabla 1), desde la orilla
hasta la zona seca, registrando las coordenadas GPS de cada uno con Google Maps. En cada punto se tamizó la capa superficial de
arena (≈2 cm) y se recogieron con pinzas los fragmentos de plástico visibles, guardándolos en bolsas etiquetadas por zona.</p>
<h3>Separación de micro y mesoplásticos</h3>
<p>En el laboratorio las muestras se lavaron con agua para eliminar arena y sal, se secaron sobre papel y se separaron por tamaño
con la regla: &lt; 5 mm (microplásticos) y 5–25 mm (mesoplásticos). Se descartaron restos orgánicos, conchas y piedras.</p>
<h3>Análisis de tamaño con ImageJ</h3>
<p>Las partículas se fotografiaron separadas sobre un fondo negro uniforme, en perpendicular y con una regla en el plano. En
ImageJ se siguieron los pasos del tutorial [4]: (1) <i>Set Scale</i> trazando una línea de 10 mm sobre la regla; (2) recorte
de la zona de partículas (<i>Duplicate</i>); (3) <i>Subtract Background</i>; (4) <i>Color Threshold</i> hasta ver las
partículas en rojo sobre fondo negro; (5) <i>Analyze Particles</i> con un tamaño mínimo para excluir artefactos y
<i>Set Measurements → Feret's diameter</i>; (6) <i>Distribution</i> para el histograma de tamaños.</p>
<h3>Identificación por densidad</h3>
<p>Se prepararon tres líquidos a 25 °C según el Anexo del enunciado: agua del grifo (1,0 g/cm³), 100 ml de agua + 17,5 g NaCl
(1,1 g/cm³) y 100 ml de agua + 37,5 g NaCl (1,2 g/cm³). Las piezas se pusieron primero en agua; las que flotaban se retiraron.
Las hundidas pasaron a la solución de 1,1 y después a la de 1,2, recogiendo en cada paso el sobrenadante. Se agitó y se
eliminaron burbujas adheridas antes de observar cada pieza. Las que se hundieron en todas tienen densidad &gt; 1,2 g/cm³.</p>"""

# ---------------------------------------------------------------- MEMORIA A4
autores = "<br>".join(e(a) for a in grupo["autores"])
ij_figs = "".join(
    f'<div class="row3">{fig(r["img1"], f"Foto original con escala — {e(r["nombre"])}")}'
    f'{fig(r["img2"], f"Partículas detectadas (N = {r["N"]})")}{fig(r["img3"], "Histograma del diámetro de Feret")}</div>'
    + (f'<div class="row2">{fig(F / (r["nombre"] + "_imagej_outlines.jpg"), "Captura de ImageJ: contornos y numeración (Analyze Particles).")}'
       f'{fig(F / (r["nombre"] + "_imagej_histograma.jpg"), "Captura de ImageJ: Analyze › Distribution (Feret).")}</div>'
       if (F / (r["nombre"] + "_imagej_outlines.jpg")).exists() else "")
    for r in ij)
dens_figs = ('<div class="row3">' + "".join(fig(f, e(PIES.get(os.path.basename(f), os.path.basename(f)))) for f in fotos_dens) + "</div>") if fotos_dens else ""
mem = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Memoria Reto 3</title><style>{CSS}
@page{{size:A4;margin:18mm 17mm 18mm 17mm}} body{{font-size:10.5pt;line-height:1.45}}
h2{{font-size:15pt;color:#1a365d;border-bottom:2px solid #1a365d;padding-bottom:3px;margin-top:1.2em}} h3{{font-size:11pt;margin-top:.9em}}
.pb{{page-break-before:always}} .row3{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px;margin:8px 0;break-inside:avoid}}
.row2{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:8px 0;break-inside:avoid}} table{{font-size:9pt;margin:6px 0;break-inside:avoid}}
.cover{{height:255mm;display:flex;flex-direction:column;justify-content:space-between}}
.cover h1{{font-size:28pt;line-height:1.15;color:#1a365d}} .kpi{{display:flex;gap:10px;margin:10px 0}} .kpi div{{flex:1;background:#ebf4ff;padding:8px;border-radius:6px;text-align:center}}
.kpi b{{display:block;font-size:18pt;color:#1a365d}} figure{{break-inside:avoid}} .cover img{{max-height:140mm;width:auto;margin:0 auto}} .fmap img{{max-height:125mm;width:auto;margin:0 auto}}
</style></head><body>
<section class="cover"><div><p style="letter-spacing:.15em;color:#4a5568">ELISAVA · {e(grupo['asignatura']).upper()} · RETO 3</p>
<h1>{e(grupo['titulo'])}</h1><p style="font-size:13pt">Playa de {e(grupo['playa'])}</p></div>
{fig(mapa, "") if mapa else ""}
<div><p><b>Asignatura:</b> {e(grupo['asignatura'])} — {e(grupo['grupo'])}<br><b>Autores:</b><br>{autores}</p>
<p><b>{e(grupo['curso'])}</b><br><b>Profesores:</b> {', '.join(e(p) for p in grupo['profesores'])}</p></div></section>

<h2 class="pb">Abstract</h2><p>{e(T['abstract'])}</p>
<h2>Índice</h2><ol><li>Introducción</li><li>Objetivos</li><li>Parte experimental</li><li>Resultados y discusión</li><li>Conclusiones</li><li>Referencias bibliográficas</li></ol>
<h2 class="pb">1. Introducción</h2>{INTRO}
<h2>2. Objetivos</h2>{OBJ}
<h2 class="pb">3. Parte experimental</h2>{METODOS}
<h2 class="pb">4. Resultados y discusión</h2>
<div class="kpi"><div><b>{N_micro}</b>microplásticos</div><div><b>{N_meso}</b>mesoplásticos</div><div><b>{len(zonas)}</b>puntos de muestreo</div><div><b>{pct_flota:.0f} %</b>flota en agua</div></div>
<h3>4.1 Localización y recuento</h3><p><i>Tabla 1. Puntos de muestreo y número de piezas recogidas.</i></p>{tabla_zonas()}
<div class="fmap">{fig(mapa, "Figura 1. Mapa de los puntos de muestreo (imagen: Esri World Imagery).")}</div>
{fig(G / "piezas_por_zona.png", "Figura 2. Número de partículas recogidas en cada zona.", "max-width:70%;margin:auto")}
<h3>4.2 Análisis de partículas con ImageJ</h3><p><i>Tabla 2. Resultados del análisis de partículas.</i></p>{tabla_ij() if ij else "<p>(pendiente)</p>"}
{ij_figs}
{fig(G / "feret_total.png", "Figura. Distribución conjunta del diámetro de Feret; la línea marca el límite de 5 mm entre micro y mesoplásticos.", "max-width:75%;margin:auto") if ij else ""}
<h3>4.3 Separación por densidad</h3><p><i>Tabla 3. Clasificación por fracciones de densidad y polímeros compatibles.</i></p>{tabla_frac()}
<div class="row2">{fig(G / "densidades.png", "Figura. Nº de piezas en cada fracción de densidad.")}{fig(G / "referencia_densidades.png", "Figura. Densidades de referencia y soluciones utilizadas [7].")}</div>
{dens_figs}
<p><i>Tabla 4. Detalle de las piezas analizadas.</i></p>{tabla_piezas()}
<h3>4.4 Discusión</h3><p>{e(T['tamano'])}</p><p>{e(T['discusion'])}</p>
<h2 class="pb">5. Conclusiones</h2><p>{e(T['conclusiones'])}</p>
<h2>6. Referencias bibliográficas</h2>{REFS}
</body></html>"""
(S / "memoria.html").write_text(mem, encoding="utf-8")

# ---------------------------------------------------------------- PÓSTER A2 (420 x 594 mm)
r0 = ij[0] if ij else None
pos = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Póster Reto 3</title><style>{CSS}
@page{{size:420mm 594mm;margin:0}} body{{width:420mm;height:594mm;overflow:hidden;font-size:17pt;position:relative;line-height:1.35;background:#f7fafc}}
header{{background:#1a365d;color:#fff;padding:13mm 16mm 10mm}} header h1{{font-size:40pt;line-height:1.05;margin:0 0 4mm}}
header p{{margin:0;font-size:15pt;opacity:.9}} main{{display:grid;grid-template-columns:1fr 1fr;gap:5mm;padding:6mm 14mm}}
.card{{background:#fff;border-radius:4mm;padding:7mm;box-shadow:0 1px 3px rgba(0,0,0,.08)}} h2{{font-size:22pt;color:#1a365d}}
.span{{grid-column:1/3}} .kpi{{display:grid;grid-template-columns:repeat(4,1fr);gap:6mm}} .kpi div{{background:#ebf4ff;border-radius:3mm;padding:3mm;text-align:center;font-size:13pt}}
.kpi b{{display:block;font-size:32pt;color:#1a365d}} .row3{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4mm;align-items:start}} table{{font-size:11pt}}
.card img{{max-height:66mm;width:auto;margin:0 auto}} .ij img{{max-height:88mm}} .mp img{{max-height:80mm}} .dens{{display:grid;grid-template-columns:1fr 1fr;gap:5mm}} .row4{{display:grid;grid-template-columns:1fr 1fr 1fr 1.3fr;gap:4mm;align-items:start}} .row4 img{{max-height:80mm}} .card p{{margin:.3em 0}}
footer{{position:absolute;bottom:0;width:420mm;padding:5mm 14mm;font-size:10pt;color:#4a5568}}
</style></head><body>
<header><p style="letter-spacing:.2em;font-size:12pt">ELISAVA · MATERIA · RETO 3 · {e(grupo['grupo']).upper()}</p>
<h1>{e(grupo['titulo'])}</h1><p>{' · '.join(e(a) for a in grupo['autores'])} — {e(grupo['curso'])}</p></header>
<main>
<div class="card span kpi"><div><b>{N_micro}</b>microplásticos &lt;5 mm</div><div><b>{N_meso}</b>mesoplásticos 5–25 mm</div><div><b>{len(zonas)}</b>puntos en {e(grupo['playa'])}</div><div><b>{pct_flota:.0f} %</b>&lt;1 g/cm³ (PE/PP)</div></div>
<div class="card"><h2>Contexto</h2><p>Los microplásticos (&lt;5 mm) y mesoplásticos (5–25 mm) llegan a las playas de Barcelona
desde el mar o se forman en la propia arena al fragmentarse residuos mayores por la radiación UV y la abrasión. ¿Cuántos hay,
de qué tamaño y de qué polímeros son?</p><h2>Método</h2><p><b>1.</b> Muestreo georreferenciado en {len(zonas)} puntos ·
<b>2.</b> Recuento y Feret con ImageJ · <b>3.</b> Flotación en agua y NaCl (1,0 · 1,1 · 1,2 g/cm³)</p></div>
<div class="card mp"><h2>Puntos de muestreo</h2><div class="dens" style="align-items:center">{fig(mapa, "")}{fig(G / "piezas_por_zona.png", "")}</div></div>
<div class="card span ij"><h2>Análisis de partículas · ImageJ</h2><div class="row4">{"".join(
    fig(F / (r["nombre"] + "_imagej_outlines.jpg") if (F / (r["nombre"] + "_imagej_outlines.jpg")).exists() else r["img2"],
        f'{r["nombre"].capitalize()}: N = {r["N"]}, Feret medio {r["media"]:.2f} mm') for r in ij[::-1])}
{fig(ij[-1]["img1"], "Foto con regla (microplásticos)") if ij else ""}{fig(G / "feret_total.png", "Distribución del diámetro de Feret")}</div></div>
<div class="card span"><h2>Separación por densidad</h2><div class="dens">{fig(G / "densidades.png", "")}{fig(G / "referencia_densidades.png", "")}</div>{tabla_frac()}
<p style="font-size:14pt"><b>¿Por qué?</b> {e(T['discusion'].split('. ')[0])}.</p></div>
<div class="card span"><h2>Conclusiones</h2><p>{e(T['conclusiones'])}</p></div>
</main><footer>Profesores: {', '.join(e(p) for p in grupo['profesores'])} · Referencias: Boucher &amp; Friot (2017) IUCN; Surfing for Science (UB); Tutorial ImageJ (Koch, 2022); Granta EduPack 2021.</footer>
</body></html>"""
(S / "poster.html").write_text(pos, encoding="utf-8")

# ---------------------------------------------------------------- PDF con Chromium
import subprocess
js = str(R / "scripts" / "pdf.js")
subprocess.run(["node", js, str(S / "memoria.html"), str(S / "memoria.pdf")], check=True)
subprocess.run(["node", js, str(S / "poster.html"), str(S / "poster.pdf"), "420mm", "594mm"], check=True)
