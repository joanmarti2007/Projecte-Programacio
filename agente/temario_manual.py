# -*- coding: utf-8 -*-
# Resumen del temario de cada asignatura, escrito a mano a partir de los planes docentes
# y de las páginas de estudio que ya existen. Es lo que el agente ve siempre, aunque la
# búsqueda en los apuntes no encuentre nada.

ASIGNATURAS = [
    dict(id='algebra', nombre='Álgebra y Cálculo', fuente='página «Álgebra y Cálculo GEDI» (resumen del índice)',
         resumen="""Bloque 1 · Álgebra lineal
1.1 Matrices, determinante, inversa (existe solo si det ≠ 0) y sistemas de ecuaciones (compatible determinado, indeterminado, incompatible; Rouché-Frobenius).
1.2 Vectores, combinación lineal, subespacio generado, dependencia e independencia lineal, base, coordenadas y cambio de base.
1.3 Aplicaciones lineales: matriz asociada (las columnas son las imágenes de la base), núcleo e imagen, composición (la primera que actúa se escribe a la derecha).
1.4 Valores y vectores propios, polinomio característico, diagonalización (no siempre posible: un giro en el plano no tiene vectores propios reales).
1.5 Transformaciones ortogonales: en el plano giros (det +1) y simetrías (det −1); en el espacio giro alrededor de un eje, simetría respecto a un plano y rotosimetría. Coordenadas homogéneas (x, y, 1) para traslaciones; transformación respecto a un punto = trasladar al origen, transformar y devolver.
Bloque 2 · Cálculo
2.1 Curvas: explícitas y paramétricas, vector tangente, cónicas (circunferencia, elipse, parábola, hipérbola). Interpolación: Lagrange (pasa por todos los puntos, oscila en los extremos), splines (trozos suaves), Bézier (pasa por el primer y último punto de control).
2.2 Funciones de dos variables y superficies: curvas de nivel, derivadas parciales, gradiente (dirección de máxima subida), puntos críticos: máximo, mínimo y punto de silla (hessiana).
2.3 Optimización con y sin restricciones (p. ej. la lata de volumen fijo que gasta menos material tiene altura = diámetro).
2.4 Integración: integrales definidas, áreas entre curvas e integrales dobles.
Se trabaja con Mathcad (hojas de práctica y proyectos)."""),
    dict(id='expresion', nombre='Expresión Artística', fuente='ninguna',
         resumen="""Todavía no hay apuntes de esta asignatura en la web. Trabajos hechos en el curso que se conocen: pósteres (p. ej. un póster retro A3) y maquetación editorial (catálogo e informe A4 con retícula y estilos de párrafo en InDesign). No hay temario oficial cargado: si preguntan por contenidos, explica con conocimiento general de dibujo, color, composición, tipografía y maquetación, y avisa de que no sale de sus apuntes."""),
    dict(id='programacion', nombre='Fundamentos de Programación', fuente='plan docente y apuntes de «Programación Parcial 2» (Processing 4, modo Java)',
         resumen="""Lenguaje: Processing 4 (modo Java). Plan docente:
Bloque I · Introducción a la programación: tipos de datos y variables, herramientas de dibujo (size, background, fill, stroke, rect, ellipse, line…), estructuras de control condicional (if/else, expresiones booleanas), datos estructurados (arrays y matrices) y estructuras iterativas (for, while, bucles anidados). Challenges 1-4 y Proyecto 1 (lámpara).
Bloque II · Algorítmica (segundo parcial): funciones y paso de parámetros (por valor; los arrays y objetos se pasan por referencia), funciones con retorno, cambio de estado y eventos (mousePressed, keyPressed, variables de estado), esquemas de búsqueda, lectura de ficheros (BufferedReader con try/catch, loadStrings, split, int(), float()), programación orientada a objetos (clase, atributos, constructor, métodos, new, arrays de objetos, getters y setters). Proyecto 2 usa PVector.
Bloque III · Programación aplicada a la ingeniería (resolución matemática, programación tangible, robótica, reconocimiento corporal, visualización de información, apps).
Detalles de Processing que caen en examen: la división entre int es entera (7/2 = 3); println de un float escribe al menos un decimal (5.0); float() e int() convierten texto."""),
    dict(id='materia', nombre='Materia', fuente='página «Materia GEDI» y simulador de diagramas de fases',
         resumen="""Bloques: I origen de los materiales · II elemento, materia y material · III diagramas de fases · IV descripción de materiales. Evaluación: participación 5 %, Parcial 1 25 %, Parcial 2 25 %, Reto 1 (colores de la corrosión) 20 %, Reto 2 (identificación y búsqueda de materiales) 10 %, Reto 3 (microplásticos) 15 %; hace falta un 4 de media en los exámenes.
Tema 1 Historia y familias de materiales: piedra, cobre, bronce, hierro, acero, plásticos (baquelita 1907), silicio, grafeno. Familias: metales, cerámicas, polímeros, compuestos.
Tema 2 Estructura atómica y enlaces: capas electrónicas (2n²), enlace iónico, covalente y metálico; fuerzas de Van der Waals y puentes de hidrógeno entre cadenas de polímero.
Tema 3 Estructura cristalina: celda unidad, BCC (FEA 0,68), FCC y HCP (0,74), defectos (vacantes, intersticiales, sustitucionales, dislocaciones, bordes de grano), mecanismos de endurecimiento (solución sólida, afino de grano, deformación en frío, precipitación), difusión (leyes de Fick, carburación).
Tema 4 Diagramas de fases: fases presentes, composición de cada fase (isoterma/línea de reparto) y proporción (regla de la palanca). Cu-Ni (solubilidad total), Pb-Sn (eutéctico, solubilidad parcial), Fe-C: 0,022 / 0,76 / 2,14 / 4,3 / 6,7 % C; 727 °C (eutectoide → perlita = ferrita + cementita), 912 °C y 1147 °C (eutéctico, ledeburita). Hipo e hipereutectoides.
Tema 5 Tratamientos térmicos: curvas TTT; enfriamiento lento → perlita, intermedio → bainita, rápido (temple) → martensita, dura y frágil; revenido para reducir fragilidad; recocido, normalizado.
Tema 6 Aceros y fundiciones: acero hasta 2,14 % C (más C, más duro y frágil); inoxidables con Cr ≥ 11 % (austeníticos con Ni, no magnéticos); fundiciones > 2,14 % C (gris, blanca, dúctil).
Temas siguientes (Parcial 2): no ferrosos, cerámicas, polímeros (termoplásticos, termoestables, elastómeros, identificación de polímeros en laboratorio) y compuestos. Confirmar el alcance exacto del Parcial 2 con la profesora."""),
    dict(id='metodologias', nombre='Metodologías del Diseño', fuente='página «Metodologías del Diseño GEDI» (apuntes y lecturas)',
         resumen="""Plan docente: I Metodología científica (proceso, métodos y ciencia, técnicas de investigación, análisis). II Metodologías de diseño (centrado en la persona, experimentación y crítica, prospectiva y diseño especulativo, creatividad). III Metodologías de desarrollo (ingeniería de desarrollo, materiales, ergonomía, viabilidad, propuesta de valor). IV Metodologías de comunicación (prototipado para comunicar, documento de investigación, citación).
Temas de los apuntes: proceso y método (Munari, Nigel Cross, ingeniería de diseño en Elisava), design thinking (Tim Brown), IDEO Field Guide to HCD, doble diamante y Dan Nessler, Delft Design Guide, crítica de Lucas Verweij, técnicas de creatividad, método científico y uso de la información, user research, diseño inclusivo, ergonomía y antropometría, diseño experimental, iteración, roles del prototipado (Houde y Hill), ODS y diseño especulativo.
La «Prueba de investigación teórica» (tipo test) vale el 20 % y es recuperable."""),
]
