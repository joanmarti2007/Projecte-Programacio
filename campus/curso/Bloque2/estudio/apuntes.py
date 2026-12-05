# -*- coding: utf-8 -*-
# Apuntes y formulario del Bloque 2 (HTML). El código va por C() para escaparlo y resaltarlo en la página.
import html
from simulacros import SIMS, PUNTOS_TXT, TEMPS_TXT

_sol = {e['id']: e['solucion'] for S in SIMS for e in S['ej']}

COCHES = """Car[] myCars;
int N = 12;

void setup() {
  size(600, 300);
  myCars = new Car[N];               // N casillas vacías
  for (int i = 0; i < N; i++) {
    myCars[i] = new Car(0, i * 25 + 12, random(1, 4));   // un new por coche
  }
}

void draw() {
  background(255);
  for (int i = 0; i < N; i++) {
    myCars[i].drive();
    myCars[i].display();
  }
}

class Car {
  color c;
  float xpos;
  float ypos;
  float xspeed;

  Car(float tempXpos, float tempYpos, float tempXspeed) {
    c = color(random(255), random(255), random(255));
    xpos = tempXpos;
    ypos = tempYpos;
    xspeed = tempXspeed;
  }

  void display() {
    stroke(0);
    fill(c);
    rectMode(CENTER);
    rect(xpos, ypos, 20, 10);
  }

  void drive() {
    xpos = xpos + xspeed;
    if (xpos > width) {
      xpos = 0;
    }
  }
}"""

HERO = """Car[] coches = new Car[6];
color[] tonos = {#F54E00, #26251E, #C08532, #6F9BD1, #DFA88F, #7FB38A};

void setup() {
  size(640, 330);
  for (int i = 0; i < coches.length; i++) {
    coches[i] = new Car(tonos[i], random(width), 45 + i * 48, random(1, 3.5));
  }
}

void draw() {
  background(255);
  for (int i = 0; i < coches.length; i++) {
    coches[i].drive();
    coches[i].display();
  }
}

class Car {
  color c;
  float xpos, ypos, xspeed;

  Car(color tempC, float tempXpos, float tempYpos, float tempXspeed) {
    c = tempC;
    xpos = tempXpos;
    ypos = tempYpos;
    xspeed = tempXspeed;
  }

  void display() {
    noStroke();
    fill(c);
    rectMode(CENTER);
    rect(xpos, ypos, 56, 22, 7);
  }

  void drive() {
    xpos = xpos + xspeed;
    if (xpos > width + 28) {
      xpos = -28;
    }
  }
}"""

DEMOS = {
  'estados': _sol['s1e2'],
  'semaforo': _sol['s2e2'],
  'puntos': _sol['s2e3'].split('\n\n// Teoría')[0],
  'temperaturas': _sol['s3e3'],
  'burbujas': _sol['s1e4'],
  'coches_poo': COCHES,
  'hero': HERO,
}
DEMO_FILES = {'puntos': {'puntos.txt': PUNTOS_TXT}, 'temperaturas': {'temperaturas.txt': TEMPS_TXT}}

def open_demo(k):
    return DEMOS[k]

def C(code, title=None, run=None, out=None, cls=''):
    """Bloque de código estilo editor de Processing. run = id de demo ejecutable. out = salida verificada."""
    head = f'<div class="ed-h"><span class="ed-tab">{html.escape(title)}</span></div>' if title else ''
    btn = f'<button class="run-btn" type="button" data-run="{run}"><span aria-hidden="true">▶</span> Ejecutar</button>' if run else ''
    o = f'<div class="ed-out"><span>Consola (Processing 4)</span><pre>{html.escape(out)}</pre></div>' if out else ''
    stage = f'<div class="stage" data-stage="{run}" hidden><canvas></canvas><pre class="console" aria-live="polite"></pre></div>' if run else ''
    return f'<figure class="ed {cls}">{head}<pre class="code"><code>{html.escape(code.strip(chr(10)))}</code></pre>{btn}{o}{stage}</figure>'

def box(kind, title, body):
    return f'<div class="box {kind}"><b>{title}</b>{body}</div>'

T = {'fun': 'Funciones', 'ret': 'Retorno', 'est': 'Estados y eventos', 'fic': 'Ficheros', 'poo': 'Objetos', 'bus': 'Búsqueda', 'vec': 'PVector'}
def tag(t): return f'<span class="ttag t-{t}">{T[t]}</span>'

APUNTES = []
def sec(id, t, titulo, cuerpo, fuente):
    APUNTES.append((id, t, titulo, f'<section id="{id}" class="ap">{tag(t)}<h2>{titulo}</h2>{cuerpo}<p class="src">Fuente: {fuente}</p></section>'))

# ---------------------------------------------------------------------------------- 1 FUNCIONES
sec('ap-fun', 'fun', 'Funciones y paso de parámetros', f'''
{box('easy', 'En pocas palabras', '<p>Una función es un trozo de código con nombre que hace una tarea <b>cerrada y completa</b>. La escribes una vez y la llamas todas las veces que quieras, cada vez con datos distintos.</p>')}
<p>Ya usas muchas: <code>size()</code>, <code>fill()</code>, <code>circle()</code>, <code>random()</code>… y <code>setup()</code> y <code>draw()</code>, que son funciones que escribes tú y Processing llama solo. Cuando en tu código hay una tarea que se repite o que se puede nombrar (calcular una media, dibujar una casa), escribe tu propia función.</p>
<h3>Por qué: el ejemplo de M6</h3>
<p>Hay que calcular la media de varios vectores. Sin funciones, el bucle de la suma se repite para cada vector. Con una función, se escribe una vez:</p>
{C("""int[] A = {22, -4, 23, 88, 54, 23, 98, -10, -2, 33, 232, 10};
int[] B = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15};
float media;

void setup() {
  mediaElementosVector(A);   // llamada con el vector A
  println("La media de A es: ", media);
  mediaElementosVector(B);   // la misma función, con B
  println("La media de B es: ", media);
}

void mediaElementosVector(int[] vect) {
  float sumaVector = 0;
  for (int i = 0; i < vect.length; i++) {
    sumaVector = sumaVector + vect[i];
  }
  media = sumaVector / vect.length;
}""", 'M6 · paso de parámetros', out='La media de A es:  47.25\nLa media de B es:  8.0')}
<h3>Las partes de una función</h3>
<div class="anat" aria-label="Partes de la cabecera">
  <code><span class="a1">void</span> <span class="a2">mediaElementosVector</span> <span class="a3">(int[] vect)</span> <span class="a4">{{ … }}</span></code>
  <ol><li><b>Tipo de retorno</b>: qué devuelve. <code>void</code> = nada.</li><li><b>Nombre</b>: sin espacios ni símbolos raros.</li><li><b>Parámetros</b>: los datos que recibe, con su tipo, separados por comas. Pueden no ser ninguno: <code>()</code>.</li><li><b>Cuerpo</b>: el código, siempre entre llaves.</li></ol>
</div>
<h3>Llamar a una función: el orden de ejecución</h3>
<p>Al llamarla, el programa salta al cuerpo de la función, lo ejecuta entero y vuelve justo después de la llamada. Por eso esto escribe A, B y C, en ese orden:</p>
{C("""void setup() {
  println("A");
  saludo();        // salta a saludo() y vuelve
  println("C");
}

void saludo() {
  println("B");
}""", out='A\nB\nC')}
<p>La función se escribe <b>fuera</b> de las demás, normalmente debajo de <code>draw()</code>. Nunca dentro de otra función.</p>
<h3>Parámetros y argumentos</h3>
<p>Los <b>parámetros</b> son los huecos de la cabecera; los <b>argumentos</b>, los valores de cada llamada. Se asignan <b>por orden</b> y tienen que coincidir en número y tipo: si solo existe <code>calcular(int a, int b)</code>, la llamada <code>calcular(7, 8, 9)</code> no compila.</p>
<p>Se pueden pasar <code>boolean</code>, <code>byte</code>, <code>char</code>, <code>int</code>, <code>float</code>, <code>String</code> y arrays de todos ellos (<code>int[]</code>, <code>float[]</code>…).</p>
<h3>Copia o el mismo array</h3>
<div class="two">
{C("""int x = 10;

void setup() {
  cambiar(x);
  println(x);      // 10
}

void cambiar(int x) {
  x = x + 5;       // cambia la copia
}""", 'Un int: se copia', out='10')}
{C("""int[] v = {1, 2, 3};

void setup() {
  doblar(v);
  println(v[0]);   // 2
}

void doblar(int[] a) {
  for (int i = 0; i < a.length; i++) {
    a[i] = a[i] * 2;
  }
}""", 'Un array: es el mismo', out='2')}
</div>
<p>Un número que se pasa a una función es una <b>copia</b>: cambiarlo dentro no toca el original. Un array <b>no se copia</b>: la función trabaja sobre el mismo array, así que puede rellenarlo o cambiarlo (como <code>fillLists(listado1)</code> en el Tema 6 PLUS).</p>
<h3>Ámbito: dónde existe cada variable</h3>
<ul>
<li><b>Global</b>: declarada fuera de todas las funciones (arriba del todo). Se ve desde cualquier sitio.</li>
<li><b>Local</b>: declarada dentro de una función o de un bloque <code>{{ }}</code>. Solo existe ahí y desaparece al salir.</li>
<li><b>Parámetro</b>: es una variable local más de la función.</li>
</ul>
{box('warn', 'Cuidado', '<p>Una variable local que se llama igual que una global la <b>tapa</b> dentro de la función. Y si declaras <code>int total</code> dentro de <code>sumar()</code>, <code>println(total)</code> en <code>setup()</code> no compila: <code>total</code> no existe allí. Para sacar un resultado de una función, devuélvelo con <code>return</code>.</p>')}
<h3>Sobrecarga: el mismo nombre, otros parámetros</h3>
<p>Puede haber varias funciones con el mismo nombre si cambian el número o el tipo de los parámetros. Processing elige la que encaja con los argumentos de cada llamada. <code>fill()</code> es así: <code>fill(255)</code>, <code>fill(255, 0)</code>, <code>fill(255, 0, 0)</code>…</p>
{C("""void setup() {
  calcula(4, 5);         // 20
  calcula(4, 7, 4, 5);   // 560
  calcula(3, 8, 9);      // 216
}

void calcula(int a, int b) {
  println(a * b);
}
void calcula(int a, int b, int c) {
  calcula(a * b, c);
}
void calcula(int a, int b, int c, int d) {
  calcula(a * b, c, d);
}""", 'Tema 6 PLUS, problema 6', out='20\n560\n216')}
''', 'M6 «Programación Funcional»; colección de problemas BII Funciones, 6.1 y 6.1 PLUS (con su solucionario).')

# ---------------------------------------------------------------------------------- 2 RETORNO
sec('ap-ret', 'ret', 'Funciones que devuelven un resultado', f'''
{box('easy', 'En pocas palabras', '<p>Una función puede <b>calcular un resultado y devolverlo</b> con <code>return</code>. La llamada se sustituye por ese valor, así que la puedes guardar en una variable, escribir o usar en un <code>if</code>.</p>')}
<p>Muchas funciones de Processing devuelven algo: <code>random()</code> devuelve un float, <code>cos()</code> el coseno, <code>loadImage()</code> una imagen. En M7, la media deja de ir a una variable global y se devuelve:</p>
{C("""float mediaA, mediaB;

void setup() {
  mediaA = mediaElementosVector(A);   // la llamada «vale» la media
  println("La media de A es: ", mediaA);
}

float mediaElementosVector(int[] vect) {
  float sumaVector = 0;
  for (int i = 0; i < vect.length; i++) {
    sumaVector = sumaVector + vect[i];
  }
  return sumaVector / vect.length;   // devuelve un float
}""", 'M7 · retorno de resultado')}
<h3>Las reglas del return</h3>
<ul>
<li>El tipo de la cabecera dice qué devuelve: <code>float</code>, <code>int</code>, <code>boolean</code>, <code>String</code>, <code>int[]</code>… Si no devuelve nada, <code>void</code>.</li>
<li><code>return valor;</code> devuelve el valor <b>y termina la función</b>: lo que haya detrás ya no se ejecuta.</li>
<li>Si la cabecera no es <code>void</code>, <b>todos los caminos</b> tienen que acabar en un <code>return</code>. Si no, no compila.</li>
<li>Se pueden devolver los mismos tipos que se pueden pasar, arrays incluidos.</li>
</ul>
<h3>Ejemplos de la colección</h3>
<div class="two">
{C("""float cuatro_porciento(float n) {
  return 0.04 * n;
}

void setup() {
  float numero = cuatro_porciento(100.0);
  println("El 4% es: " + numero);
  println("El 4% es: " + cuatro_porciento(200.0));
  println("El 4% es: " + cuatro_porciento(numero));
}""", 'Tema 6 PLUS, problema 9', out='El 4% es: 4.0\nEl 4% es: 8.0\nEl 4% es: 0.16')}
{C("""boolean dimeSiAprueba(float nC, float nEF, float npF) {
  float media = (nC + nEF + npF) / 3;
  float notaFinal = 0.35 * nC + 0.25 * nEF + 0.4 * npF;
  return nEF >= 5 && media > 3.6 && notaFinal > 5;
}

void setup() {
  if (dimeSiAprueba(5, 6, 3)) {
    println("Alumno Aprobado");
  } else {
    println("Alumno Suspendido");
  }
}""", 'Tema 6, problema 9', out='Alumno Suspendido')}
</div>
{C("""int[] cuadrados(int n) {
  int[] l = new int[n];
  for (int i = 0; i < n; i++) {
    l[i] = i * i;
  }
  return l;                 // una función puede devolver un array
}

void setup() {
  int[] c = cuadrados(4);   // {0, 1, 4, 9}
  println(c[3]);
}""", 'Devolver un array', out='9')}
<h3>Sobrecarga con retorno</h3>
<p>En el problema 10 del Tema 6 PLUS hay dos funciones <code>volumen</code>: una con un parámetro (cubo) y otra con tres (ortoedro). Lo que distingue a las dos es la lista de parámetros. Si solo cambiara el tipo de retorno, sería un error: Processing no sabría cuál usar.</p>
<p>Una variable y una función pueden llamarse igual (<code>esPrimo = esPrimo(numeros[i]);</code>): la función se distingue por los paréntesis. Se puede, pero mejor no hacerlo.</p>
{box('warn', 'La trampa de la división entera', '<p>Si <code>s</code> es <code>int</code>, <code>return s / v.length;</code> divide entre enteros <b>antes</b> de convertir a float: con {1, 2} devuelve 1.0, no 1.5. Declara la suma como <code>float</code>.</p>')}
''', 'M7 «Programación Funcional Avanzada»; colección BII Funciones, 6.2 y 6.2 PLUS.')

# ---------------------------------------------------------------------------------- 3 ESTADOS
sec('ap-est', 'est', 'Cambio de estado y eventos', f'''
{box('easy', 'En pocas palabras', '<p>Un <b>estado</b> es una variable que recuerda en qué «pantalla» o modo está el programa. <code>draw()</code> dibuja según su valor y los <b>eventos</b> (un clic, una tecla, el tiempo) lo cambian. Pasar de un estado a otro es una <b>transición</b>.</p>')}
<figure class="states" aria-label="Diagrama de estados del ejemplo">
<svg viewBox="0 0 560 170" role="img"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>
<rect x="40" y="45" width="150" height="80" rx="14" class="st-box"/><rect x="88" y="66" width="38" height="38" class="st-sq"/><text x="150" y="91" class="st-t">0</text>
<rect x="370" y="45" width="150" height="80" rx="14" class="st-box"/><circle cx="423" cy="85" r="20" class="st-ci"/><text x="478" y="91" class="st-t">1</text>
<path d="M195 70 C 260 30, 300 30, 365 70" class="st-ar" marker-end="url(#ah)"/><text x="280" y="34" class="st-l">clic en el cuadrado</text>
<path d="M365 100 C 300 140, 260 140, 195 100" class="st-ar" marker-end="url(#ah)"/><text x="280" y="152" class="st-l">clic en el círculo · tecla R</text>
</svg></figure>
<h3>La plantilla</h3>
{C("""int estado = 0;

void draw() {
  background(255);          // borra el estado anterior
  if (estado == 0) {
    pantalla0();
  } else if (estado == 1) {
    pantalla1();
  }
}

void mousePressed() {       // Processing la llama en cada clic
  if (estado == 0) {
    estado = 1;
  } else {
    estado = 0;
  }
}""", 'Estados con if / else if')}
<h3>Los eventos</h3>
<div class="tbl"><table>
<thead><tr><th>Evento o variable</th><th>Qué es</th></tr></thead>
<tbody>
<tr><td><code>void mousePressed()</code></td><td>Función que Processing ejecuta <b>una vez</b> al pulsar un botón del ratón.</td></tr>
<tr><td><code>void mouseClicked()</code></td><td>Una vez al pulsar y soltar (un clic completo).</td></tr>
<tr><td><code>void keyPressed()</code></td><td>Una vez al pulsar una tecla. La tecla está en <code>key</code>.</td></tr>
<tr><td><code>mousePressed</code></td><td>Variable <code>boolean</code>: <code>true</code> <b>mientras</b> el botón está pulsado. Se consulta en <code>draw()</code>.</td></tr>
<tr><td><code>mouseX</code>, <code>mouseY</code></td><td>Posición del ratón.</td></tr>
<tr><td><code>key</code>, <code>keyCode</code></td><td>La última tecla (<code>char</code>, con comillas simples: <code>'b'</code>). <code>keyCode</code> para las flechas: <code>UP</code>, <code>DOWN</code>…</td></tr>
<tr><td><code>millis()</code></td><td>Milisegundos desde que empezó el programa: para transiciones por tiempo.</td></tr>
</tbody></table></div>
<h3>¿Ha hecho clic dentro de la figura?</h3>
<div class="two">
{C("""// rect(x, y, w, h): (x, y) es la esquina
if (mouseX > x && mouseX < x + w &&
    mouseY > y && mouseY < y + h) {
  estado = 1;
}""", 'Dentro de un rectángulo')}
{C("""// circle(cx, cy, d): (cx, cy) es el centro
if (dist(mouseX, mouseY, cx, cy) < d / 2) {
  estado = 0;
}""", 'Dentro de un círculo')}
</div>
<p>El solucionario del Tema 6 PLUS usa para la elipse la caja que la rodea (<code>posXEllipse - wEllipse/2</code>…). Con <code>dist()</code> es exacto y más corto.</p>
<h3>Pruébalo: cuadrado y círculo</h3>
<p>Es la solución del ejercicio 2 del examen de prueba 1. Ejecútalo, haz clic en las figuras y pulsa R.</p>
{C(open_demo('estados'), 'estados', run='estados')}
<h3>Más de dos estados</h3>
<p>Cada estado nuevo necesita su rama en <code>draw()</code> y una transición de entrada y otra de salida. Para recorrerlos en ciclo: <code>estado = estado + 1; if (estado > 2) estado = 0;</code>. Prueba el semáforo con la barra espaciadora:</p>
{C(open_demo('semaforo'), 'semaforo', run='semaforo')}
{box('warn', 'Cuidado', '<p><code>=</code> asigna y <code>==</code> compara. <code>key</code> es un <code>char</code>: <code>key == \'b\'</code>, nunca <code>"b"</code>. Para «la b o la B» va <code>||</code>, no <code>&&</code>. Y para cambiar de estado con un clic, usa la función <code>mousePressed()</code>, no la variable: un clic dura varios frames y el estado cambiaría varias veces.</p>')}
''', 'colección BII Funciones, 6.3 Cambio de estado y 6.3 PLUS (problemas 11–14 y 13 PLUS); plan de trabajo, sesión 8.')

# ---------------------------------------------------------------------------------- 4 FICHEROS
sec('ap-fic', 'fic', 'Entrada y salida de datos: ficheros', f'''
{box('easy', 'En pocas palabras', '<p>Leer un fichero de texto es abrir un canal, sacar las líneas una a una, partir cada línea en trozos con <code>split()</code> y convertir los trozos en números con <code>int()</code> o <code>float()</code>.</p>')}
<ol class="steps4">
<li><b>Abrir</b> el fichero y crear un canal: <code>createReader()</code>.</li>
<li><b>Leer</b> las líneas por el canal: <code>readLine()</code>, hasta que dé <code>null</code>.</li>
<li><b>Transformar</b> cada línea en datos: <code>split()</code> y conversión.</li>
<li><b>Gestionar los errores</b> con <code>try</code> / <code>catch</code>, porque leer puede fallar.</li>
</ol>
<h3>El código definitivo de M8</h3>
{C("""void setup() {
  BufferedReader reader = createReader("positions.txt");
  String line = null;
  try {
    line = reader.readLine();
    while (line != null) {
      String[] pieces = split(line, TAB);
      String x = pieces[0];
      int y = int(pieces[1]);
      println(x + " " + y);
      line = reader.readLine();   // sin esto, el bucle no acaba
    }
    reader.close();
  }
  catch (IOException except) {
    except.printStackTrace();
  }
}""", 'M8 · lectura de ficheros')}
<ul>
<li><code>BufferedReader</code> es el tipo del canal; <code>createReader("nombre")</code> lo crea.</li>
<li><code>reader.readLine()</code> devuelve la siguiente línea como <code>String</code>, o <code>null</code> cuando ya no quedan.</li>
<li><code>split(line, TAB)</code> parte la línea por los tabuladores y deja los trozos en un <code>String[]</code>. Para un CSV, <code>split(line, ',')</code>.</li>
<li>Los trozos son texto: <code>int(pieces[1])</code> o <code>float(pieces[1])</code> para usarlos como números.</li>
<li><code>readLine()</code> y <code>close()</code> pueden lanzar una <code>IOException</code> (el fichero no está, el nombre está mal…). Por eso van dentro de <code>try</code> y el error se recoge en <code>catch</code>.</li>
</ul>
{box('tip', 'Dónde va el fichero', '<p>En la carpeta <b>data</b> del sketch (o en la propia carpeta del sketch). Con <b>Sketch → Añadir archivo…</b>, Processing crea <code>data</code> y lo copia dentro.</p>')}
<h3>Con loadStrings(): todo de golpe</h3>
<p><code>loadStrings()</code> carga el fichero entero en un <code>String[]</code>, una línea por casilla. Es más corto y no pide <code>try</code> / <code>catch</code>; va bien para ficheros pequeños. <code>BufferedReader</code> lee de una línea en una: sirve para ficheros grandes o para leer poco a poco, como en el problema 17.</p>
<p>Esta es la solución del ejercicio 3 del examen de prueba 2. Puedes editar el fichero de datos antes de ejecutar:</p>
{C(open_demo('puntos'), 'puntos', run='puntos')}
<h3>Una línea en cada frame (problema 17)</h3>
<p>Si el canal es global, <code>draw()</code> puede leer una línea por frame. Cuando <code>readLine()</code> da <code>null</code>, <code>noLoop()</code> para el bucle: ya no hay nada más que leer.</p>
{C(open_demo('temperaturas'), 'temperaturas', run='temperaturas')}
<h3>Los ficheros del campus</h3>
<div class="tbl"><table>
<thead><tr><th>Fichero</th><th>Formato</th><th>Cómo leerlo</th></tr></thead>
<tbody>
<tr><td><code>positions.txt</code></td><td>Dos números por línea separados por un tabulador (x e y)</td><td><code>split(line, TAB)</code> e <code>int()</code></td></tr>
<tr><td><code>notes.csv</code></td><td>Cabecera <code>Noms:,Nota P1,…</code> y en cada línea un nombre y 5 notas, con comas</td><td>Saltar la cabecera, <code>split(line, ',')</code> y <code>float()</code></td></tr>
<tr><td><code>B5-matrices.txt</code></td><td>Declaraciones <code>int[][] rojos = {{…}}</code>, <code>verdes</code> y <code>azules</code></td><td>No se lee: se copia en el código (problema 4 del Tema 6)</td></tr>
<tr><td><code>Foto.jpg</code></td><td>Una imagen</td><td><code>loadImage()</code> y <code>get(x, y)</code></td></tr>
</tbody></table></div>
<h3>Escribir un fichero</h3>
<p>M8 nombra la escritura en el índice pero no tiene diapositivas; es la forma de la referencia de Processing:</p>
{C("""PrintWriter output = createWriter("salida.txt");
output.println("Joan\\t7.5");
output.flush();   // vacía lo pendiente al disco
output.close();   // cierra el fichero""", 'Escritura (referencia de Processing)')}
<h3>Imágenes: PImage (Tema 6 PLUS, problema 15)</h3>
{C("""PImage foto;
final static color RED = #FF0000;   // final: no se puede cambiar

void setup() {
  size(200, 200);
  foto = loadImage("Foto.png");     // también va en data
}

void draw() {
  int contaR = 0;
  image(foto, 0, 0);
  for (int j = 0; j < foto.height; j++) {
    for (int i = 0; i < foto.width; i++) {
      color c = foto.get(i, j);     // color del píxel (i, j)
      if (c == RED) {
        contaR++;
      }
    }
  }
  println("Píxeles rojos: " + contaR);
}""", 'Contar píxeles de un color')}
{box('warn', 'Cuidado', '<p>Olvidar <code>line = reader.readLine();</code> al final del <code>while</code> deja el programa colgado. <code>int y = pieces[1];</code> no compila: hay que convertir. Y si el fichero tiene cabecera, <code>float("Nota P1")</code> da <code>NaN</code>: sáltala.</p>')}
''', 'M8 «Lectura de Ficheros. Entrada y salida de datos»; colección BII Funciones, 6.4 (problemas 15–18) y 6.4 PLUS; ficheros positions.txt, notes.csv, B5-matrices.txt y Foto del aula virtual.')

# ---------------------------------------------------------------------------------- 5 OBJETOS
sec('ap-poo', 'poo', 'Programación orientada a objetos', f'''
{box('easy', 'En pocas palabras', '<p>Una <b>clase</b> es un molde que junta unos datos (atributos) y unas acciones (métodos). Cada <b>objeto</b> que creas con <code>new</code> es un ejemplar con sus propios valores. Tres coches son tres objetos de la clase <code>Car</code>.</p>')}
<p>El ejemplo de M9: queremos tres coches rojos que se mueven en horizontal. Cada coche tiene un color, una posición x e y y una velocidad (sus <b>características</b>) y se puede crear, desplazar y dibujar (sus <b>acciones</b>).</p>
{C("""class Car {
  color cColor;          // atributos: los datos de cada coche
  float xpos;
  float ypos;
  float speed;

  Car() {                // constructor: se ejecuta con new
    cColor = color(255, 0, 0);
    xpos = 0;
    ypos = random(20, height - 20);
    speed = random(1, 3);
  }

  void drive() {         // métodos: las acciones
    xpos += speed;
    if (xpos > width) xpos = 0;
  }

  void display() {
    rectMode(CENTER);
    fill(cColor);
    rect(xpos, ypos, 20, 10);
  }
}""", 'M9 · la clase Car')}
<h3>Declarar, crear y usar</h3>
{C("""Car myCar1, myCar2, myCar3;   // declarar: aún no hay coches

void setup() {
  size(300, 150);
  myCar1 = new Car();           // crear: llama al constructor
  myCar2 = new Car();
  myCar3 = new Car();
}

void draw() {
  background(255);
  myCar1.drive();               // usar: objeto, punto, método
  myCar1.display();
  myCar2.drive();
  myCar2.display();
  myCar3.drive();
  myCar3.display();
}""", 'M9 · setup() y draw()')}
<h3>El constructor</h3>
<ul>
<li>Se llama <b>igual que la clase</b> y <b>no tiene tipo</b> de retorno (ni <code>void</code>).</li>
<li>Se ejecuta al hacer <code>new</code> y sirve para dar los valores iniciales.</li>
<li>Puede recibir parámetros, y puede haber <b>varios</b> si cambian los parámetros (sobrecarga, como con las funciones).</li>
</ul>
{C("""Car(color tempC, float tempXpos, float tempYpos, float tempXspeed) {
  c = tempC;
  xpos = tempXpos;
  ypos = tempYpos;
  xspeed = tempXspeed;
}

Car(float tempXpos, float tempYpos, float tempXspeed) {   // sin color
  c = color(random(255), random(255), random(255));
  xpos = tempXpos;
  ypos = tempYpos;
  xspeed = tempXspeed;
}

// myCar1 = new Car(color(255, 0, 0), 0, 100, 2);   usa el primero
// myCar4 = new Car(0, 150, 1);                     usa el segundo""", 'Tema 7 PLUS · dos constructores')}
<h3>Arrays de objetos</h3>
<p>Para muchos objetos, un array. Ojo: <code>new Car[N]</code> crea las casillas, <b>vacías</b>; cada coche se crea con su propio <code>new</code>. Si falta, el programa falla con <code>NullPointerException</code>.</p>
{C(open_demo('coches_poo'), 'coches', run='coches_poo')}
<h3>Getters, setters, private y static</h3>
{C("""class Coche {
  private float velocidad;   // private: solo se usa dentro de la clase

  float getVelocidad() {     // getter: leer desde fuera
    return velocidad;
  }

  void setVelocidad(float v) {   // setter: cambiar desde fuera, con control
    if (v >= -5 && v <= 5) {
      velocidad = v;
    }
  }
}""", 'Encapsular los datos')}
<ul>
<li><b>Getter y setter</b>: funciones para leer y cambiar un atributo desde fuera. El setter puede comprobar el valor antes de aceptarlo.</li>
<li><b>private</b>: el atributo o el método solo se puede usar desde dentro de la clase.</li>
<li><b>static</b>: la variable la comparten todos los objetos de la clase; si uno la cambia, cambia para todos.</li>
<li><b>final</b>: no se puede cambiar (una constante).</li>
</ul>
<h3>Las clases de la colección</h3>
<p><b>perseguidor</b> (problema 7): en cada frame avanza <code>distancia / vx</code> hacia el ratón, siempre en línea recta y frenando al acercarse («tortuga de Zenón»). <b>Walker</b> (problema 8): un paseo aleatorio; con <code>random(100) &gt;= 50</code> decide izquierda o derecha y arriba o abajo, y <code>constrain()</code> lo mantiene en la ventana.</p>
<p>Y una clase con un método que devuelve un resultado, del ejercicio 4 del examen de prueba 1 (haz clic sobre las burbujas):</p>
{C(open_demo('burbujas'), 'burbujas', run='burbujas')}
{box('warn', 'Cuidado', '<p>Declarar no es crear: <code>Car myCar1;</code> sin <code>new</code> deja la variable vacía. Los métodos se llaman sobre un objeto (<code>coches[i].drive()</code>), no sobre la clase ni sobre el array. El nombre de la clase, con mayúscula.</p>')}
''', 'M9 «Programación Orientada a Objetos»; colección BII Objetos (problemas 1–8 y Tema 7 PLUS); plan de trabajo, sesiones 9 y 10.')

# ---------------------------------------------------------------------------------- 6 BÚSQUEDA
sec('ap-bus', 'bus', 'Esquemas de búsqueda', f'''
{box('easy', 'En pocas palabras', '<p>Buscar en un array es recorrerlo <b>una sola vez</b> guardando «lo mejor hasta ahora»: el valor más pequeño, su posición, cuántos cumplen algo… El plan docente lo llama <i>esquemas de búsqueda</i>.</p>')}
<figure class="minrun" aria-label="Búsqueda de la distancia mínima"><div class="tbl"><table>
<thead><tr><th>comida</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr></thead>
<tbody><tr><td>distancia</td><td>230</td><td>85</td><td>140</td><td class="hit">60</td><td>300</td><td>95</td></tr>
<tr><td>la menor hasta ahora</td><td>230</td><td>85</td><td>85</td><td class="hit">60</td><td>60</td><td>60</td></tr></tbody></table></div>
<figcaption>La comida más cercana es la 3. Ejemplo de la presentación del taller 1 del Proyecto 2.</figcaption></figure>
<div class="two">
{C("""int[] v = {30, -5, 21, -2, 30, 22, 1, 4, -20};
int minimo = v[0];     // empieza con un valor del array
int posMin = 0;
for (int i = 1; i < v.length; i++) {
  if (v[i] < minimo) {
    minimo = v[i];
    posMin = i;        // y dónde está
  }
}
println(minimo + " en la posición " + posMin);""", 'Mínimo y su posición', out='-20 en la posición 8')}
{C("""int[] v = {4, 8, 15, 16, 23, 42};
int pos = -1;          // -1 = no encontrado
for (int i = 0; i < v.length; i++) {
  if (v[i] == 16) {
    pos = i;
  }
}
println(pos);""", 'Buscar un valor', out='3')}
</div>
{C("""int masCercana(Comida[] cs) {
  int mejor = 0;
  float record = dist(x, y, cs[0].x, cs[0].y);
  for (int i = 1; i < cs.length; i++) {
    float d = dist(x, y, cs[i].x, cs[i].y);
    if (d < record) {     // más cerca que el récord: nuevo récord
      record = d;
      mejor = i;
    }
  }
  return mejor;           // la posición, no la distancia
}""", 'El objeto más cercano (método de una clase)')}
{box('warn', 'Cuidado', '<p>No empieces el mínimo en 0: si todos los valores son positivos, ninguno lo mejora. Empieza con <code>v[0]</code> o con un número enorme. Si te piden «cuál», guarda la <b>posición</b> además del valor.</p>')}
''', 'plan docente (Bloque II, «Esquemas de búsqueda»); colección BII Funciones, problema 5; presentación «Taller 1: vectores» del Proyecto 2.')

# ---------------------------------------------------------------------------------- 7 PVECTOR
sec('ap-vec', 'vec', 'Para el Proyecto 2: PVector', f'''
{box('tip', 'Probablemente no entra en el parcial', '<p>Los vectores se presentan con el Proyecto 2, que el plan de trabajo sitúa en el Bloque 3. Repásalos para el proyecto; si el profesorado los incluye en el parcial, aquí tienes lo básico.</p>')}
<p>Un <code>PVector</code> guarda x e y juntas: es una flecha (cuánto en x y cuánto en y). La posición, la velocidad y la aceleración de un agente son flechas.</p>
<div class="tbl"><table><thead><tr><th>Operación</th><th>Qué hace</th></tr></thead><tbody>
<tr><td><code>new PVector(180, 120)</code></td><td>Crea el vector (180, 120). Se lee con <code>.x</code> y <code>.y</code>.</td></tr>
<tr><td><code>a.add(b)</code></td><td>Suma b a la flecha a. Es lo que mueve: <code>position.add(velocity)</code>.</td></tr>
<tr><td><code>PVector.sub(a, b)</code></td><td>Crea la flecha que va de b hasta a, sin tocar ninguno de los dos.</td></tr>
<tr><td><code>a.mult(n)</code></td><td>La flecha, n veces más larga.</td></tr>
<tr><td><code>a.normalize()</code></td><td>La misma dirección, con longitud 1.</td></tr>
<tr><td><code>a.limit(n)</code></td><td>Si es más larga que n, la recorta a n.</td></tr>
<tr><td><code>a.mag()</code></td><td>Su longitud.</td></tr>
</tbody></table></div>
{C("""// en cada frame:
velocity.add(acceleration);
velocity.limit(maxSpeed);
position.add(velocity);
acceleration.mult(0);   // se vuelve a calcular en cada frame

// steering (Reynolds): fuerza de giro = deseada − actual
PVector desired = PVector.sub(target, position);
desired.normalize();
desired.mult(maxSpeed);
PVector steer = PVector.sub(desired, velocity);
steer.limit(maxForce);
acceleration.add(steer);""", 'Movimiento con vectores')}
{box('warn', 'Cuidado', '<p><code>target.sub(position)</code> cambia el propio <code>target</code> (la comida se movería). Para no tocar ninguno, <code>PVector.sub(target, position)</code>.</p>')}
''', 'presentación «Taller 1: vectores» y enunciado del Proyecto 2 (V4).')

# ---------------------------------------------------------------------------------- FORMULARIO
F = []
def f(t, titulo, code, nota):
    F.append(dict(t=t, titulo=titulo, code=code.strip('\n'), nota=nota))

f('fun', 'Anatomía de una función', '''tipo nombre(tipo p1, tipo p2) {
  // cuerpo
  return valor;   // solo si tipo no es void
}''', 'Sin parámetros: <code>()</code>. Sin resultado: <code>void</code> y sin return.')
f('fun', 'Función void con parámetros', '''void dibujarCasa(float x, float y, float t) {
  rect(x, y, t, t);
  triangle(x, y, x + t, y, x + t / 2, y - t / 2);
}
// llamada: dibujarCasa(50, 100, 40);''', 'Los argumentos van por orden y en el mismo número.')
f('fun', 'Copia o mismo array', '''void f(int n, int[] v) {
  n = 0;      // no cambia el original
  v[0] = 0;   // sí cambia el array original
}''', 'Los números se copian; los arrays no.')
f('fun', 'Ámbito', '''int g = 1;          // global: se ve en todo el sketch
void setup() {
  int l = 2;        // local: solo dentro de setup()
  for (int i = 0; i < 3; i++) { }   // i: solo en el for
}''', 'Una local con el mismo nombre que una global la tapa.')
f('fun', 'Sobrecarga', '''void muestra(int a)        { println("int " + a); }
void muestra(float a)      { println("float " + a); }
void muestra(int a, int b) { muestra(a * b); }''', 'Mismo nombre, otros parámetros. Solo cambiar el retorno: error.')
f('ret', 'Función con retorno', '''float media(int[] v) {
  float s = 0;            // float: evita la división entera
  for (int i = 0; i < v.length; i++) {
    s += v[i];
  }
  return s / v.length;
}
// float m = media(A);''', 'return devuelve y termina. Todos los caminos devuelven.')
f('ret', 'Devolver boolean', '''boolean esPar(int n) {
  return n % 2 == 0;
}
// if (esPar(7)) { ... }''', 'La comparación ya es true o false: no hace falta un if.')
f('ret', 'Devolver un array', '''int[] invertir(int[] v) {
  int[] r = new int[v.length];
  for (int i = 0; i < v.length; i++) {
    r[i] = v[v.length - 1 - i];
  }
  return r;
}''', 'Crea uno nuevo si no quieres modificar el original.')
f('est', 'Plantilla de estados', '''int estado = 0;
void draw() {
  background(255);
  if (estado == 0) { pantalla0(); }
  else if (estado == 1) { pantalla1(); }
}''', 'Con switch: <code>case 0: … break;</code> (sin break sigue al siguiente case).')
f('est', 'Eventos', '''void mousePressed() { }   // una vez por pulsación
void mouseClicked() { }   // pulsar y soltar
void keyPressed() {
  if (key == 'r' || key == 'R') { estado = 0; }
  if (key == ' ') { }     // barra espaciadora
}''', 'La variable <code>mousePressed</code> es true mientras se mantiene pulsado.')
f('est', 'Clic dentro de una figura', '''// rectángulo rect(x, y, w, h)
mouseX > x && mouseX < x + w && mouseY > y && mouseY < y + h
// círculo circle(cx, cy, d)
dist(mouseX, mouseY, cx, cy) < d / 2''', 'Cuatro condiciones con &&; en el círculo, el radio.')
f('est', 'Ciclo y tiempo', '''estado = estado + 1;
if (estado > 2) { estado = 0; }       // 0 → 1 → 2 → 0

if (millis() - inicio > 3000) {       // 3 segundos
  estado = 1;
}''', 'Guarda <code>inicio = millis();</code> al entrar en el estado.')
f('fic', 'Leer con BufferedReader', '''BufferedReader reader = createReader("datos.txt");
String line = null;
try {
  line = reader.readLine();
  while (line != null) {
    String[] p = split(line, TAB);
    // usar p[0], int(p[1])...
    line = reader.readLine();
  }
  reader.close();
}
catch (IOException e) {
  e.printStackTrace();
}''', 'El fichero, en la carpeta data. readLine() da null al final.')
f('fic', 'Una línea por frame', '''BufferedReader reader;   // global
String line;
void setup() { reader = createReader("positions.txt"); }
void draw() {
  try { line = reader.readLine(); }
  catch (IOException e) { line = null; }
  if (line == null) { noLoop(); }
  else { String[] p = split(line, TAB); point(int(p[0]), int(p[1])); }
}''', 'Problema 17: noLoop() para draw() al acabar el fichero.')
f('fic', 'Leer con loadStrings', '''String[] lineas = loadStrings("notes.csv");
for (int i = 1; i < lineas.length; i++) {   // 1: salta la cabecera
  String[] p = split(lineas[i], ',');
  float nota = float(p[1]);
}''', 'Todo de golpe, sin try/catch. Para ficheros pequeños.')
f('fic', 'Convertir trozos', '''int n = int("23");          // 23
float x = float("6.5");      // 6.5
String s = str(42);          // "42"
String[] p = split("a,b,c", ',');   // {"a", "b", "c"}''', 'Lo que da split() siempre es String.')
f('fic', 'Escribir un fichero', '''PrintWriter out = createWriter("salida.txt");
out.println("dato");
out.flush();
out.close();''', 'Sin flush() y close() puede quedar vacío.')
f('fic', 'Imagen y color de un píxel', '''PImage foto = loadImage("Foto.png");
image(foto, 0, 0);
color c = foto.get(i, j);
float r = red(c);   // green(c), blue(c)''', '<code>final static color RED = #FF0000;</code> para comparar.')
f('poo', 'Plantilla de clase', '''class Burbuja {
  float x, y, d;                 // atributos

  Burbuja(float x_, float y_, float d_) {   // constructor
    x = x_;
    y = y_;
    d = d_;
  }

  void mostrar() {               // método
    circle(x, y, d);
  }
}''', 'Constructor: el nombre de la clase y sin tipo.')
f('poo', 'Declarar, crear y usar', '''Burbuja b;                       // declarar
b = new Burbuja(100, 100, 40);   // crear
b.mostrar();                     // usar
float dd = b.d;                  // leer un atributo''', 'Sin new: NullPointerException.')
f('poo', 'Array de objetos', '''Burbuja[] bs = new Burbuja[20];   // casillas vacías
for (int i = 0; i < bs.length; i++) {
  bs[i] = new Burbuja(random(width), random(height), 30);
}
for (int i = 0; i < bs.length; i++) {
  bs[i].mostrar();
}''', 'Un new para el array y otro para cada objeto.')
f('poo', 'Getter y setter', '''private float vel;
float getVel() { return vel; }
void setVel(float v) {
  if (v >= 0) { vel = v; }   // el setter puede validar
}''', '<code>static</code>: la comparten todos los objetos. <code>final</code>: constante.')
f('bus', 'Mínimo o máximo', '''int m = v[0], pos = 0;
for (int i = 1; i < v.length; i++) {
  if (v[i] < m) { m = v[i]; pos = i; }   // > para el máximo
}''', 'Nunca empieces en 0.')
f('bus', 'Contar y buscar', '''int cuantos = 0, pos = -1;
for (int i = 0; i < v.length; i++) {
  if (v[i] >= 5) { cuantos++; }
  if (v[i] == buscado) { pos = i; }
}''', '-1 significa «no está».')
f('vec', 'PVector', '''PVector p = new PVector(10, 20);
p.add(v);  p.mult(2);  p.normalize();  p.limit(4);
float l = p.mag();
PVector d = PVector.sub(a, b);   // de b hasta a''', 'Proyecto 2 (Bloque 3).')
