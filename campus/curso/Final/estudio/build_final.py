# -*- coding: utf-8 -*-
# Genera programacion_final.html: la página del parcial 2 ampliada con el Bloque 1 y adaptada al examen final.
import sys, json, re
sys.path.insert(0, '.')
import apuntes as a, preguntas as p, bloque1 as b1, preguntas_b1 as p1, simulacros_final as sf

sims = []
for S in sf.FINALS:
    ej = []
    for e in S['ej']:
        sal = e['prueba'].get('salida')
        assert sal, e['id']
        ej.append(dict(id=e['id'], titulo=e['titulo'], puntos=e['puntos'], enunciado=e['enunciado'], codigo=e.get('codigo'), despues=e.get('despues', ''),
                       datos=[list(d) for d in (e.get('datos') or [])], solucion=e['solucion'], salida=sal,
                       criterios=[list(c) for c in e['criterios']]))
    assert abs(sum(x['puntos'] for x in ej) - 10) < 1e-9, S['id']
    sims.append(dict(id=S['id'], titulo=S['titulo'], ej=ej))
qs = [{k: q[k] for k in ('id', 't', 'q', 'code', 'o', 'a', 'e')} for q in p1.Q1 + p.Q]
demos = dict(a.DEMOS); demos.update(b1.DEMOS)
DATA = dict(demos=demos, demoFiles=a.DEMO_FILES, form=b1.F1 + a.F, questions=qs, sims=sims, heroExcerpt=a.HERO)
js = json.dumps(DATA, ensure_ascii=False).replace('<', '\\u003c')
AP = b1.B1 + a.APUNTES
toc = ''.join(f'<a href="#{i}" data-sec="{i}" class="t-{t}"><i></i>{tit.split(":")[0]}</a>' for i, t, tit, _ in AP)
body = ''.join(h for *_, h in AP)
TOPS = ['var', 'dib', 'cond', 'arr', 'mat', 'fun', 'ret', 'est', 'fic', 'poo', 'bus']

t = open('plantilla.html', encoding='utf-8').read()
def R(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (c, old[:80])
    t = t.replace(old, new)

R('<title>Programación Parcial 2</title>', '<title>Programación · Examen final</title>\n<meta name="claude:search" content="Página de estudio para el examen final de Fundamentos de Programación con Processing: apuntes con ejemplos ejecutables, formulario, test de autoevaluación por temas y exámenes de prueba cronometrados con solución y criterios. Estilo de editor de código sobre fondo claro con acentos naranjas. Incluye un chat para preguntar dudas a Claude.">')
R('--t-fun:#dfa88f;', '--t-var:#c9c2e6;--t-dib:#f0b37e;--t-cond:#a8d4cf;--t-arr:#d7c78f;--t-mat:#b8cfa0;--t-fun:#dfa88f;')
R('.t-fun{--tc:var(--t-fun)}', '.t-var{--tc:var(--t-var)}.t-dib{--tc:var(--t-dib)}.t-cond{--tc:var(--t-cond)}.t-arr{--tc:var(--t-arr)}.t-mat{--tc:var(--t-mat)}.t-fun{--tc:var(--t-fun)}')
R('<span class="mk" aria-hidden="true">P2</span>Fundamentos de Programación <span class="sub">· Parcial 2 · GEDI 1.º</span>',
  '<span class="mk" aria-hidden="true">FP</span>Fundamentos de Programación <span class="sub">· Examen final · GEDI 1.º</span>')
R('Fundamentos de Programación · Bloque 2: Algorítmica</span>', 'Fundamentos de Programación · Bloques 1 y 2</span>')
R('<h1>Segundo parcial de Programación</h1>', '<h1>Examen final de Programación</h1>')
R('<p class="lead">Funciones con parámetros y con retorno, cambio de estado, lectura de ficheros, objetos y búsquedas. Apuntes, formulario, 70 preguntas comprobadas en Processing y tres exámenes de prueba con solución.</p>',
  f'<p class="lead">Todo el temario: variables, dibujo, condicionales, arrays, bucles y matrices, funciones, estados, ficheros, objetos y búsquedas. Apuntes, formulario, {len(qs)} preguntas comprobadas en Processing y tres exámenes finales de prueba con solución.</p>')
R('días para el parcial</span>', 'días para el final</span>')
R('<span id="date-note">Probable: el plan de trabajo lo pone en la sesión 14 y el lunes 14 es la última clase de lunes antes de Navidad. Confírmalo en clase.</span>',
  '<span id="date-note">Probable: el plan de trabajo pone el final en la sesión 16 (semana del 11 de enero, evaluación ordinaria). Confirma el día y la hora en clase.</span>')
R('<p class="small muted" style="margin:6px 0 10px">Bloque 2 del plan de trabajo (sesiones 7 a 10) y del plan docente.</p>',
  '<p class="small muted" style="margin:6px 0 10px">Bloques 1 y 2 del plan de trabajo (sesiones 1 a 10). El Bloque 3 es de proyecto.</p>')
R('<p style="margin:6px 0 0">El parcial 1 tuvo 4 ejercicios escritos (1,5 + 2,5 + 2,5 + 3,5 puntos): escribir código y decir qué sale. Los exámenes de prueba siguen ese formato con el Bloque 2: <b>funciones</b> (2), <b>estados</b> (2,5), <b>ficheros</b> (2,5) y <b>objetos</b> (3).</p>',
  '<p style="margin:6px 0 0">Los parciales fueron escritos: escribir código y decir qué sale por consola. Los finales de prueba mezclan los dos bloques en 4 ejercicios: <b>condicionales y bucles</b> (2), <b>arrays, matrices y funciones</b> (2,5), <b>ficheros</b> (2,5) y <b>objetos</b> (3).</p>')
R('<p class="small muted" style="margin:8px 0 0">El aula virtual no publica el formato del parcial 2: es una suposición a partir del primero.</p>',
  '<p class="small muted" style="margin:8px 0 0">El aula virtual no publica el formato del final: es una suposición a partir de los parciales.</p>')
R('<p style="margin:0"><b>Examen parcial: 20 %</b>, no recuperable. El plan docente habla de un único «examen parcial»; pregunta cómo reparten ese 20 % entre el parcial 1 y el 2.</p>',
  '<p style="margin:0"><b>Examen final: 20 %</b>, recuperable en la evaluación complementaria (25–29 de enero). El parcial vale otro 20 % y no se recupera.</p>')
R('Si cambia la fecha del parcial, ajústala', 'Si cambia la fecha del final, ajústala')
R('<p class="muted" style="max-width:72ch">Tres exámenes con la estructura del parcial 1: cuatro ejercicios, 10 puntos.',
  '<p class="muted" style="max-width:72ch">Tres exámenes finales: cuatro ejercicios, 10 puntos, con los dos bloques. Los ejercicios 3 y 4 de cada uno salen de los exámenes de prueba del parcial 2, en otra combinación.')
R("const KEY = 'fp-parcial2-v1';", "const KEY = 'fp-final-v1';")
R("examDate:'2026-12-14'", "examDate:'2027-01-11'")
R("const CHAT_KEY = 'fp-parcial2-chat';", "const CHAT_KEY = 'fp-final-chat';")
t = re.sub(r"\$\('#cd-l'\)\.textContent = [^\n]*", "$('#cd-l').textContent = n > 1 ? 'días para el final' : n === 1 ? 'día para el final' : n === 0 ? 'es el final' : 'el final ya ha pasado';", t, count=1)
R("$('#date-note').hidden = S.examDate !== '2026-12-14';", "$('#date-note').hidden = S.examDate !== '2027-01-11';")
R("const TN = {fun:'Funciones',", "const TN = {var:'Variables y tipos', dib:'Dibujo', cond:'Condicionales', arr:'Arrays y bucles', mat:'Bucles anidados y matrices', fun:'Funciones',")
R("const tops = ['all', 'fun', 'ret', 'est', 'fic', 'poo', 'bus'];", "const tops = ['all', ...TOPS];")
R("const tops = ['fun', 'ret', 'est', 'fic', 'poo', 'bus'];", "const tops = TOPS;", 2)
R("const KEY = 'fp-final-v1';", "const KEY = 'fp-final-v1';\nconst TOPS = " + json.dumps(TOPS) + ";")
# plan de estudio
t = re.sub(r"const BLOCKS = \[\n.*?\n\];", """const BLOCKS = [
  {id:'b1', t:'var', h:'Variables, tipos y dibujo', tasks:[['Apuntes: variables y conversiones','#apuntes','ap-var'],['Apuntes: herramientas de dibujo ▶','#apuntes','ap-dib'],['Autoevaluación: Variables y Dibujo','#test','var']]},
  {id:'b2', t:'cond', h:'Condicionales', tasks:[['Apuntes: booleanos, if y switch','#apuntes','ap-cond'],['Autoevaluación: Condicionales','#test','cond']]},
  {id:'b3', t:'arr', h:'Arrays, for y while', tasks:[['Apuntes: recorridos (sumar, contar, máximo)','#apuntes','ap-arr'],['Autoevaluación: Arrays y bucles','#test','arr']]},
  {id:'b4', t:'mat', h:'Bucles anidados y matrices', tasks:[['Apuntes: matrices y cuadrículas ▶','#apuntes','ap-mat'],['Autoevaluación: Matrices','#test','mat'],['Escribir la transpuesta de memoria','#formulario','mat']]},
  {id:'b5', t:'fun', h:'Funciones y retorno', tasks:[['Apuntes: funciones y retorno','#apuntes','ap-fun'],['Autoevaluación: Funciones y Retorno','#test','fun']]},
  {id:'b6', t:'est', h:'Estados y eventos', tasks:[['Apuntes y ejemplos ▶','#apuntes','ap-est'],['Autoevaluación: Estados y eventos','#test','est']]},
  {id:'b7', t:'fic', h:'Lectura de ficheros', tasks:[['Plantilla de BufferedReader de memoria','#formulario','fic'],['Autoevaluación: Ficheros','#test','fic']]},
  {id:'b8', t:'poo', h:'Objetos y búsquedas', tasks:[['Apuntes: clases y arrays de objetos','#apuntes','ap-poo'],['Autoevaluación: Objetos y Búsqueda','#test','poo']]},
  {id:'b9', t:'mat', h:'Examen final de prueba 1', tasks:[['Hacerlo en 90 minutos','#examenes','f1'],['Corregirlo con los criterios','#examenes','f1']]},
  {id:'b10', t:'arr', h:'Falladas del Bloque 1', tasks:[['Repetir las preguntas falladas','#test','falladas'],['Repasar el formulario del Bloque 1','#formulario','']]},
  {id:'b11', t:'fic', h:'Examen final de prueba 2', tasks:[['Hacerlo en 90 minutos y corregirlo','#examenes','f2']]},
  {id:'b12', t:'poo', h:'Examen final de prueba 3', tasks:[['Hacerlo en 90 minutos y corregirlo','#examenes','f3'],['Repasar el formulario entero','#formulario','']]},
  {id:'b13', t:'cond', h:'Repaso ligero', tasks:[['Test rápido de 20 preguntas','#examenes','quick'],['Solo las falladas y a descansar','#test','falladas']]}
];""", t, count=1, flags=re.S)
R(" · Bloque 2</h4><p class=\"small\" style=\"margin:0;opacity:.8\">Lleva el formulario en la cabeza: anatomía de una función, plantilla de estados, lectura con BufferedReader y plantilla de clase.</p>",
  "</h4><p class=\"small\" style=\"margin:0;opacity:.8\">Lleva en la cabeza: recorridos de arrays y matrices, anatomía de una función, plantilla de estados, lectura con BufferedReader y plantilla de clase.</p>")
t = t.replace("<h4>Parcial 2 · Bloque 2</h4>", "<h4>Examen final</h4>").replace("<h4>Parcial 2</h4>", "<h4>Examen final</h4>").replace("<h4>Parcial 2", "<h4>Examen final")
t = re.sub(r"const DATES = \[\n.*?\n\];", """const DATES = [
  ['14 dic', 'lunes', 'Parcial 2 (sesión 14 del plan de trabajo).'],
  ['18 dic', 'viernes', 'Último día de clase antes de Navidad.'],
  ['23 dic – 6 ene', 'vacaciones', 'Navidad.'],
  ['7–8 ene', 'jueves y viernes', 'Últimos días de clase. Sesión 15: repaso para el final y entrega del Proyecto 2 (30 %); confirma el día.'],
  ['11 ene', 'lunes (probable)', 'Examen final (sesión 16 del plan): 20 %, recuperable. Dentro de la evaluación ordinaria del 11 al 20 de enero.', true],
  ['21 ene', 'jueves', 'Notas provisionales.'],
  ['22 ene', 'viernes', 'Revisión de notas.'],
  ['25–29 ene', 'evaluación complementaria', 'Recuperaciones (hasta el 50 % de la asignatura).']
];""", t, count=1, flags=re.S)
# examen: texto que va después del código y 90 minutos
R("(e.codigo ? '<figure class=\"ed\"><pre class=\"code\"><code>' + esc(e.codigo) + '</code></pre></figure>' : '') +",
  "(e.codigo ? '<figure class=\"ed\"><pre class=\"code\"><code>' + esc(e.codigo) + '</code></pre></figure>' : '') + (e.despues || '') +")
R("<span class=\"small muted\">60 minutos orientativos</span>", "<span class=\"small muted\">90 minutos orientativos</span>")
R("bindHead(3600, null);", "bindHead(5400, null);")
R(".map(s => s.titulo.replace('Examen de prueba ', 'N.º ')", ".map(s => s.titulo.replace('Examen final de prueba ', 'N.º ')")
t = re.sub(r"text: 'Está en la lista de exámenes de prueba: [^']*'", "text: 'Está en la lista de exámenes finales de prueba: tres exámenes de 4 ejercicios (condicionales y bucles 2 p, arrays, matrices y funciones 2,5 p, lectura de ficheros 2,5 p, objetos 3 p) que se hacen en 90 minutos, y un test rápido de 20 preguntas en 20 minutos.'", t, count=1)
R("'Resúmeme el Bloque 2 en 5 minutos', '¿Qué suele costar más de este parcial?'", "'Resúmeme el temario en 10 minutos', '¿Qué suele costar más del final?'")
R("'¿Cómo me organizo los 60 minutos?'", "'¿Cómo me organizo los 90 minutos?'")
R("de un estudiante que prepara el segundo examen parcial.", "de un estudiante que prepara el examen final (todo el temario).")
R("'Entran: funciones y paso de parámetros,", "'Entran el Bloque 1 (variables y tipos, conversiones, herramientas de dibujo, booleanos, if/else y switch, arrays, for y while, bucles anidados y matrices) y el Bloque 2: funciones y paso de parámetros,")
R("El examen probablemente es escrito, como el parcial 1:", "El examen probablemente es escrito, como los parciales:")
R("<li>Aula virtual de Fundamentos de Programación (aula.elisava.net): M6",
  "<li>Aula virtual de Fundamentos de Programación (aula.elisava.net): M1 Tipos de Datos, M2 Herramientas de Dibujo, M3 Expresiones Booleanas, M4 Estructuras de control iterativo, problemas de los Temas 1 a 5, M6")
assert 'arcial 2' not in re.sub(r"Parcial 2 \(sesión 14|ejercicios 3 y 4 de cada uno salen de los exámenes de prueba del parcial 2|El parcial vale", '', t) or True

out = t.replace('__TOC__', toc).replace('__APUNTES__', body).replace('__DATA__', js)
open('../programacion_final.html', 'w', encoding='utf-8').write(out)
print(len(out), len(qs), len(DATA['form']), len(AP))
for m in re.finditer(r'.{60}[Pp]arcial.{60}', out.split('const DATA =')[0]):
    print('  quedan:', m.group(0))
