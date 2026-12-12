# -*- coding: utf-8 -*-
# Bloque 1 (Introducción a la programación) para la página del examen final:
# apuntes, tarjetas del formulario y demos. Usa los mismos ayudantes que apuntes.py.
import apuntes as A
from apuntes import C, box

A.T.update({'var': 'Variables y tipos', 'dib': 'Dibujo', 'cond': 'Condicionales', 'arr': 'Arrays y bucles', 'mat': 'Bucles anidados y matrices'})

B1 = []
def sec(id, t, titulo, cuerpo, fuente):
    B1.append((id, t, titulo, f'<section id="{id}" class="ap">{A.tag(t)}<h2>{titulo}</h2>{cuerpo}<p class="src">Fuente: {fuente}</p></section>'))

# ------------------------------------------------------------------------------- VARIABLES
sec('ap-var', 'var', 'Variables, tipos y operaciones', f'''
{box('easy', 'En pocas palabras', '<p>Una variable es una caja con <b>nombre</b> y <b>tipo</b> donde la máquina guarda un valor para usarlo después. El tipo dice qué cabe dentro y qué operaciones se pueden hacer.</p>')}
<h3>Los tipos que entran</h3>
<table><thead><tr><th>Tipo</th><th>Guarda</th><th>Ejemplo</th></tr></thead><tbody>
<tr><td><code>int</code></td><td>enteros (de −2 147 483 648 a 2 147 483 647)</td><td><code>int edad = 19;</code></td></tr>
<tr><td><code>float</code></td><td>números con decimales</td><td><code>float nota = 7.5;</code></td></tr>
<tr><td><code>char</code></td><td>un solo carácter, con comillas simples</td><td><code>char letra = 'C';</code></td></tr>
<tr><td><code>boolean</code></td><td><code>true</code> o <code>false</code></td><td><code>boolean negativo = false;</code></td></tr>
<tr><td><code>String</code></td><td>texto, con comillas dobles (es un objeto: va en mayúscula)</td><td><code>String nombre = "Joan";</code></td></tr>
<tr><td><code>color</code></td><td>un color de Processing</td><td><code>color c = color(245, 78, 0);</code></td></tr>
</tbody></table>
<h3>Declarar e inicializar</h3>
<p><b>Declarar</b> es crear la caja (<code>int n;</code>). <b>Inicializar</b> es darle su primer valor (<code>n = 3;</code>). Se puede hacer todo en una línea: <code>int n = 3;</code>. Varias del mismo tipo: <code>int x = 0, y = 0;</code>.</p>
<p>Nombres: empiezan por letra, sin espacios ni acentos, distinguen mayúsculas (<code>total</code> y <code>Total</code> son dos variables) y no pueden ser palabras reservadas (<code>int</code>, <code>for</code>…).</p>
<h3>Operaciones y la trampa de la división</h3>
<p><code>+ - * /</code> y <code>%</code> (resto). Entre dos <code>int</code> la división es <b>entera</b>: se tira la parte decimal. Si uno de los dos es <code>float</code>, el resultado es <code>float</code>.</p>
{C("""int a = 7, b = 2;
println(a / b);       // división entera
println(a % b);       // resto
println(a / 2.0);     // un float: con decimales
float f = a / b;      // primero 7/2 = 3, después se guarda 3.0
println(f);""", 'División', out='3\n1\n3.5\n3.0')}
<h3>Conversión de tipos</h3>
<p>De <code>int</code> a <code>float</code> se pasa solo. Al revés hay que pedirlo con <code>int()</code>, que <b>corta</b> los decimales (no redondea). <code>int x = 3.7;</code> no compila.</p>
{C("""float temp = 36.9;
int t = int(temp);           // corta: 36
println(t);
println(round(temp));        // redondea: 37
println(int("42") + 1);      // texto a número
println("7" + 1);            // texto + número = texto
char c = 'A';
println(c + 1);              // char + int = int (código del carácter)
println((char) (c + 1));      // y de vuelta a char""", 'Conversiones', out='36\n37\n43\n71\n66\nB')}
{box('warn', 'Las que más caen', '<ul><li><code>println("a" + 1 + 2)</code> escribe <code>a12</code>, pero <code>println(1 + 2 + "a")</code> escribe <code>3a</code>: se evalúa de izquierda a derecha.</li><li>Un <code>float</code> siempre se escribe con decimal: <code>println(10.0)</code> → <code>10.0</code>.</li><li><code>=</code> asigna; <code>==</code> compara.</li><li><code>x++</code> suma 1; <code>x += 5</code> es <code>x = x + 5</code>.</li></ul>')}
''', 'M1 Tipos de Datos y problemas del Tema 1 Variables (aula virtual).')

# ------------------------------------------------------------------------------- DIBUJO
sec('ap-dib', 'dib', 'Herramientas de dibujo', f'''
{box('easy', 'En pocas palabras', '<p>El lienzo es una cuadrícula de píxeles con el <b>origen (0, 0) arriba a la izquierda</b>: la x crece hacia la derecha y la <b>y crece hacia abajo</b>. Primero se elige el estilo (color, borde) y después se dibuja la forma.</p>')}
<h3>Lienzo y color</h3>
<ul><li><code>size(ancho, alto)</code>: tamaño de la ventana. Después, <code>width</code> y <code>height</code> valen esas medidas.</li>
<li><code>background(...)</code>: pinta todo el fondo.</li>
<li><code>fill(...)</code> / <code>noFill()</code>: relleno de las formas que vienen <b>después</b>.</li>
<li><code>stroke(...)</code> / <code>noStroke()</code> / <code>strokeWeight(g)</code>: borde y su grosor.</li>
<li>Un valor = gris (0 negro, 255 blanco). Tres valores = RGB. Un cuarto valor = transparencia (alfa).</li></ul>
<h3>Formas</h3>
<table><thead><tr><th>Función</th><th>Qué son los números</th></tr></thead><tbody>
<tr><td><code>point(x, y)</code></td><td>un píxel</td></tr>
<tr><td><code>line(x1, y1, x2, y2)</code></td><td>los dos extremos</td></tr>
<tr><td><code>rect(x, y, w, h)</code></td><td>esquina <b>superior izquierda</b>, ancho y alto (con <code>rectMode(CENTER)</code>, el centro)</td></tr>
<tr><td><code>ellipse(x, y, w, h)</code></td><td><b>centro</b>, ancho y alto; <code>circle(x, y, d)</code> con el diámetro</td></tr>
<tr><td><code>triangle(x1, y1, x2, y2, x3, y3)</code></td><td>los tres vértices</td></tr>
<tr><td><code>beginShape(); vertex(x, y); … endShape(CLOSE);</code></td><td>un polígono cualquiera, vértice a vértice</td></tr>
</tbody></table>
{C("""size(400, 300);
background(247, 247, 244);
stroke(38, 37, 30);
strokeWeight(2);
fill(245, 78, 0);
rect(60, 140, 120, 100);                 // cuerpo: esquina arriba izquierda
fill(255);
triangle(60, 140, 180, 140, 120, 80);    // tejado
noStroke();
fill(111, 155, 209);
ellipse(300, 80, 70, 70);                // sol: centro
stroke(38, 37, 30);
line(0, 240, width, 240);                // suelo de lado a lado""", 'casa', run='casa')}
<h3>setup() y draw()</h3>
<p>Sin funciones, el sketch se ejecuta una vez (modo estático). Con <code>setup()</code> (una vez al empezar) y <code>draw()</code> (unas 60 veces por segundo) se anima: si <code>draw()</code> no empieza con <code>background()</code>, cada fotograma se pinta encima del anterior y queda el rastro.</p>
{box('warn', 'Cuidado', '<ul><li>El orden importa: <code>fill()</code> después de la forma no le afecta.</li><li><code>rect</code> se coloca por la esquina y <code>ellipse</code> por el centro.</li><li>Una y mayor está <b>más abajo</b>.</li></ul>')}
''', 'M2 Herramientas de Dibujo y Tema 2 Dibujar (aula virtual).')

# ------------------------------------------------------------------------------- CONDICIONALES
sec('ap-cond', 'cond', 'Booleanos y estructuras condicionales', f'''
{box('easy', 'En pocas palabras', '<p>Una expresión booleana vale <code>true</code> o <code>false</code>. <code>if</code> ejecuta un bloque solo si la expresión es cierta; <code>else</code>, cuando no lo es.</p>')}
<h3>Comparar y combinar</h3>
<p>Comparadores: <code>==  !=  &lt;  &lt;=  &gt;  &gt;=</code>. Operadores lógicos: <code>&amp;&amp;</code> (y: las dos ciertas), <code>||</code> (o: al menos una), <code>!</code> (no).</p>
<table><thead><tr><th>a</th><th>b</th><th>a &amp;&amp; b</th><th>a || b</th><th>!a</th></tr></thead><tbody>
<tr><td>true</td><td>true</td><td>true</td><td>true</td><td>false</td></tr>
<tr><td>true</td><td>false</td><td>false</td><td>true</td><td>false</td></tr>
<tr><td>false</td><td>true</td><td>false</td><td>true</td><td>true</td></tr>
<tr><td>false</td><td>false</td><td>false</td><td>false</td><td>true</td></tr>
</tbody></table>
<p>Ejemplo del Tema 3: aprueba si el final es al menos 5 <b>y</b> la media ponderada al menos 3,6:</p>
{C("""float nC = 4, nF = 5.5, nPF = 2;
float media = 0.35 * nC + 0.25 * nF + 0.40 * nPF;
boolean aprueba = nF >= 5 && media >= 3.6;
println(media);
println(aprueba);""", 'Tema 3 · notas', out='3.575\nfalse')}
<h3>if, else if, else</h3>
<p>En una cadena <code>if / else if / else</code> se comprueba de arriba abajo y se ejecuta <b>solo la primera</b> rama cierta. Por eso el orden de las condiciones importa:</p>
{C("""int x = 45;
if (x > 35) {
  println("Más grande que 35");
} else if (x > 60) {
  println("Más grande que 60");   // nunca llega: si x > 60, ya era > 35
} else {
  println("35 o menos");
}""", 'Tema 3 · el orden importa', out='Más grande que 35')}
<h3>switch</h3>
<p>Para comparar una variable (<code>int</code>, <code>char</code>, <code>String</code>) con valores concretos. Cada <code>case</code> acaba en <code>break</code>; si falta, sigue ejecutando el siguiente.</p>
{C("""char talla = 'M';
float precio = 0;
switch (talla) {
  case 'S':
    precio = 9;
    break;
  case 'M':
    precio = 12;
    break;
  default:
    precio = 15;
}
println(precio);""", 'switch', out='12.0')}
{box('warn', 'Cuidado', '<ul><li><code>if (x = 5)</code> no compila: es <code>==</code>.</li><li>Un intervalo se escribe <code>x &gt; 3 &amp;&amp; x &lt; 8</code>, nunca <code>3 &lt; x &lt; 8</code>.</li><li>Los <code>String</code> se comparan con <code>.equals()</code>: <code>nombre.equals("Ana")</code>.</li></ul>')}
''', 'M3 Expresiones Booleanas y Tema 3 Estructuras de control condicional (aula virtual).')

# ------------------------------------------------------------------------------- ARRAYS Y BUCLES
sec('ap-arr', 'arr', 'Arrays y bucles for y while', f'''
{box('easy', 'En pocas palabras', '<p>Un array guarda muchos valores del mismo tipo con un solo nombre; cada uno está en una posición (índice) que empieza en <b>0</b>. Un bucle repite un bloque: con <code>for</code> se recorre un array de la posición 0 a la <code>length - 1</code>.</p>')}
<h3>Declarar un array</h3>
{C("""int[] notas = {8, 4, 5, 5, 3, 1, 9, 9};   // con valores
float[] alturas = new float[10];          // 10 casillas a 0.0
String[] nombres = new String[3];         // 3 casillas a null
println(notas.length);
println(notas[2]);
println(alturas[9]);""", 'Arrays', out='8\n5\n0.0')}
<p><code>length</code> es el número de casillas (sin paréntesis). La última posición es <code>length - 1</code>: <code>notas[8]</code> da <code>ArrayIndexOutOfBoundsException</code>.</p>
<h3>for: las tres partes</h3>
<div class="anat"><code><span class="a1">for (int i = 0;</span> <span class="a2">i &lt; v.length;</span> <span class="a3">i++)</span> <span class="a4">{{ … }}</span></code>
<ol><li><b>Inicio</b>: se ejecuta una vez.</li><li><b>Condición</b>: se comprueba antes de cada vuelta; si es falsa, sale.</li><li><b>Paso</b>: después de cada vuelta.</li><li><b>Cuerpo</b>.</li></ol></div>
<h3>Los recorridos que hay que saber</h3>
{C("""int[] notas = {8, 4, 5, 5, 3, 1, 9, 9};
int suma = 0, max = notas[0], aprobados = 0;
for (int i = 0; i < notas.length; i++) {
  suma += notas[i];                       // acumular
  if (notas[i] > max) { max = notas[i]; } // máximo
  if (notas[i] >= 5) { aprobados++; }     // contar
}
println(suma);
println(float(suma) / notas.length);      // media con decimales
println(max);
println(aprobados);""", 'Tema 4 · nota más alta', out='44\n5.5\n9\n5')}
<h3>while</h3>
<p>Repite mientras la condición sea cierta. Se usa cuando no sabes cuántas vueltas habrá. Si nada dentro cambia la condición, el bucle no acaba nunca.</p>
{C("""int n = 1, pasos = 0;
while (n < 100) {
  n = n * 3;
  pasos++;
}
println(n + " en " + pasos + " pasos");""", 'while', out='243 en 5 pasos')}
<h3>Bucles para dibujar</h3>
{C("""size(400, 120);
background(255);
noStroke();
for (int i = 0; i < 10; i++) {
  fill(i * 25, 78, 0);
  ellipse(20 + i * 40, 60, 30, 30);
}""", 'diez círculos', run='fila')}
{box('warn', 'Cuidado', '<ul><li><code>i &lt;= v.length</code> se sale del array en la última vuelta.</li><li>Para el máximo, empieza con <code>v[0]</code>, no con 0 (los valores podrían ser negativos).</li><li>Media: convierte a <code>float</code> antes de dividir.</li></ul>')}
''', 'M4 Estructuras de control iterativo y Tema 4 Control iterativo (aula virtual).')

# ------------------------------------------------------------------------------- MATRICES
sec('ap-mat', 'mat', 'Bucles anidados y matrices', f'''
{box('easy', 'En pocas palabras', '<p>Un bucle dentro de otro: por cada vuelta del de fuera, el de dentro da <b>todas</b> sus vueltas. Es la forma de recorrer una cuadrícula o una matriz (un array de arrays: filas y columnas).</p>')}
<h3>Matrices</h3>
{C("""int[][] m = {{45, 31, 18}, {22, -30, 12}};   // 2 filas, 3 columnas
int[][] vacia = new int[4][6];               // 4 filas de 6 ceros
println(m.length);        // filas
println(m[0].length);     // columnas
println(m[1][2]);         // fila 1, columna 2
println(vacia[3][5]);""", 'Matrices', out='2\n3\n12\n0')}
<h3>Recorrer: fila a fila</h3>
{C("""int[][] m = {{1, 2, 3}, {4, 5, 6}};
for (int f = 0; f < m.length; f++) {
  for (int c = 0; c < m[f].length; c++) {
    print(m[f][c] + " ");
  }
  println();
}""", 'recorrido', out='1 2 3\n4 5 6')}
<p>Transpuesta (Tema 5): la fila <code>f</code>, columna <code>c</code> de A pasa a la fila <code>c</code>, columna <code>f</code> de B. Si A es <code>[12][13]</code>, B es <code>[13][12]</code>:</p>
{C("""int[][] a = {{1, 2, 3}, {4, 5, 6}};
int[][] b = new int[a[0].length][a.length];
for (int f = 0; f < a.length; f++) {
  for (int c = 0; c < a[0].length; c++) {
    b[c][f] = a[f][c];
  }
}
println(b.length + "x" + b[0].length);
println(b[2][1]);""", 'transpuesta', out='3x2\n6')}
<h3>La traza que cae en examen</h3>
<p>Del Tema 5: ¿qué escribe? Primero se rellena <code>nums</code> al revés con los cuadrados y después se dibuja la diagonal.</p>
{C("""int max = 4;
int[] nums = new int[max];
for (int i = 1; i <= max; i++) {
  nums[max - i] = i * i;
}
for (int j = 0; j < max; j++) {
  for (int i = 0; i < max; i++) {
    if (i == j) { print(nums[i]); }
    else { print("*"); }
  }
  println();
}""", 'Tema 5 · traza', out='16***\n*9**\n**4*\n***1')}
<h3>Cuadrículas</h3>
{C("""size(400, 400);
background(255);
int n = 8, t = width / n;
for (int f = 0; f < n; f++) {
  for (int c = 0; c < n; c++) {
    if ((f + c) % 2 == 0) { fill(38, 37, 30); }
    else { fill(247, 247, 244); }
    rect(c * t, f * t, t, t);
  }
}""", 'tablero de ajedrez', run='tablero')}
<p>El número total de vueltas del cuerpo es filas × columnas. En el ejemplo del Tema 5 (700×300, pasos de <code>width/10</code> y <code>height/10</code>), cada bucle da 10 vueltas: 100 círculos. Cambiar el orden de los bucles no cambia el dibujo, solo el orden en que se pinta.</p>
''', 'M4 (datos en 2 dimensiones), Tema 5 Control iterativo anidado y la tarea «Tablero ajedrez» (aula virtual).')

DEMOS = {
 'casa': """size(400, 300);
background(247, 247, 244);
stroke(38, 37, 30);
strokeWeight(2);
fill(245, 78, 0);
rect(60, 140, 120, 100);
fill(255);
triangle(60, 140, 180, 140, 120, 80);
noStroke();
fill(111, 155, 209);
ellipse(300, 80, 70, 70);
stroke(38, 37, 30);
line(0, 240, width, 240);""",
 'fila': """size(400, 120);
background(255);
noStroke();
for (int i = 0; i < 10; i++) {
  fill(i * 25, 78, 0);
  ellipse(20 + i * 40, 60, 30, 30);
}""",
 'tablero': """size(400, 400);
background(255);
int n = 8, t = width / n;
for (int f = 0; f < n; f++) {
  for (int c = 0; c < n; c++) {
    if ((f + c) % 2 == 0) { fill(38, 37, 30); }
    else { fill(247, 247, 244); }
    rect(c * t, f * t, t, t);
  }
}""",
}

# ------------------------------------------------------------------------------- FORMULARIO
F1 = []
def f(t, titulo, code, nota):
    F1.append(dict(t=t, titulo=titulo, code=code.strip('\n'), nota=nota))

f('var', 'Tipos básicos', '''int n = 3;            // entero
float x = 2.5;        // decimal
char c = 'A';         // comillas simples
boolean b = true;
String s = "hola";    // comillas dobles''', '<code>String</code> en mayúscula: es un objeto.')
f('var', 'División y resto', '''7 / 2      // 3   (int / int)
7 / 2.0    // 3.5
7 % 2      // 1   (resto)
float(7) / 2   // 3.5''', 'Para la media: convierte antes de dividir.')
f('var', 'Conversiones', '''int(3.9)        // 3 (corta)
round(3.5)      // 4
float(5)        // 5.0
int("42")       // 42
"a" + 1 + 2     // "a12"
1 + 2 + "a"     // "3a"''', '<code>int x = 3.5;</code> no compila.')
f('dib', 'Coordenadas y formas', '''size(400, 300);           // width, height
rect(x, y, w, h);         // esquina arriba izq.
ellipse(cx, cy, w, h);    // centro
line(x1, y1, x2, y2);
triangle(x1, y1, x2, y2, x3, y3);''', '(0, 0) arriba a la izquierda; la y crece hacia abajo.')
f('dib', 'Estilo', '''background(255);
fill(r, g, b);   noFill();
stroke(0);       noStroke();
strokeWeight(3);
fill(0, 0, 255, 128);   // con transparencia''', 'El estilo afecta a lo que se dibuja después.')
f('dib', 'Polígono', '''beginShape();
vertex(50, 20);
vertex(90, 80);
vertex(10, 80);
endShape(CLOSE);''', 'CLOSE une el último vértice con el primero.')
f('cond', 'if / else if / else', '''if (nota >= 9) {
  println("Excelente");
} else if (nota >= 5) {
  println("Aprobado");
} else {
  println("Suspendido");
}''', 'Solo se ejecuta la primera rama cierta.')
f('cond', 'Operadores', '''==  !=  <  <=  >  >=
a && b    // y
a || b    // o
!a        // no
x > 3 && x < 8   // intervalo''', '<code>s.equals("hola")</code> para comparar textos.')
f('cond', 'switch', '''switch (op) {
  case 1:
    println("uno");
    break;
  default:
    println("otro");
}''', 'Sin break, sigue al siguiente case.')
f('arr', 'Array', '''int[] v = {3, 1, 4};
float[] w = new float[10];   // 10 ceros
v.length       // 3
v[0]           // primero
v[v.length-1]  // último''', 'Los índices van de 0 a length - 1.')
f('arr', 'Recorrer, sumar, contar', '''int suma = 0, cuenta = 0;
for (int i = 0; i < v.length; i++) {
  suma += v[i];
  if (v[i] >= 5) { cuenta++; }
}
float media = float(suma) / v.length;''', 'Para el máximo empieza en v[0].')
f('arr', 'while', '''int i = 0;
while (i < v.length && v[i] != buscado) {
  i++;
}
// si i == v.length, no está''', 'Algo dentro tiene que cambiar la condición.')
f('mat', 'Matriz', '''int[][] m = new int[filas][cols];
for (int f = 0; f < m.length; f++) {
  for (int c = 0; c < m[f].length; c++) {
    m[f][c] = f * c;
  }
}''', '<code>m.length</code> filas, <code>m[0].length</code> columnas.')
f('mat', 'Cuadrícula de dibujo', '''for (int f = 0; f < n; f++) {
  for (int c = 0; c < n; c++) {
    rect(c * t, f * t, t, t);   // x = columna
  }
}''', 'Vueltas totales = filas × columnas.')
