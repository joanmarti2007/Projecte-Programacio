# -*- coding: utf-8 -*-
# Metodologías del Diseño · recuperación de la prueba teórica (28 ene) y repaso para el Brief.
import json, re, os
here = os.path.dirname(os.path.abspath(__file__))
_src = os.path.join(here, 'metodologias_src')
_h = open(os.path.join(_src, 'metod.html'), encoding='utf-8').read()
_mq = json.load(open(os.path.join(_src, 'mq.json'), encoding='utf-8'))

COL = dict(intro='#e3c46a', dt='#f0b37e', crea='#f2a7b8', inv='#9fbbe0', user='#b8cfa0', incl='#c9c2e6',
           ergo='#dfa88f', exp='#8fd0c8', iter='#d6c08a', proto='#a9c7e8', fut='#c5d98f')
T = [dict(id=k, n=v['n'], c=COL[k]) for k, v in _mq['TOPICS'].items()]

HERO = '''<svg viewBox="0 0 420 320" fill="none" font-family="JetBrains Mono,monospace" font-size="11">
<path d="M20 160L110 70L200 160L110 250Z" fill="#9fbbe0" fill-opacity=".35" stroke="#26251e" stroke-width="2"/>
<path d="M200 160L290 70L380 160L290 250Z" fill="#f0b37e" fill-opacity=".35" stroke="#26251e" stroke-width="2"/>
<path d="M20 160H380" stroke="#807d72" stroke-dasharray="4 4"/>
<circle cx="200" cy="160" r="7" fill="#f54e00"/><circle cx="380" cy="160" r="7" fill="#26251e"/>
<text x="62" y="50" fill="#26251e">Descubrir</text><text x="66" y="280" fill="#26251e">Definir</text>
<text x="246" y="50" fill="#26251e">Desarrollar</text><text x="262" y="280" fill="#26251e">Entregar</text>
<text x="156" y="186" fill="#f54e00">brief</text><text x="340" y="186" fill="#26251e">solución</text>
<path d="M300 112C330 84 360 92 372 120" stroke="#f54e00" stroke-width="1.5"/><path d="M366 112L373 121L362 123" stroke="#f54e00" stroke-width="1.5"/>
<text x="318" y="78" fill="#f54e00">itera</text>
<rect x="24" y="14" width="150" height="24" rx="6" fill="#fff" stroke="#e6e5e0"/><text x="34" y="30" fill="#807d72">doble diamante</text>
</svg>'''

def _clean(s):
    s = s.replace('class="steps"', 'class="chips"').replace('class="tbl-wrap"', 'class="tblw"')
    s = re.sub(r'<span class="blocktag">.*?</span>\s*', '', s, flags=re.S)
    return s.strip()

TOPIC_OF = {'ap-lect': 'dt'}
RES = []
for m in re.finditer(r'<section id="(ap-[a-z]+)">(.*?)</section>', _h, re.S):
    sid, body = m.group(1), m.group(2)
    t = TOPIC_OF.get(sid, sid[3:])
    tit = re.sub(r'<[^>]+>', '', re.search(r'<h2>(.*?)</h2>', body, re.S).group(1)).strip()
    body = re.sub(r'<h2>.*?</h2>', '', body, count=1, flags=re.S)
    RES.append(dict(id='r-' + sid[3:], t=t, titulo=tit, html=_clean(body)))
assert len(RES) == 12, len(RES)
# las lecturas, al final: son largas y se repasan aparte
RES = RES[1:] + RES[:1]

F = []
def f(t, titulo, html, nota=''): F.append(dict(t=t, titulo=titulo, html=html, nota=nota))
f('intro', 'Munari: 12 pasos', '<p>Problema · Definición · Componentes · Recopilación de datos · Análisis · <b>Creatividad</b> · Materiales y tecnologías · Experimentación · Modelos · Verificación · Dibujos constructivos · Solución</p>', 'La creatividad sustituye a la «idea». Ejemplo: el arroz verde.')
f('intro', 'Método, metodología, técnica, herramienta', '<p><b>Método</b>: camino de pasos · <b>Metodología</b>: estudio y conjunto de métodos · <b>Técnica</b>: procedimiento dentro de un paso · <b>Herramienta</b>: el soporte (plantilla, canvas, software)</p>', 'Pregunta clásica de test: no los confundas.')
f('dt', 'Brown: los tres espacios', '<p><b>Inspiración</b> → <b>Ideación</b> → <b>Implementación</b></p><p>Deseable (personas) · Factible (tecnología) · Viable (negocio)</p>', 'HBR 2008. Edison como primer design thinker.')
f('dt', 'Doble diamante', '<p>Descubrir (diverge) · Definir (converge) · Desarrollar (diverge) · Entregar (converge)</p>', 'Design Council. Nessler lo revisa: «hacer lo correcto» y «hacerlo bien».')
f('dt', 'IDEO: mentalidades', '<p>Confianza creativa · Hazlo · Aprende del fracaso · Empatía · Abraza la ambigüedad · Optimismo · Itera</p>', 'Field Guide to Human-Centered Design (2015).')
f('dt', 'Verweij', '<p>«Prescribed design processes are for bad designers»</p>', 'Dezeen 2015: el proceso real es caótico y no se repite.')
f('crea', 'Divergir y converger', '<p>Primero muchas ideas sin juzgar; después se filtran con criterios.</p>', 'Brainstorming, SCAMPER, 6 sombreros, analogías.')
f('user', 'User research', '<p>Entrevista · Observación · Encuesta · Persona · Customer journey · Mapa de empatía</p>', 'Cualitativo = por qué; cuantitativo = cuánto.')
f('exp', 'Diseño experimental', '<p>Hipótesis → variables (independiente, dependiente, de control) → protocolo → prueba piloto → recogida → análisis</p>', 'Cambia una variable cada vez.')
f('iter', 'Ciclo de iteración', '<p>Prototipar → probar → analizar → refinar</p>', 'Fallar pronto y barato.')
f('proto', 'Roles del prototipo', '<p>Explorar · Evaluar · Comunicar</p>', 'Baja fidelidad al principio, alta al final.')
f('inv', 'Citar bien', '<p>Autor, año, título, publicación/editorial (APA)</p>', 'Contrasta la fuente: autor, fecha, objetivo, evidencia.')

P = []
def p(id, t, titulo, enun, pasos, res): P.append(dict(id=id, t=t, titulo=titulo, enunciado=enun, pasos=pasos, resultado=res))
p('c1', 'exp', 'Plantear un diseño experimental', '<p>Quieres saber si el diámetro del mango de una taza cambia lo cómoda que resulta. Plantea el experimento.</p>',
  ['Hipótesis: un mango de 25 mm se valora como más cómodo que uno de 15 mm.', 'Variable independiente: el diámetro (15, 20, 25 mm). Dependiente: la comodidad valorada de 1 a 5 y el tiempo de agarre. Control: peso, material, líquido y altura.', 'Protocolo: mismas instrucciones, orden aleatorio de las tazas, 10–15 participantes.', 'Prueba piloto con 2–3 personas para ajustar el protocolo.', 'Analizar: media por diámetro y comentarios.'],
  'Hipótesis, tres tipos de variables, protocolo, piloto y análisis: es el esquema que se pide siempre.')
p('c2', 'dt', 'Aplicar el doble diamante a un brief', '<p>Brief: «rediseñar la parada de autobús de tu barrio». Describe qué harías en cada fase.</p>',
  ['Descubrir: observar la parada a distintas horas, entrevistar a usuarios (personas mayores, padres con carrito).', 'Definir: sintetizar en un problema concreto, p. ej. «no hay sitio para esperar sentado protegido de la lluvia».', 'Desarrollar: generar muchas ideas (brainstorming, SCAMPER) y prototipos baratos.', 'Entregar: probar, iterar y concretar la solución final.'],
  'Dos veces divergir y converger: primero sobre el problema y después sobre la solución.')
p('c3', 'user', 'Elegir técnicas de user research', '<p>Para un pastillero para personas mayores, ¿qué técnicas usarías y qué te da cada una?</p>',
  ['Observación en casa: cómo lo usan de verdad (contexto).', 'Entrevista: motivos, miedos y rutinas (cualitativo).', 'Encuesta: cuántos olvidan tomas (cuantitativo).', 'Síntesis: persona y customer journey.'],
  'Combina cualitativo y cuantitativo y termina en una herramienta de síntesis.')
p('c4', 'incl', 'Diseño inclusivo', '<p>Explica la diferencia entre diseñar «para la media» y diseño inclusivo con un ejemplo.</p>',
  ['La media no existe: un producto «medio» deja fuera a muchos.', 'Diseño inclusivo: partir de los extremos y de exclusiones (permanentes, temporales, situacionales).', 'Ejemplo: abrebotellas pensado para artrosis que también usa quien tiene las manos mojadas.'],
  'Diseñar para los extremos beneficia también a la mayoría (efecto bordillo).')
p('c5', 'iter', 'Justificar una iteración', '<p>Tu primer prototipo de lámpara se vuelca. ¿Cómo documentas la iteración?</p>',
  ['Qué se probó y cómo (prueba y observación).', 'Qué falló (centro de gravedad alto) y por qué.', 'Cambio decidido (base más pesada o más ancha) y siguiente prototipo.', 'Volver a probar con el mismo criterio.'],
  'Prototipo, prueba, aprendizaje y cambio: cada vuelta debe dejar constancia del porqué.')

Q = []
for i, x in enumerate(_mq['Q']):
    Q.append(dict(id=f'q{i+1}', t=x['t'], q=x['q'], o=x['o'], a=0,
                  e=x['e'] + (f' <span class="src">Fuente: {x["s"]}</span>' if x.get('s') else '')))

def crit(*c): return [list(x) for x in c]
SIM = [dict(id='m1', titulo='Simulacro de desarrollo', min=60, ej=[
  dict(titulo='Proceso y método', puntos=2.5, enunciado='<p>a) Diferencia método, metodología, técnica y herramienta. b) Enumera los pasos de Munari y explica el papel de la creatividad.</p>',
       solucion='<p>a) Ver formulario. b) Problema, definición, componentes, recopilación, análisis, creatividad, materiales y tecnologías, experimentación, modelos, verificación, dibujos constructivos, solución. La creatividad trabaja dentro de los límites de los datos analizados.</p>',
       criterios=crit(('a) Cuatro conceptos', 1), ('b) Pasos en orden', 1), ('b) Creatividad', 0.5))),
  dict(titulo='Lecturas', puntos=2.5, enunciado='<p>Compara la postura de Brown (design thinking) con la de Verweij sobre los procesos de diseño.</p>',
       solucion='<p>Brown: el design thinking es una disciplina que cualquiera puede aplicar en tres espacios (inspiración, ideación, implementación) para unir lo deseable, factible y viable. Verweij: los procesos prescritos son para malos diseñadores; el proceso real es caótico y no se repite.</p>',
       criterios=crit(('Brown', 1), ('Verweij', 1), ('Comparación', 0.5))),
  dict(titulo='Diseño experimental', puntos=2.5, enunciado='<p>Plantea un experimento para comparar dos texturas de agarre de un mango.</p>',
       solucion='<p>Hipótesis, variable independiente (textura), dependientes (comodidad, fuerza, tiempo), control, protocolo, prueba piloto, análisis.</p>',
       criterios=crit(('Hipótesis', 0.5), ('Variables', 1), ('Protocolo y piloto', 0.5), ('Análisis', 0.5))),
  dict(titulo='User research e inclusión', puntos=2.5, enunciado='<p>a) Dos técnicas cualitativas y una cuantitativa y para qué sirve cada una. b) Qué es una exclusión situacional, con un ejemplo.</p>',
       solucion='<p>a) Entrevista y observación (por qué); encuesta (cuánto). b) Una limitación que depende del contexto: llevar un bebé en brazos y tener solo una mano libre.</p>',
       criterios=crit(('a) Técnicas', 1.5), ('b) Exclusión situacional', 1))),
])]

PLAN = [
 dict(id='b1', t='intro', h='Proceso y método', tasks=[['Resumen', 'resumen', 'r-intro'], ['Test: proceso y método', 'test', 'intro']]),
 dict(id='b2', t='dt', h='Design thinking', tasks=[['Resumen', 'resumen', 'r-dt'], ['Test', 'test', 'dt']]),
 dict(id='b3', t='dt', h='Lecturas obligatorias', tasks=[['Resumen de las lecturas', 'resumen', 'r-lect'], ['Formulario', 'formulario', '']]),
 dict(id='b4', t='crea', h='Creatividad e investigación', tasks=[['Resumen: creatividad', 'resumen', 'r-crea'], ['Resumen: investigación', 'resumen', 'r-inv'], ['Test', 'test', 'crea']]),
 dict(id='b5', t='user', h='User research', tasks=[['Resumen', 'resumen', 'r-user'], ['Caso 3', 'problemas', 'p-c3'], ['Test', 'test', 'user']]),
 dict(id='b6', t='incl', h='Inclusión y ergonomía', tasks=[['Resumen: inclusión', 'resumen', 'r-incl'], ['Resumen: ergonomía', 'resumen', 'r-ergo'], ['Caso 4', 'problemas', 'p-c4']]),
 dict(id='b7', t='exp', h='Diseño experimental', tasks=[['Resumen', 'resumen', 'r-exp'], ['Caso 1', 'problemas', 'p-c1'], ['Test', 'test', 'exp']]),
 dict(id='b8', t='iter', h='Iteración y prototipado', tasks=[['Resumen: iteración', 'resumen', 'r-iter'], ['Resumen: prototipado', 'resumen', 'r-proto'], ['Caso 5', 'problemas', 'p-c5']]),
 dict(id='b9', t='fut', h='ODS y especulativo', tasks=[['Resumen', 'resumen', 'r-fut'], ['Test', 'test', 'fut']]),
 dict(id='b10', t='dt', h='Simulacro tipo test', tasks=[['25 preguntas en 30 minutos', 'simulacros', ''], ['Falladas', 'test', 'falladas']]),
 dict(id='b11', t='exp', h='Simulacro de desarrollo', tasks=[['Hacerlo en 60 minutos', 'simulacros', 'm1'], ['Caso 2', 'problemas', 'p-c2']]),
 dict(id='b12', t='intro', h='Repaso ligero', tasks=[['Formulario', 'formulario', ''], ['Falladas', 'test', 'falladas']]),
]

DATA = dict(
 asig=dict(title='Metodologías del Diseño · Recuperación', key='met-final-v1', mk='Me', nombre='Metodologías', sub='Recuperación · GEDI 1.º', eyebrow='Toda la teoría',
  search='Página de estudio para la recuperación de la prueba teórica de Metodologías del Diseño: proceso y método, design thinking, creatividad, investigación, user research, diseño inclusivo, ergonomía, diseño experimental, iteración, prototipado, ODS y diseño especulativo, y las lecturas obligatorias. Resumen, fichas, casos resueltos, 271 preguntas tipo test y simulacros.',
  h1='Recuperación de Metodologías del Diseño', lead='Metodologías no tiene examen final: la prueba teórica (20 %) fue el 2 de diciembre y se recupera en la semana de evaluación complementaria. Aquí está toda la teoría, las lecturas, 271 preguntas tipo test, casos resueltos y dos simulacros.',
  examDate='2027-01-28', examLbl='la recuperación', examH='Recuperación de la prueba teórica (20 %)', dateNote='Fecha orientativa: el 28 de enero es el día de Metodologías en la evaluación complementaria. Confírmala en el campus.',
  entraNota='Entra lo de las sesiones de aula hasta el 2 de diciembre y las lecturas obligatorias del IM. Si aprobaste la prueba, usa esta página para el Brief y las preguntas de la presentación.',
  formato='<p style="margin:6px 0 0">La prueba fue de investigación teórica. No sabemos si la recuperación será tipo test o de desarrollo, así que tienes los dos simulacros.</p>',
  evaluacion='<div class="grid g3" style="margin-top:10px;gap:10px 24px"><p style="margin:0"><b>Prueba teórica: 20 %</b>, recuperable.</p><p style="margin:0"><b>Brief: 40 %</b>, entrega y presentación el 11 de enero.</p><p style="margin:0"><b>IM: 30 %</b>, entrega final el 18 de diciembre.</p></div>',
  planNota='Un bloque al día hasta la víspera; con tanto margen, haz los bloques después de los exámenes del 11 al 13 de enero.',
  simNota='Un simulacro tipo test (25 preguntas al azar, 30 minutos) y uno de desarrollo (4 preguntas, 60 minutos).',
  probNota='Casos prácticos del tipo que se pregunta: intenta responder en papel antes de abrir los pasos.',
  formNota='Fichas de autores, modelos y listas que conviene saber de memoria.',
  hero=HERO, sugs=['¿Qué decía Verweij?', 'Explícame el doble diamante', 'Hazme 3 preguntas'],
  shuffle=True, testSim=dict(n=25, min=30),
  rules='Eres el tutor de Metodologías del Diseño (1.º del Grado en Ingeniería de Diseño Industrial, Elisava) de un estudiante que prepara la recuperación de la prueba teórica. Entran: método y proceso (Munari), design thinking (Brown, IDEO, doble diamante, Nessler, Verweij, Delft Design Guide, Del Corral et al.), creatividad, investigación y uso de la información, user research, diseño inclusivo, ergonomía, diseño experimental, iteración, prototipado, ODS y diseño especulativo.',
  fuentes=['Página «Metodologías del Diseño GEDI»: plan de trabajo, plan docente, diapositivas de clase y lecturas del IM.', 'Preguntas elaboradas con IA, no oficiales del profesorado.', 'Diapositivas de diseño experimental e iteración de tus Descargas.']),
 temas=T, resumen=RES, formulas=F, problemas=P, preguntas=Q, simulacros=SIM, plan=PLAN,
 dates=[['18 dic', 'viernes', 'Entrega final del IM (30 %).'], ['23 dic – 6 ene', 'vacaciones', 'Navidad.'], ['11 ene', 'lunes', 'Brief: entrega y presentación (40 %).'], ['28 ene', 'evaluación complementaria', 'Recuperación de la prueba teórica.', True]],
)
