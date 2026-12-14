#!/usr/bin/env python3
"""Genera gráficos, memoria (A4) y póster (A2) del Reto 3 a partir de datos/, fotos/ y salida/imagej/.

Diseño: sistema IBM Carbon (blanco, gris carbón, un azul de acento, esquinas rectas, IBM Plex).
Uso:  python3 scripts/generar.py         (desde reto3_materia/)
"""
import re, csv, json, os, glob, html, base64, mimetypes, collections, pathlib, subprocess, statistics
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib import font_manager

R = pathlib.Path(__file__).resolve().parent.parent
D, S, F, FU = R / "datos", R / "salida", R / "fotos", R / "fuentes"
G = S / "graficos"
G.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------------ tokens Carbon
INK, MUTED, SUBTLE = "#161616", "#525252", "#8c8c8c"
SURF, LINE, BLUE, BLUE80 = "#f4f4f4", "#e0e0e0", "#0f62fe", "#002d9c"
TEAL = "#007d79"
COL = {"1.0": "#a6c8ff", "1.1": "#4589ff", "1.2": "#0f62fe", ">1.2": "#002d9c"}  # escala por densidad

for f in glob.glob(str(FU / "*.ttf")):
    font_manager.fontManager.addfont(f)
plt.rcParams.update({
    "font.family": "IBM Plex Sans", "font.size": 9, "text.color": INK,
    "axes.edgecolor": SUBTLE, "axes.labelcolor": MUTED, "axes.titleweight": 600, "axes.titlesize": 10,
    "axes.titlelocation": "left", "axes.titlepad": 10, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": LINE, "grid.linewidth": 0.8,
    "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "legend.frameon": False, "legend.fontsize": 8, "savefig.dpi": 220,
})

# ------------------------------------------------------------------ datos
grupo = json.load(open(D / "grupo.json", encoding="utf-8"))
zonas = list(csv.DictReader(open(D / "muestreo.csv", encoding="utf-8")))
piezas = list(csv.DictReader(open(D / "densidad.csv", encoding="utf-8")))
ijres = json.load(open(D / "imagej_resumen.json", encoding="utf-8")) if (D / "imagej_resumen.json").exists() else {}
PIES = json.load(open(D / "pies_foto.json", encoding="utf-8")) if (D / "pies_foto.json").exists() else {}

FRACCIONES = [  # Anexo del enunciado (Granta EduPack 2021 R2, nivel 2)
    ("1.0", "< 1,0", "Flota en agua del grifo", "PP, PB, PE"),
    ("1.1", "1,0 – 1,1", "Flota en NaCl 17,5 g / 100 ml", "PS, ABS, SB, ASA, SAN, PA 11, PA 12, PA amorfa"),
    ("1.2", "1,1 – 1,2", "Flota en NaCl 37,5 g / 100 ml", "PA 6, PA 66, PA 46, PMMA"),
    (">1.2", "> 1,2", "Se hunde en las tres", "PET, PVC, PC, POM, PBT, PTFE, PVDF, PPS, EP, UP"),
]
DENS_REF = [("PP", 0.89, 0.91), ("LDPE", 0.91, 0.93), ("HDPE", 0.94, 0.97), ("ABS", 1.03, 1.07),
            ("PS", 1.04, 1.06), ("PA 6", 1.12, 1.14), ("PA 66", 1.13, 1.15), ("PMMA", 1.17, 1.20),
            ("PC", 1.19, 1.21), ("PET", 1.33, 1.39), ("PVC", 1.30, 1.45), ("POM", 1.41, 1.43)]
PROBABLE = {"1.0": "PE / PP", "1.1": "PS / ABS", "1.2": "PA / PMMA", ">1.2": "PET / PVC"}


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


def num(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")


NOMBRE = {"microplasticos": "Microplásticos", "mesoplasticos": "Mesoplásticos"}
tipo = lambda p: "micro" if p["tipo"].strip().lower().startswith("micro") else "meso"
cnt = {t: collections.Counter(frac(p) for p in piezas if tipo(p) == t) for t in ("micro", "meso")}
n_fr = collections.Counter(frac(p) for p in piezas)
N_micro = sum(tipo(p) == "micro" for p in piezas)
N_meso = sum(tipo(p) == "meso" for p in piezas)
N_tot = len(piezas)
hundidas = [p["muestra"] for p in piezas if frac(p) == ">1.2"]

# Resultados por partícula (análisis de comprobación, salida/imagej/*_resultados.csv)
ij = {}
for c in sorted(glob.glob(str(S / "imagej" / "*_resultados.csv"))):
    n = os.path.basename(c)[: -len("_resultados.csv")]
    ij[n] = [float(r["feret_mm"]) for r in csv.DictReader(open(c, encoding="utf-8"))]
grandes = sorted(f for f in ij.get("microplasticos", []) if f >= 5)

# ------------------------------------------------------------------ gráficos


def save(fig, name):
    fig.tight_layout()
    fig.savefig(G / name, facecolor="white")
    plt.close(fig)


# 1. Separación por flotación
fig, ax = plt.subplots(figsize=(6.4, 3.4))
xs = range(len(FRACCIONES))
w = 0.36
for i, (t, lab, c) in enumerate((("micro", f"Microplásticos (N = {N_micro})", BLUE),
                                 ("meso", f"Mesoplásticos (N = {N_meso})", TEAL))):
    vals = [cnt[t].get(k, 0) for k, *_ in FRACCIONES]
    bars = ax.bar([x + (i - 0.5) * w for x in xs], vals, w, label=lab, color=c)
    ax.bar_label(bars, [v if v else "" for v in vals], fontsize=8, padding=2, color=INK)
ax.set_xticks(list(xs), [f"{f[1]} g/cm³" for f in FRACCIONES])
ax.set_ylabel("Piezas")
ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
ax.legend(loc="upper right")
ax.set_title("Piezas en cada fracción de densidad")
save(fig, "densidades.png")

# 2. Referencia de densidades frente a las soluciones
fig, ax = plt.subplots(figsize=(6.4, 3.4))
for i, (n, lo, hi) in enumerate(DENS_REF):
    k = "1.0" if hi < 1 else "1.1" if hi <= 1.1 else "1.2" if hi <= 1.2 else ">1.2"
    ax.plot([lo, hi], [i, i], lw=7, solid_capstyle="butt", color=COL[k])
    ax.text(hi + 0.012, i, n, va="center", fontsize=8, color=INK)
for d, lab, st in ((1.0, "agua", "-"), (1.025, "agua de mar", ":"), (1.1, "NaCl 1,1", "-"), (1.2, "NaCl 1,2", "-")):
    ax.axvline(d, color=SUBTLE if st == "-" else BLUE, ls=st, lw=0.9)
    ax.text(d - 0.006, len(DENS_REF) - 0.3, lab, rotation=90, fontsize=7, ha="right", va="top", color=MUTED)
ax.set_yticks([])
ax.grid(False)
ax.set_xlabel("Densidad (g/cm³)")
ax.set_xlim(0.86, 1.56)
ax.spines["bottom"].set_color(SUBTLE)
ax.set_title("Densidad de polímeros comunes y líquidos de separación")
save(fig, "referencia_densidades.png")

# 3. Piezas por zona
if any(z.get("piezas") for z in zonas):
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    vals = [int(z["piezas"] or 0) for z in zonas]
    b = ax.bar([z["zona"] for z in zonas], vals, color=[BLUE if v == max(vals) else "#a6c8ff" for v in vals], width=0.55)
    ax.bar_label(b, [f"N = {v}" for v in vals], fontsize=8, padding=2)
    ax.set_ylabel("Piezas")
    ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    ax.set_title("Piezas recogidas en cada punto")
    save(fig, "piezas_por_zona.png")

# 4. Distribución de Feret
if ij:
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    allf = [f for v in ij.values() for f in v]
    bins = list(range(0, int(max(allf)) + 2))
    orden = [k for k in ("microplasticos", "mesoplasticos") if k in ij]
    ax.hist([ij[k] for k in orden], bins=bins, stacked=True, edgecolor="white", linewidth=1,
            color=[BLUE if "micro" in k else TEAL for k in orden],
            label=[f'{NOMBRE[k]} (N = {len(ij[k])})' for k in orden])
    ax.axvline(5, color=INK, ls="--", lw=1)
    ax.text(5.12, ax.get_ylim()[1] * 0.97, "5 mm", color=INK, fontsize=8, va="top")
    ax.set_xlabel("Diámetro de Feret (mm)")
    ax.set_ylabel("Partículas")
    ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    ax.legend(loc="upper right")
    ax.set_title("Distribución del diámetro de Feret")
    save(fig, "feret_total.png")

mapa = F / "mapa.png"
fotos_dens = sorted(glob.glob(str(F / "densidad_*.*")))

# ------------------------------------------------------------------ textos (stop-slop)
ijm, ijM = ijres.get("microplasticos", {}), ijres.get("mesoplasticos", {})
zmax = max(zonas, key=lambda z: int(z.get("piezas") or 0))
zmin = min(zonas, key=lambda z: int(z.get("piezas") or 0))
fecha = grupo.get("fecha_muestreo", "")

flotan = [p["muestra"] for p in piezas if frac(p) == "1.0"]
f12 = [p["muestra"] for p in piezas if frac(p) == "1.2"]


def lista(xs):
    return ", ".join(xs[:-1]) + " y " + xs[-1] if len(xs) > 1 else "".join(xs)


ABSTRACT = (
    f"Recogimos {N_tot} fragmentos de plástico en {len(zonas)} puntos de la playa de {grupo['playa']}"
    f"{' el ' + fecha if fecha else ''}: {N_micro} microplásticos (menos de 5 mm) y {N_meso} mesoplásticos "
    f"(de 5 a 25 mm). Medimos su tamaño con ImageJ sobre fotos con regla y los separamos por densidad en agua "
    f"y en dos soluciones de NaCl (1,1 y 1,2 g/cm³). {len(flotan)} piezas flotaron en agua, compatibles con PE o PP. "
    f"{n_fr.get('1.1', 0)} flotaron a 1,1 g/cm³, una densidad propia del PS o el ABS; {n_fr.get('1.2', 0)} lo hicieron "
    f"a 1,2 g/cm³ y {n_fr.get('>1.2', 0)} se hundieron en las tres soluciones. El diámetro de Feret medio fue de "
    f"{num(ijm.get('media', 0))} mm en los microplásticos y de {num(ijM.get('media', 0))} mm en los mesoplásticos."
)

INTRO = f"""
<p>Llamamos <b>microplásticos</b> a las partículas de polímero sintético de menos de 5 mm, y <b>mesoplásticos</b> a los
fragmentos de 5 a 25 mm. Los microplásticos <b>primarios</b> llegan al medio con ese tamaño: microesferas de cosméticos,
fibras que suelta la ropa sintética al lavarla o polvo de neumático. Según la UICN, el lavado de textiles sintéticos y
el desgaste de neumáticos suman casi dos tercios de esta fuente [1]. Los <b>secundarios</b> salen de residuos más grandes
que la radiación UV, la oxidación y el roce con la arena y el oleaje parten en trozos cada vez más pequeños [1, 4].</p>
<p>El Mediterráneo es un mar semicerrado, renueva poco su agua y tiene costas muy pobladas. Cózar et al. encontraron
plástico flotante en el 100 % de los puntos que muestrearon, con concentraciones comparables a las de las grandes zonas
de acumulación de los océanos [2]. En la costa catalana, el proyecto de ciencia ciudadana <i>Surfing for Science</i>, de
la Universitat de Barcelona, mide los microplásticos que flotan cerca de la orilla y ha detectado una proporción alta de
fragmentos pequeños, que atribuye a la rotura de plásticos mayores en esa misma franja [3]. La playa recibe lo que el mar
deja en la línea de marea y devuelve al mar los residuos que la gente abandona en la arena.</p>
<p>Peces, aves e invertebrados marinos ingieren estas partículas, que además retienen contaminantes y pueden pasar a la
cadena alimentaria [4]. Como diseñadores elegimos los materiales de objetos que pueden acabar en este ciclo. Saber qué
polímeros llegan a la playa nos ayuda a escoger materiales, a diseñar para el reciclaje y a evitar piezas de un solo uso.</p>
<p>Un fragmento erosionado pierde su forma y a menudo su color, y a simple vista cuesta reconocer su polímero. La
<b>separación por densidad</b> lo acota con un método casero: cada polímero tiene su densidad, y al sumergir las piezas en
líquidos de densidad conocida las agrupamos por familias [7, 8]. PE y PP pesan menos de 1 g/cm³; PS y ABS, entre 1,0 y
1,1 g/cm³; PA y PMMA, entre 1,1 y 1,2 g/cm³. PET y PVC superan 1,2 g/cm³.</p>"""

OBJ = """<ul>
<li>Recoger micro y mesoplásticos en una playa de Barcelona y situar cada punto de muestreo con sus coordenadas GPS.</li>
<li>Contar las partículas de cada zona y medir su diámetro de Feret con ImageJ.</li>
<li>Separar los fragmentos por densidad con agua y dos soluciones de NaCl, y relacionarlos con los polímeros posibles.</li>
<li>Discutir el origen de los fragmentos y los límites de cada método.</li>
</ul>"""

METODOS = f"""
<h3>Materiales y equipos</h3>
<ul>
<li><b>Muestreo:</b> guantes, pinzas, bolsas con cierre etiquetadas por zona y un móvil con Google Maps.</li>
<li><b>Laboratorio:</b> vasos, agua del grifo, sal común (NaCl), balanza de cocina, cuchara, pinzas, papel absorbente,
fondo negro mate y regla graduada en milímetros.</li>
<li><b>Software:</b> ImageJ [6] para el análisis de partículas y una hoja de cálculo para tablas y gráficas.</li>
</ul>
<h3>Toma de muestras</h3>
<p>{'El ' + e(fecha) + ' muestreamos' if fecha else 'Muestreamos'} la playa de {e(grupo['playa'])} en {len(zonas)} puntos
(Tabla 1, Figura 1), repartidos en unos 500 m de costa entre la arena seca junto al paseo y la orilla. Guardamos las
coordenadas de cada punto con Google Maps. En cada uno recogimos con pinzas los fragmentos de plástico de la superficie
de la arena y los guardamos en una bolsa con el código de la zona.</p>
<h3>Separación de micro y mesoplásticos</h3>
<p>Lavamos las piezas con agua para quitar la arena y la sal, y las secamos sobre papel. Con la regla las separamos en dos
grupos: menos de 5 mm y de 5 a 25 mm. Descartamos conchas, piedras y restos vegetales.</p>
<h3>Análisis de tamaño con ImageJ</h3>
<p>Fotografiamos cada grupo sobre un fondo negro mate, con las piezas separadas, la cámara perpendicular y una regla en el
mismo plano. En ImageJ seguimos los pasos del tutorial de la asignatura [5]:</p>
<ol>
<li><i>Analyze › Set Scale</i>: trazamos una línea de 10 mm sobre la regla.</li>
<li>Recortamos la zona de las piezas con <i>Duplicate</i> y aplicamos <i>Process › Subtract Background</i>.</li>
<li><i>Image › Adjust › Color Threshold</i>: ajustamos el umbral hasta ver las piezas en rojo sobre fondo negro.</li>
<li><i>Analyze › Analyze Particles</i>, con un tamaño mínimo para excluir el ruido y la medida <i>Feret's diameter</i>.</li>
<li><i>Analyze › Distribution</i> para el histograma de tamaños.</li>
</ol>
<h3>Identificación por densidad</h3>
<p>Preparamos tres líquidos según el Anexo del enunciado [7]: agua del grifo (1,0 g/cm³), 100 ml de agua con 17,5 g de
NaCl (1,1 g/cm³) y 100 ml de agua con 37,5 g de NaCl (1,2 g/cm³). Probamos todas las piezas en los tres líquidos, del
menos al más denso, y anotamos en cuáles flotaba cada una. Antes de anotar removimos el vaso y soltamos las burbujas
pegadas a las piezas. La densidad de una pieza queda entre la del último líquido en el que se hunde y la del primero en
el que flota; si se hunde en los tres, supera 1,2 g/cm³.</p>"""

R_ZONAS = (f"Recogimos {N_tot} piezas. {zmax['zona']}, en la {zmax['descripcion']}, dio el máximo "
           f"({zmax['piezas']}) y {zmin['zona']}, en la {zmin['descripcion']}, el mínimo ({zmin['piezas']}).")
R_IJ = (f"ImageJ contó {ijm.get('N', N_micro)} microplásticos y {ijM.get('N', N_meso)} mesoplásticos, las mismas piezas que "
        f"separamos a mano. El diámetro de Feret medio fue de {num(ijm.get('media', 0))} mm en los microplásticos "
        f"({num(ijm.get('min', 0))} a {num(ijm.get('max', 0))} mm) y de {num(ijM.get('media', 0))} mm en los mesoplásticos "
        f"({num(ijM.get('min', 0))} a {num(ijM.get('max', 0))} mm). Para la figura de distribución repetimos el "
        f"análisis pieza a pieza con los mismos pasos en Python; las medias difieren menos de 0,3 mm de las de ImageJ.")
R_DENS = (f"{len(flotan)} de las {N_tot} piezas flotaron en agua del grifo ({lista(flotan)}). {n_fr.get('1.1', 0)} "
          f"flotaron a partir de la solución de 1,1 g/cm³, {len(f12)} solo en la de 1,2 g/cm³ ({lista(f12)}) y "
          f"{len(hundidas)} se hundieron en las tres ({lista(hundidas)}).")
DISC = [
    f"{len(flotan)} de las {N_tot} piezas flotan en agua y encajan con PE o PP. Son los polímeros más usados en envases "
    "[11] y flotan en el agua de mar (1,025 g/cm³), así que el oleaje los deja en la arena. Entre ellas está MI11, un "
    "film negro translúcido como el de una bolsa de PE. La mayoría, "
    f"{n_fr.get('1.1', 0)} piezas, tiene la densidad del PS o el ABS [8]: fragmentos rígidos de colores vivos que encajan "
    "con juguetes de playa, tapones, vasos o carcasas rotos. Como pesan más que el agua de mar, pensamos que se partieron "
    "en la propia playa o que el oleaje los arrastró por el fondo de la rompiente hasta la orilla.",
    (f"{len(grandes)} de los {N_micro} microplásticos miden entre {num(grandes[0], 1)} y {num(grandes[-1], 1)} mm de "
     "diámetro de Feret, así que por definición son mesoplásticos pequeños. Al separarlos con la regla medimos su "
     "anchura, y el diámetro de Feret mide la dimensión máxima. El análisis de imagen corrige esa clasificación."
     if grandes else ""),
    "La densidad solo acota familias de polímeros. Las cargas minerales como el carbonato cálcico o el talco y los "
    "pigmentos suben la densidad de una pieza; el aire atrapado en una grieta la baja y la arena incrustada la sube. "
    "Para confirmar el polímero harían falta la prueba de llama, el ensayo de Beilstein [10] o un FTIR.",
    "El agua disuelve unos 36 g de NaCl por cada 100 g a 25 °C [9]. Los 17,5 g de la solución de 1,1 g/cm³ tendrían "
    "que disolverse del todo, pero en el vaso quedó sal en el fondo: esa solución pudo quedar por debajo de su densidad "
    "teórica. Los 37,5 g de la solución de 1,2 g/cm³ superan ese límite, así que el exceso de sal se queda sin disolver "
    "y la solución saturada puede quedar algo por debajo de 1,2 g/cm³.",
    "En ImageJ, dos piezas que se tocan cuentan como una, y las piezas transparentes u oscuras se confunden con el "
    "fondo. La pieza MI11, el film negro translúcido, solo aparece en parte, y su tamaño real es mayor que el medido.",
]
CONCL = [
    f"Recogimos {N_tot} fragmentos en {len(zonas)} puntos de {grupo['playa']}: {N_micro} microplásticos y "
    f"{N_meso} mesoplásticos, con un máximo de {zmax['piezas']} piezas en {zmax['zona']}.",
    f"{len(flotan)} flotan en agua (PE o PP), {n_fr.get('1.1', 0)} tienen entre 1,0 y 1,1 g/cm³ (PS o ABS), "
    f"{n_fr.get('1.2', 0)} entre 1,1 y 1,2 g/cm³ y {n_fr.get('>1.2', 0)} superan 1,2 g/cm³ (PET o PVC).",
    "ImageJ cuenta y mide todas las piezas de una foto en minutos si el fondo es uniforme y las piezas no se tocan.",
    "Los bordes erosionados y los colores apagados indican plásticos secundarios: restos de objetos más grandes que "
    "alguien dejó en la playa o que trajo el mar.",
]

# Referencias en orden de cita (APA 7). Comprobadas en IUCN, PMC, repositorio UB, UNEP y campus de Elisava.
REFS = """<ol class="refs">
<li>Boucher, J. y Friot, D. (2017). <i>Primary microplastics in the oceans: A global evaluation of sources</i>. UICN. https://doi.org/10.2305/IUCN.CH.2017.01.en</li>
<li>Cózar, A., Sanz-Martín, M., Martí, E., González-Gordillo, J. I., Ubeda, B., Gálvez, J. Á., Irigoien, X. y Duarte, C. M. (2015). Plastic accumulation in the Mediterranean Sea. <i>PLoS ONE, 10</i>(4), e0121762. https://doi.org/10.1371/journal.pone.0121762</li>
<li>de Haan, W. P., Uviedo, O., Ballesteros, M., Canales, Í., Curto, X., Guart, M., Higueras, S., Molina, A., Sanchez-Vidal, A. y The Surfing for Science Group (2022). Floating microplastic loads in the nearshore revealed through citizen science. <i>Environmental Research Letters, 17</i>(4), 045018. https://doi.org/10.1088/1748-9326/ac5df1</li>
<li>GESAMP (2015). <i>Sources, fate and effects of microplastics in the marine environment: A global assessment</i> (Rep. Stud. GESAMP n.º 90). IMO/FAO/UNESCO-IOC/UNIDO/WMO/IAEA/UN/UNEP/UNDP.</li>
<li>Koch, M. A. (2022). <i>Tutorial ImageJ</i> [material docente]. Elisava, asignatura Materia.</li>
<li>Schneider, C. A., Rasband, W. S. y Eliceiri, K. W. (2012). NIH Image to ImageJ: 25 years of image analysis. <i>Nature Methods, 9</i>(7), 671-675. https://doi.org/10.1038/nmeth.2089</li>
<li>Peña, J., González, M., González, J., Perales, S. y Tubau, P. (2026). <i>R3 Materia: Identificación de microplásticos y mesoplásticos en las playas de Barcelona</i> [enunciado y anexo de separación por densidad]. Elisava.</li>
<li>Ansys (2021). <i>Ansys Granta EduPack 2021 R2</i> [software], nivel 2. Ansys, Inc. Datos de densidad citados en el anexo del enunciado.</li>
<li>Haynes, W. M. (Ed.) (2016). <i>CRC Handbook of Chemistry and Physics</i> (97.ª ed.). CRC Press. Solubilidad del NaCl en agua.</li>
<li>Koch, M. A. (2022). <i>Pràctica 3: Identificació de polímers</i> [guion de laboratorio]. Elisava, asignatura Materia.</li>
<li>Elisava (2024). <i>Aula 8: Polímeros</i> [presentación de clase]. Asignatura Materia, 1.º GEDI.</li>
<li>Esri (s. f.). <i>World Imagery</i> [mapa base]. Fuentes: Esri, Maxar y Earthstar Geographics.</li>
</ol>"""

# ------------------------------------------------------------------ CSS común
FONTS = "".join(
    f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};src:url('{b64(FU / f'{fn}-latin-{w}-{st}.woff2')}') format('woff2')}}"
    for fam, fn, ws in (("IBM Plex Sans", "ibm-plex-sans", (300, 400, 600)), ("IBM Plex Mono", "ibm-plex-mono", (400, 500)))
    for w in ws for st in (("normal", "italic") if fn.endswith("sans") else ("normal",))
)
BASE = FONTS + f"""
*{{box-sizing:border-box}} html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{margin:0;font-family:'IBM Plex Sans',sans-serif;color:{INK};font-kerning:normal}}
.mono{{font-family:'IBM Plex Mono',monospace}} img{{display:block;max-width:100%}}
table{{border-collapse:collapse;width:100%}} th{{background:{LINE};font-weight:600;text-align:left}}
td,th{{padding:5px 8px;border-bottom:1px solid {LINE};vertical-align:top}} td.n,th.n{{text-align:right;font-family:'IBM Plex Mono',monospace}}
.sw{{display:inline-block;width:9px;height:9px;margin-right:6px;vertical-align:baseline}}
"""


def fig(path, cap="", cls=""):
    if not path or not os.path.exists(path):
        return ""
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return f'<figure class="{cls}"><img src="{b64(path)}" alt="{e(os.path.basename(str(path)))}">{c}</figure>'


def tabla_zonas():
    h = "<table><tr><th>Zona</th><th>Descripción</th><th>Coordenadas</th><th class=n>N</th></tr>"
    for z in zonas:
        h += (f'<tr><td>{e(z["zona"])}</td><td>{e(z["descripcion"])}</td>'
              f'<td class="mono">{num(float(z["lat"]), 5)} N, {num(float(z["lon"]), 5)} E</td><td class=n>{e(z.get("piezas") or "")}</td></tr>')
    tot = sum(int(z.get("piezas") or 0) for z in zonas)
    return h + f"<tr class=tot><td colspan=3>Total</td><td class=n>{tot}</td></tr></table>"


def tabla_ij():
    h = ("<table><tr><th>Grupo</th><th class=n>N</th><th class=n>Feret medio (mm)</th><th class=n>Desv. típica</th>"
         "<th class=n>Mín. (mm)</th><th class=n>Máx. (mm)</th></tr>")
    for k in ("microplasticos", "mesoplasticos"):
        r = ijres.get(k)
        if r:
            h += (f'<tr><td>{NOMBRE[k]}</td><td class=n>{r["N"]}</td><td class=n>{num(r["media"], 3)}</td>'
                  f'<td class=n>{num(r["sd"], 3)}</td><td class=n>{num(r["min"], 3)}</td><td class=n>{num(r["max"], 3)}</td></tr>')
    return h + "</table>"


def tabla_frac(compact=False):
    h = "<table><tr><th>Densidad (g/cm³)</th><th>Ensayo</th><th>Polímeros posibles</th><th class=n>Micro</th><th class=n>Meso</th></tr>"
    for k, rng, ens, pol in FRACCIONES:
        h += (f'<tr><td><span class="sw" style="background:{COL[k]}"></span>{rng}</td><td>{ens}</td><td>{pol}</td>'
              f'<td class=n>{cnt["micro"].get(k, 0)}</td><td class=n>{cnt["meso"].get(k, 0)}</td></tr>')
    return h + "</table>"


def tabla_piezas():
    h = "<table class=small><tr><th>Pieza</th><th>Grupo</th><th>Color</th><th>Forma</th><th>Densidad (g/cm³)</th><th>Polímero probable</th></tr>"
    m = {k: rng for k, rng, *_ in FRACCIONES}
    for p in piezas:
        k = frac(p)
        h += (f'<tr><td class="mono">{e(p["muestra"])}</td><td>{tipo(p)}</td><td>{e(p.get("color", ""))}</td>'
              f'<td>{e(p.get("forma", ""))}</td><td><span class="sw" style="background:{COL.get(k, LINE)}"></span>{m.get(k, "?")}</td>'
              f'<td>{e(p.get("polimero") or PROBABLE.get(k, "?"))}</td></tr>')
    return h + "</table>"


# ------------------------------------------------------------------ MEMORIA A4
autores = "".join(f"<li>{e(a)}</li>" for a in grupo["autores"])
prof = "".join(f"<li>{e(p)}</li>" for p in grupo["profesores"])


def sec(n, t, cls=""):
    return f'<h2 class="{cls}"><span class="mono num">{n:02d}</span>{t}</h2>'


def ij_bloque(k, titulo):
    return (f'<div class="row3">{fig(F / f"{k}_escala_recorte.jpg", f"{titulo}: foto original con regla.")}'
            f'{fig(F / f"{k}_imagej_outlines.jpg", f"{titulo}: contornos y numeración en ImageJ.")}'
            f'{fig(F / f"{k}_imagej_histograma.jpg", f"{titulo}: histograma de Feret en ImageJ.")}</div>')


mem = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Memoria Reto 3 · Materia</title><style>{BASE}
@page{{size:A4;margin:20mm 20mm 22mm 20mm;
  @bottom-left{{content:"Materia · Reto 3 · Micro y mesoplásticos en {e(grupo['playa'])}";font:400 7.5pt 'IBM Plex Sans';color:{SUBTLE}}}
  @bottom-right{{content:counter(page);font:400 7.5pt 'IBM Plex Mono';color:{SUBTLE}}}}}
@page:first{{margin:0;@bottom-left{{content:none}}@bottom-right{{content:none}}}}
body{{font-size:9.6pt;line-height:1.55;counter-reset:fig tab}}
p{{margin:0 0 .75em}} ul,ol{{margin:0 0 .9em;padding-left:1.3em}} li{{margin:.15em 0}}
h2{{font-weight:300;font-size:21pt;line-height:1.2;margin:30px 0 14px;padding-bottom:10px;border-bottom:1px solid {INK};break-after:avoid}}
h2 .num{{display:block;font-size:8pt;font-weight:500;color:{BLUE};letter-spacing:.08em;margin-bottom:6px}}
h3{{font-weight:600;font-size:10pt;margin:1.3em 0 .4em;break-after:avoid}}
.pb{{break-before:page}}
table{{font-size:8.3pt;margin:4px 0 6px;break-inside:avoid}} table.small{{font-size:7.6pt}} td,th{{padding:4px 7px}}
tr.tot td{{font-weight:600;border-bottom:1px solid {INK}}}
.cap{{font-size:7.8pt;color:{MUTED};margin:10px 0 2px;break-after:avoid}} .cap::before{{counter-increment:tab;content:"Tabla " counter(tab) ". ";font-weight:600;color:{INK}}}
figure{{margin:10px 0;break-inside:avoid}} figure img{{margin:0 auto}}
figcaption{{font-size:7.8pt;color:{MUTED};margin-top:5px;line-height:1.4}}
figcaption::before{{counter-increment:fig;content:"Figura " counter(fig) ". ";font-weight:600;color:{INK}}}
.row3{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;align-items:start;break-inside:avoid}}
.row2{{display:grid;grid-template-columns:1fr 1fr;gap:12px;align-items:start;break-inside:avoid}}
.row3 img{{height:46mm;width:100%;object-fit:cover;background:{SURF}}} .row3 figure:nth-child(3) img{{object-fit:contain;background:#fff;border:1px solid {LINE}}}
.dens img{{height:44mm;object-fit:cover;width:100%}}
.map img{{max-height:112mm;width:auto}} .chart img{{max-height:70mm;width:auto}}
.kpi{{display:grid;grid-template-columns:repeat(4,1fr);border:1px solid {LINE};margin:4px 0 16px}}
.kpi div{{padding:10px 12px;border-right:1px solid {LINE}}} .kpi div:last-child{{border-right:0}}
.kpi b{{display:block;font-weight:300;font-size:24pt;line-height:1.1;color:{INK}}} .kpi span{{font-size:7.8pt;color:{MUTED}}}
.kpi div:first-child b{{color:{BLUE}}}
.abstract{{background:{SURF};border-left:3px solid {BLUE};padding:14px 16px;margin-bottom:22px}}
.toc{{list-style:none;padding:0;margin:0}} .toc li{{display:flex;gap:14px;padding:7px 0;border-bottom:1px solid {LINE}}}
.toc .mono{{color:{BLUE};font-size:8pt;padding-top:2px}}
.concl{{list-style:none;padding:0;counter-reset:c}} .concl{{margin-bottom:28px}} .concl li{{counter-increment:c;padding:10px 0 10px 34px;border-bottom:1px solid {LINE};position:relative;margin:0}}
.concl li::before{{content:counter(c);position:absolute;left:2px;top:6px;font:300 16pt 'IBM Plex Sans';color:{INK}}}
.refs{{font-size:8.3pt;padding-left:1.6em}} .refs li{{margin:.35em 0}}
/* portada */
.cover{{width:210mm;height:297mm;display:grid;grid-template-columns:1fr 84mm;break-after:page}}
.cover .txt{{padding:24mm 14mm 20mm 20mm;display:flex;flex-direction:column}}
.cover .eye{{font:500 8pt 'IBM Plex Mono';letter-spacing:.1em;color:{MUTED}}}
.cover .bar{{width:44px;height:4px;background:{BLUE};margin:16px 0 22px}}
.cover h1{{font-weight:300;font-size:28pt;line-height:1.14;letter-spacing:-.3px;margin:0 0 14px}}
.cover .sub{{font-size:11pt;color:{MUTED};margin:0}}
.cover .meta{{margin-top:auto;display:grid;grid-template-columns:1fr 1fr;gap:0 18px;font-size:8.6pt}}
.cover .meta div{{border-top:1px solid {INK};padding:8px 0 14px}} .cover .meta h4{{margin:0 0 5px;font:500 7.5pt 'IBM Plex Mono';letter-spacing:.08em;color:{MUTED};text-transform:uppercase}}
.cover .meta ul{{list-style:none;padding:0;margin:0}} .cover .meta li{{margin:0}}
.cover .img{{background:#000}} .cover .img img{{width:100%;height:297mm;object-fit:cover;object-position:50% 50%;max-width:none}}
</style></head><body>
<section class="cover"><div class="txt">
<div class="eye">MATERIA · RETO 3 · 1º GEDI</div><div class="bar"></div>
<h1>{e(grupo['titulo'])}</h1>
<p class="sub">Playa de {e(grupo['playa'])}{', ' + e(fecha) if fecha else ''}</p>
<div class="meta">
<div><h4>Autores</h4><ul>{autores}</ul></div>
<div><h4>Profesora</h4><ul>{prof}</ul></div>
<div><h4>Asignatura</h4>{e(grupo['asignatura'])}, {e(grupo['grupo'])}</div>
<div><h4>Curso</h4>{e(grupo['curso'])}</div>
</div></div><div class="img"><img src="{b64(F / 'mapa_portada.png')}" alt="Mapa de los puntos de muestreo"></div></section>

<h2><span class="mono num">RESUMEN</span>Abstract</h2>
<div class="abstract">{e(ABSTRACT)}</div>
<h2><span class="mono num">CONTENIDO</span>Índice</h2>
<ol class="toc">{''.join(f'<li><span class="mono">{i:02d}</span>{t}</li>' for i, t in enumerate(['Introducción', 'Objetivos', 'Parte experimental', 'Resultados y discusión', 'Conclusiones', 'Referencias bibliográficas'], 1))}</ol>

{sec(1, 'Introducción', 'pb')}{INTRO}
{sec(2, 'Objetivos')}{OBJ}
{sec(3, 'Parte experimental', 'pb')}{METODOS}

{sec(4, 'Resultados y discusión', 'pb')}
<div class="kpi"><div><b>{N_tot}</b><span>piezas en {len(zonas)} puntos</span></div><div><b>{N_micro}</b><span>microplásticos, &lt; 5 mm</span></div>
<div><b>{N_meso}</b><span>mesoplásticos, 5 a 25 mm</span></div><div><b>{len(flotan)}</b><span>piezas flotan en agua (PE o PP)</span></div></div>
<h3>4.1 Localización y recuento</h3><p>{e(R_ZONAS)}</p>
<p class="cap">Puntos de muestreo, coordenadas y número de piezas (N).</p>{tabla_zonas()}
<div class="row2" style="grid-template-columns:.8fr 1.2fr;align-items:center">{fig(mapa, "Puntos de muestreo en la playa de " + e(grupo['playa']) + ". Imagen de satélite: Esri World Imagery [12].", "map")}
{fig(G / "piezas_por_zona.png", "Número de piezas recogidas en cada punto.", "chart")}</div>

<h3 class="pb">4.2 Análisis de partículas con ImageJ</h3><p>{e(R_IJ)}</p>
<p class="cap">Resultados de <i>Analyze › Distribution</i> en ImageJ (diámetro de Feret).</p>{tabla_ij()}
{ij_bloque("microplasticos", "Microplásticos")}
{ij_bloque("mesoplasticos", "Mesoplásticos")}
{fig(G / "feret_total.png", "Diámetro de Feret de cada partícula. La línea discontinua marca el límite de 5 mm entre micro y mesoplásticos.", "chart")}

<h3>4.3 Separación por densidad</h3><p>{e(R_DENS)}</p>
<p class="cap">Fracciones de densidad, polímeros compatibles según el Anexo del enunciado [7, 8] y piezas en cada una.</p>{tabla_frac()}
<div class="row2">{fig(G / "densidades.png", "Piezas que flotan en cada líquido.")}{fig(G / "referencia_densidades.png", "Densidad de polímeros comunes frente a los líquidos de separación [8].")}</div>
<div class="row3 dens" style="grid-template-columns:repeat(4,1fr)">{''.join(fig(f, e(PIES.get(os.path.basename(f), ''))) for f in fotos_dens[:4])}</div>
<p class="cap">Resultado de cada pieza (MI: microplástico, ME: mesoplástico).</p>{tabla_piezas()}

<h3>4.4 Discusión</h3>{''.join(f'<p>{e(t)}</p>' for t in DISC if t)}

{sec(5, 'Conclusiones', 'pb')}<ol class="concl">{''.join(f'<li>{e(t)}</li>' for t in CONCL)}</ol>
{sec(6, 'Referencias bibliográficas')}{REFS}
</body></html>"""
(S / "memoria.html").write_text(mem, encoding="utf-8")

# ------------------------------------------------------------------ PÓSTER A2 (420 x 594 mm), sin pies de foto
pk = lambda k: F / f"{k}_imagej_outlines.jpg"
pos = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Póster Reto 3 · Materia</title><style>{BASE}
@page{{size:420mm 594mm;margin:0}}
html,body{{height:594mm;overflow:hidden}} body{{width:420mm;font-size:14pt;line-height:1.45;background:{LINE}}}
.grid{{display:grid;width:420mm;height:594mm;gap:.5mm;grid-template-columns:repeat(12,1fr);
  grid-template-rows:84mm 40mm 128mm 128mm 120mm 1fr}}
.t{{background:#fff;padding:9mm 10mm;display:flex;flex-direction:column;min-height:0;min-width:0}}
.t h2{{font-weight:600;font-size:15pt;margin:0 0 5mm;display:flex;gap:4mm;align-items:baseline}}
.t h2 .mono{{font-size:10pt;font-weight:500;color:{BLUE}}}
.fill{{flex:1;min-height:0;display:flex;gap:6mm;align-items:stretch}} .fill figure{{flex:1;margin:0;min-width:0;min-height:0}}
.fill img{{width:100%;height:100%;object-fit:contain}} .fill img.cover{{object-fit:cover}}
header{{grid-column:1/-1;background:{INK};color:#fff;padding:12mm 14mm 10mm;display:flex;flex-direction:column;position:relative}}
header::after{{content:"";position:absolute;left:0;bottom:0;height:3mm;width:100%;background:{BLUE}}}
header .eye{{font:500 10pt 'IBM Plex Mono';letter-spacing:.12em;color:#c6c6c6}}
header h1{{font-weight:300;font-size:47pt;line-height:1.08;letter-spacing:-.6px;margin:5mm 0 auto;max-width:330mm}}
header .who{{display:flex;justify-content:space-between;font-size:12pt;color:#c6c6c6;margin-bottom:4mm}}
header .who b{{color:#fff;font-weight:400}}
.k{{grid-column:span 3;justify-content:center}} .k b{{font-weight:300;font-size:50pt;line-height:1}} .k span{{font-size:11pt;color:{MUTED};margin-top:2mm}}
.k:first-of-type b{{color:{BLUE}}}
.ctx{{grid-column:span 4}} .ctx p{{margin:0 0 4mm}} .ctx ol{{margin:0;padding-left:5.5mm}} .ctx li{{margin:1.5mm 0}}
.map{{grid-column:span 8}}
.ij{{grid-column:1/-1}} .dn{{grid-column:1/-1}} .cc{{grid-column:span 8}} .ft{{grid-column:span 4;background:{SURF};font-size:9.5pt;color:{MUTED}}}
.ft b{{color:{INK};font-weight:600}} .ft p{{margin:0 0 3mm}}
.dn .fill{{gap:8mm}} .dn table{{font-size:9pt}} .dn td,.dn th{{padding:3px 6px}} .dn .side{{flex:1.25;display:flex;flex-direction:column;justify-content:space-between}}
.dn .why{{font-size:11pt;line-height:1.4;margin:4mm 0 0;padding-left:4mm;border-left:3px solid {BLUE}}}
.cc ol{{list-style:none;padding:0;margin:0;counter-reset:c;display:grid;grid-template-columns:1fr 1fr;gap:3mm 10mm}}
.cc li{{counter-increment:c;padding:0 0 0 10mm;position:relative;font-size:12.5pt}}
.cc li::before{{content:counter(c,decimal-leading-zero);position:absolute;left:0;top:1mm;font:500 10pt 'IBM Plex Mono';color:{BLUE}}}
</style></head><body><div class="grid">
<header><div class="eye">MATERIA · RETO 3 · 1º GEDI · ELISAVA</div>
<h1>{e(grupo['titulo'])}</h1>
<div class="who"><span><b>{' · '.join(e(a) for a in grupo['autores'])}</b></span><span>Playa de {e(grupo['playa'])} · {e(fecha)}</span></div></header>
<div class="t k"><b>{N_tot}</b><span>piezas en {len(zonas)} puntos de muestreo</span></div>
<div class="t k"><b>{N_micro}</b><span>microplásticos, menos de 5 mm</span></div>
<div class="t k"><b>{N_meso}</b><span>mesoplásticos, de 5 a 25 mm</span></div>
<div class="t k"><b>{len(flotan)}</b><span>piezas flotan en agua: PE o PP</span></div>
<div class="t ctx"><h2><span class="mono">01</span>Contexto y método</h2>
<p>Los microplásticos miden menos de 5 mm y los mesoplásticos, de 5 a 25 mm. Llegan del mar o salen de residuos que el sol
y la arena parten en la propia playa.</p>
<ol><li>Recogimos los fragmentos en {len(zonas)} puntos con sus coordenadas GPS.</li>
<li>Los contamos y medimos su diámetro de Feret con ImageJ.</li>
<li>Los separamos por flotación en agua y en NaCl de 1,1 y 1,2 g/cm³.</li></ol></div>
<div class="t map"><h2><span class="mono">02</span>Puntos de muestreo</h2><div class="fill">
<figure style="flex:.75"><img src="{b64(mapa)}" alt="Mapa"></figure><figure style="flex:1.2;display:flex;align-items:center">{f'<img src="{b64(G / "piezas_por_zona.png")}" alt="Piezas por zona">'}</figure></div></div>
<div class="t ij"><h2><span class="mono">03</span>Análisis de partículas con ImageJ</h2><div class="fill">
<figure><img class="cover" src="{b64(pk('microplasticos'))}" alt="ImageJ microplásticos"></figure>
<figure><img class="cover" src="{b64(pk('mesoplasticos'))}" alt="ImageJ mesoplásticos"></figure>
<figure style="flex:1.25"><img src="{b64(G / 'feret_total.png')}" alt="Distribución de Feret"></figure></div></div>
<div class="t dn"><h2><span class="mono">04</span>Separación por densidad</h2><div class="fill">
<figure><img src="{b64(G / 'densidades.png')}" alt="Piezas por fracción"></figure>
<figure><img src="{b64(G / 'referencia_densidades.png')}" alt="Densidades de referencia"></figure>
<div class="side">{tabla_frac()}<p class="why">{e(re.sub(r" \[[0-9, ]+\]", "", ". ".join(DISC[0].split(". ")[:2])))}.</p></div></div></div>
<div class="t cc"><h2><span class="mono">05</span>Conclusiones</h2><ol>{''.join(f'<li>{e(t)}</li>' for t in CONCL)}</ol></div>
<div class="t ft"><p><b>Profesora:</b> {', '.join(e(p) for p in grupo['profesores'])}</p>
<p><b>Referencias:</b> Boucher y Friot (2017), UICN · Cózar et al. (2015), <i>PLoS ONE</i> · de Haan et al. (2022), <i>Environ. Res. Lett.</i> · Koch (2022), Tutorial ImageJ · Ansys Granta EduPack 2021 R2 · Imagen: Esri World Imagery</p></div>
</div></body></html>"""
(S / "poster.html").write_text(pos, encoding="utf-8")

js = str(R / "scripts" / "pdf.js")
subprocess.run(["node", js, str(S / "memoria.html"), str(S / "memoria.pdf")], check=True)
subprocess.run(["node", js, str(S / "poster.html"), str(S / "poster.pdf"), "420mm", "594mm"], check=True)
