# -*- coding: utf-8 -*-
# Taller de repaso (Talleres 4 y 9): el dossier que ha dado el profesor, con sus puntos y sus pistas.
# Las soluciones son nuestras y se comprueban en Processing con verificar_simulacros.py.
from simulacros import con_prueba

def num(code):
    """Numera las líneas como en el dossier."""
    return '\n'.join(f'{i:>2}  {l}' for i, l in enumerate(code.split('\n'), 1))

def parte(letra, titulo, minutos, examen, texto):
    return (f'<div class="parte"><h2>Parte {letra} · {titulo}</h2><p class="small muted">{minutos} minutos · en el examen: {examen}</p>'
            f'<p>{texto}</p></div>')

EJ = []
def ej(id, n, titulo, puntos, enunciado, solucion, criterios, pista, codigo=None, prueba=None, salida=None, antes=None):
    EJ.append(dict(id=id, n=n, titulo=titulo, puntos=puntos, enunciado=enunciado, codigo=codigo, solucion=solucion,
                   criterios=criterios, pista=pista, antes=antes,
                   prueba=dict(sketch=prueba, salida=salida) if prueba else None))

CRIT_A = lambda r, d, e: [('Recibe ' + r, 0.5), ('Devuelve ' + d, 0.5), ('Escribe por consola ' + e, 0.5)]

# =============================================================================== PARTE A
A1 = '''boolean esMultiplo(int n) {
  if (n % 3 == 0) {
    println(n / 3);
    return true;
  }
  return false;
}'''
ej('ta1', 'A1', 'esMultiplo()', 1.5,
   '<p>Escribe la función <code>esMultiplo()</code>: recibe un entero <b>(0,5)</b> y devuelve <code>true</code> si es múltiplo de 3 y <code>false</code> si no <b>(0,5)</b>. Si es múltiplo, escribe por consola el resultado de dividirlo entre 3 <b>(0,5)</b>. Pruébala a mano con 12 y con 10.</p>',
   A1 + '''

// Con 12: escribe 4 y devuelve true.
// Con 10: no escribe nada y devuelve false.''',
   CRIT_A('un int', 'true o false (tipo boolean)', 'n / 3 solo si es múltiplo'),
   ['Devuelve sí o no: el tipo de delante es <code>boolean</code>.',
    'Un número es múltiplo de 3 si el resto de dividirlo entre 3 es 0: <code>n % 3 == 0</code>.',
    'Dentro del if: <code>println</code> y <code>return true;</code>. Después del if: <code>return false;</code>.'],
   prueba=A1 + '\nvoid setup() {\n  println(esMultiplo(12));\n  println(esMultiplo(10));\n  exit();\n}',
   salida='4\ntrue\nfalse',
   antes=parte('A', 'Funciones con retorno', 20, '1,5 a 2 puntos',
               'Hay una función de 1,5 a 2 puntos: 0,5 por recibir lo que pide (un número o un array), 0,5 por devolver el valor y 0,5 por escribir por consola lo que pide. Haz A1, A2 y A3. A4 es un reto.'))

A2 = '''int sumaPares(int[] v) {
  int suma = 0;
  for (int i = 0; i < v.length; i++) {
    if (v[i] % 2 == 0) {
      suma = suma + v[i];
    }
  }
  println(suma);
  return suma;
}'''
ej('ta2', 'A2', 'sumaPares()', 1.5,
   '<p>Escribe la función <code>sumaPares()</code>: recibe un array de <code>int</code> <b>(0,5)</b>, devuelve la suma de los números pares <b>(0,5)</b> y la escribe por consola <b>(0,5)</b>. Pruébala con <code>{3, 8, 5, 12, 7}</code>.</p>',
   A2 + '\n\n// Con {3, 8, 5, 12, 7}: 8 + 12 = 20. Escribe 20 y devuelve 20.',
   CRIT_A('un int[]', 'la suma de los pares (tipo int)', 'la suma'),
   ['¿Qué tipo devuelve? Una suma de int es un int: <code>int sumaPares(int[] v)</code>.',
    'Empieza con <code>suma = 0</code> y recorre el array con un for.',
    'Un número es par si <code>v[i] % 2 == 0</code>.',
    'Al final, <code>println</code> y <code>return</code>, en este orden.'],
   prueba=A2 + '\nvoid setup() {\n  int[] v = {3, 8, 5, 12, 7};\n  println(sumaPares(v));\n  exit();\n}',
   salida='20\n20')

A3 = '''boolean contiene(String[] palabras, String buscada) {
  boolean encontrada = false;
  for (int i = 0; i < palabras.length; i++) {
    println(palabras[i]);
    if (palabras[i].equals(buscada)) {
      encontrada = true;
    }
  }
  return encontrada;
}'''
ej('ta3', 'A3', 'contiene()', 1.5,
   '<p>Escribe la función <code>contiene()</code>: recibe un array de <code>String</code> y una palabra <b>(0,5)</b>, escribe por consola cada palabra del array, de la primera a la última <b>(0,5)</b>, y devuelve <code>true</code> si la palabra está en el array y <code>false</code> si no <b>(0,5)</b>. Pista: <code>palabras[i].equals(buscada)</code>.</p>',
   A3 + '''

// No hagas return true dentro del for: entonces no escribiría las palabras que faltan.
// Los String se comparan con equals(), no con ==.''',
   [('Recibe un String[] y un String', 0.5), ('Escribe todas las palabras, de la primera a la última', 0.5),
    ('Devuelve true o false (con equals y el return después del for)', 0.5)],
   ['Devuelve sí o no: el tipo es <code>boolean</code>.',
    'Empieza con <code>boolean encontrada = false;</code>. Si la encuentras, la pones a true, pero no sales del for: hay que escribirlas todas.',
    'El <code>return</code> va después del for.'],
   prueba=A3 + '\nvoid setup() {\n  String[] p = {"rojo", "verde", "azul"};\n  println(contiene(p, "verde"));\n  println(contiene(p, "negro"));\n  exit();\n}',
   salida='rojo\nverde\nazul\ntrue\nrojo\nverde\nazul\nfalse')

A4 = '''int sumaMatriz(int[][] m) {
  int suma = 0;
  for (int i = 0; i < m.length; i++) {          // filas
    for (int j = 0; j < m[i].length; j++) {     // columnas
      suma = suma + m[i][j];
    }
  }
  println(suma);
  return suma;
}'''
ej('ta4', 'A4', 'sumaMatriz() · reto', 1.5,
   '<p>Escribe la función <code>sumaMatriz()</code>: recibe un array 2D de <code>int</code> <b>(0,5)</b>, devuelve la suma de todos los números <b>(0,5)</b> y la escribe por consola <b>(0,5)</b>. Salió en un final. Prueba con <code>{{1, 2, 3}, {4, 5, 6}}</code>.</p>',
   A4 + '\n\n// Con {{1, 2, 3}, {4, 5, 6}}: escribe 21 y devuelve 21.',
   CRIT_A('un int[][]', 'la suma de todos (tipo int)', 'la suma'),
   ['Un array 2D es una tabla: <code>m[fila][columna]</code>.',
    'Un for para las filas (i) y, dentro, otro para las columnas (j).',
    'Dentro de los dos: <code>suma = suma + m[i][j];</code>'],
   prueba=A4 + '\nvoid setup() {\n  int[][] m = {{1, 2, 3}, {4, 5, 6}};\n  println(sumaMatriz(m));\n  exit();\n}',
   salida='21\n21')

# =============================================================================== PARTE B
B1 = '''Semaforo semaforo;

void setup() {
  size(200, 400);
  semaforo = new Semaforo(100, 60);
}

void draw() {
  background(255);
  semaforo.dibujar();
}

void mousePressed() {
  semaforo.cambiar();
}

class Semaforo {
  float x, y;
  private int estado;     // 1 rojo, 2 ámbar, 3 verde

  Semaforo(float _x, float _y) {
    x = _x;
    y = _y;
    estado = 1;           // empieza en rojo
  }

  int getEstado() {
    return estado;
  }

  void cambiar() {
    estado = estado + 1;
    if (estado > 3) {
      estado = 1;
    }
  }

  void dibujar() {
    fill(20);
    rect(x - 40, y - 40, 80, 240);
    if (estado == 1) {
      fill(255, 0, 0);
    } else {
      fill(70);
    }
    circle(x, y, 60);
    if (estado == 2) {
      fill(255, 170, 0);
    } else {
      fill(70);
    }
    circle(x, y + 80, 60);
    if (estado == 3) {
      fill(0, 200, 0);
    } else {
      fill(70);
    }
    circle(x, y + 160, 60);
  }
}'''
ej('tb1', 'B1', 'La clase Semaforo', 2.5,
   '''<p>Escribe la clase entera y también el programa (<code>setup()</code> y <code>draw()</code>) que la usa.</p>
<p>Variables: <code>x</code>, <code>y</code> (float) y <code>estado</code> (int, <b>privada</b>). El estado 1 es rojo, el 2 ámbar y el 3 verde.</p>
<ul><li><b>Constructor (0,5):</b> recibe <code>_x</code> e <code>_y</code>. Empieza en rojo.</li>
<li><b><code>getEstado()</code> (0,25)</b>.</li>
<li><b><code>cambiar()</code> (0,5):</b> pasa al estado siguiente; después del 3 vuelve al 1.</li>
<li><b><code>dibujar()</code> (0,75):</b> un rectángulo oscuro (20) desde (x−40, y−40), de 80 × 240, y tres círculos de diámetro 60 en (x, y), (x, y+80) y (x, y+160). Solo el del estado actual tiene su color (rojo 255, 0, 0; ámbar 255, 170, 0; verde 0, 200, 0); los otros, gris (70).</li>
<li><b>Programa (0,5):</b> ventana de 200 × 400 y un semáforo en (100, 60). En <code>draw()</code> se dibuja; cada click lo cambia.</li></ul>''',
   B1,
   [('Constructor: copia _x e _y y estado = 1', 0.5), ('getEstado() devuelve estado', 0.25),
    ('cambiar(): suma 1 y después del 3 vuelve al 1', 0.5),
    ('dibujar(): el rectángulo y los tres círculos, cada uno con su color o gris', 0.75),
    ('Programa: size(200, 400), new Semaforo(100, 60), dibujar en draw() y cambiar en mousePressed()', 0.5)],
   ['Variables: <code>float x, y;</code> y <code>private int estado;</code>',
    'Constructor: copia <code>_x</code> e <code>_y</code>, y pon <code>estado = 1</code>.',
    '<code>cambiar()</code>: suma 1 y, si pasa de 3, vuelve a 1.',
    '<code>dibujar()</code>: antes de cada círculo, un if que elija su color o el gris.'],
   prueba=con_prueba(B1, '''String luces() { return hex(get(100, 60), 6) + " " + hex(get(100, 140), 6) + " " + hex(get(100, 220), 6); }
void probar() {
  print(semaforo.getEstado() + " ");
  for (int i = 0; i < 3; i++) { mousePressed(); print(semaforo.getEstado() + " "); }
  println();
  draw(); println(luces());
  mousePressed(); draw(); println(luces());
  mousePressed(); draw(); println(luces());
}'''),
   salida='1 2 3 1\nFF0000 464646 464646\n464646 FFAA00 464646\n464646 464646 00C800',
   antes=parte('B', 'Escribir una clase', 30, '2,5 a 3 puntos',
               'Escribe la clase entera y también el programa (setup y draw) que la usa. Haz B1 y B2. B3 es un reto.'))

B2 = '''Jugador ana, bru;

void setup() {
  size(400, 300);
  ana = new Jugador(100, 150, "Ana", true);
  bru = new Jugador(300, 150, "Bru", false);
}

void draw() {
  background(40);
  ana.dibujar();
  bru.dibujar();
}

void keyPressed() {
  if (key == 'c' || key == 'C') {
    ana.cambiar();
    bru.cambiar();
  }
}

class Jugador {
  float x, y;
  String nombre;
  boolean activo;

  Jugador(float _x, float _y, String _nombre, boolean _activo) {
    x = _x;
    y = _y;
    nombre = _nombre;
    activo = _activo;
  }

  void cambiar() {
    activo = !activo;
  }

  void dibujar() {
    noStroke();
    if (activo) {
      fill(0, 200, 0);
    } else {
      fill(120);
    }
    circle(x, y, 40);
    fill(255);
    textSize(16);
    textAlign(CENTER);
    text(nombre, x, y + 40);
  }
}'''
ej('tb2', 'B2', 'La clase Jugador', 2.5,
   '''<p>Escribe la clase y el programa. Variables: <code>x</code>, <code>y</code> (float), <code>nombre</code> (String) y <code>activo</code> (boolean).</p>
<ul><li><b>Constructor (0,5):</b> recibe los cuatro valores.</li>
<li><b><code>cambiar()</code> (0,25):</b> invierte <code>activo</code>.</li>
<li><b><code>dibujar()</code> (1):</b> un círculo de diámetro 40 sin borde en (x, y), verde (0, 200, 0) si está activo y gris (120) si no. Debajo, su nombre en blanco, de tamaño 16, centrado y 40 px más abajo.</li>
<li><b>Programa (0,75):</b> ventana de 400 × 300, «Ana» activa en (100, 150) y «Bru» no activa en (300, 150). En <code>draw()</code> se dibujan; con la tecla <code>c</code> o <code>C</code> cambian los dos.</li></ul>''',
   B2,
   [('Constructor con los cuatro parámetros', 0.5), ('cambiar(): activo = !activo', 0.25),
    ('dibujar(): círculo sin borde, color según activo, y el nombre blanco, tamaño 16, centrado en y + 40', 1),
    ('Programa: los dos jugadores con new, dibujados en draw() y cambiados con c o C en keyPressed()', 0.75)],
   ['Es como la Criatura o el NPC de los parciales: dos variables más, un String y un boolean.',
    'Para cambiar un boolean a su contrario: <code>activo = !activo;</code>',
    'El texto: primero <code>fill(255)</code>, luego <code>textSize(16)</code>, <code>textAlign(CENTER)</code> y <code>text(nombre, x, y + 40)</code>.',
    'Arriba: <code>Jugador ana, bru;</code>. En setup, un <code>new</code> para cada uno.'],
   prueba=con_prueba(B2, '''void probar() {
  draw(); println(hex(get(100, 150), 6) + " " + hex(get(300, 150), 6));
  key = 'x'; keyPressed(); println(ana.activo + " " + bru.activo);
  key = 'C'; keyPressed(); draw(); println(ana.activo + " " + bru.activo + " " + hex(get(100, 150), 6) + " " + hex(get(300, 150), 6));
}'''),
   salida='00C800 787878\ntrue false\nfalse true 787878 00C800')

B3 = '''Nave nave;

void setup() {
  size(500, 400);
  nave = new Nave(width / 2, height - 50);
}

void draw() {
  background(0);
  nave.mover();
  nave.dibujar();
}

class Nave {
  float x, y;
  private int vida;

  Nave(float _x, float _y) {
    x = _x;
    y = _y;
    vida = 100;
  }

  int getVida() {
    return vida;
  }

  void setVida(int nueva) {
    vida = constrain(nueva, 0, 100);   // o dos if: < 0 → 0 y > 100 → 100
  }

  void mover() {
    x = mouseX;
  }

  void dibujar() {
    fill(200);
    triangle(x, y - 20, x - 15, y + 15, x + 15, y + 15);
    fill(0, 200, 0);
    rect(x - 25, y + 25, vida / 2, 6);
  }
}

// nave.setVida(150); println(nave.getVida());  →  escribe 100'''
ej('tb3', 'B3', 'La clase Nave · reto', 3,
   '''<p>Escribe la clase y el programa. Variables: <code>x</code>, <code>y</code> (float) y <code>vida</code> (int, <b>privada</b>).</p>
<ul><li><b>Constructor (0,5):</b> recibe <code>_x</code> e <code>_y</code>. La vida empieza en 100.</li>
<li><b><code>getVida()</code> y <code>setVida()</code> (1):</b> el setter guarda el valor, pero nunca por debajo de 0 ni por encima de 100.</li>
<li><b><code>mover()</code> (0,5):</b> <code>x = mouseX</code>.</li>
<li><b><code>dibujar()</code> (0,5):</b> un triángulo gris (200) con vértices (x, y−20), (x−15, y+15) y (x+15, y+15) y, debajo, una barra verde de vida en (x−25, y+25), de largo <code>vida / 2</code> y alto 6.</li>
<li><b>Programa (0,5):</b> ventana de 500 × 400 y la nave en (width / 2, height − 50). En <code>draw()</code> se mueve y se dibuja.</li></ul>
<p>Y además: ¿qué escribe <code>nave.setVida(150); println(nave.getVida());</code>?</p>''',
   B3,
   [('Constructor: copia _x e _y y vida = 100', 0.5), ('getVida() devuelve vida', 0.25),
    ('setVida() guarda el valor limitado entre 0 y 100 (constrain o dos if)', 0.75),
    ('mover(): x = mouseX', 0.5), ('dibujar(): el triángulo gris y la barra verde de largo vida / 2', 0.5),
    ('Programa: size(500, 400), new Nave(width / 2, height − 50), mover y dibujar en draw()', 0.5)],
   ['El getter es una función con retorno: <code>int getVida() { return vida; }</code>',
    'El setter es void y recibe el valor nuevo. Para que no salga de 0 a 100: <code>constrain(nueva, 0, 100)</code> o dos if.',
    'La barra de vida mide <code>vida / 2</code>: con 100 de vida, 50 píxeles.'],
   prueba=con_prueba(B3.split('\n\n// nave.setVida')[0], '''void probar() {
  println(nave.x + " " + nave.y + " " + nave.getVida());
  nave.setVida(150); println(nave.getVida());
  nave.setVida(-20); println(nave.getVida());
  nave.setVida(40); println(nave.getVida());
}'''),
   salida='250.0 350.0 100\n100\n0\n40')

# =============================================================================== PARTE C
C1 = '''class Cohete {
  float x, y, vel;
  boolean lanzado;

  Cohete() {
    x = width / 2;
    y = height;
    vel = 0;
    lanzado = false;
  }

  Cohete(float _x, float _vel) {
    x = _x;
    y = height;
    vel = _vel;
    lanzado = true;
  }

  void update() {
    subir();
    dibujar();
  }

  void subir() {
    if (lanzado) {
      y = y - vel;
    }
    if (y < -50) {
      y = height;
    }
  }

  boolean fuera() {
    return y < 0;
  }

  void dibujar() {
    noStroke();
    fill(230);
    triangle(x, y - 30, x - 12, y, x + 12, y);
  }
}'''
ej('tc1', 'C1', 'Describe la clase Cohete', 2,
   '<p>Describe qué hace cada función de esta clase. En los constructores, di qué valor recibe cada variable.</p>',
   '''Cohete()          Constructor sin parámetros. x = width / 2 (en medio), y = height (abajo del todo),
                  vel = 0 y lanzado = false: un cohete parado en el suelo.

Cohete(_x, _vel)  Constructor con parámetros. x = _x, y = height, vel = _vel y lanzado = true:
                  un cohete que sale ya lanzado desde abajo, en la x y a la velocidad que recibe.

update()          void. No hace nada por sí misma: llama a subir() y después a dibujar().

subir()           void. Dos if separados:
                  1) si está lanzado, le resta vel a y: sube;
                  2) si y < -50 (ha salido del todo por arriba), lo vuelve a poner abajo: y = height.
                  Si no está lanzado, el primer if no hace nada y el cohete no se mueve.

fuera()           Devuelve un boolean: true si y < 0 (ha pasado el borde de arriba) y false si no.

dibujar()         void. Sin borde y gris claro (230), dibuja un triángulo con la punta en (x, y - 30)
                  y la base de (x - 12, y) a (x + 12, y).''',
   [('Constructor sin parámetros, con el valor de cada variable', 0.25),
    ('Constructor con parámetros, con el valor de cada variable', 0.25),
    ('update(): llama a subir() y a dibujar()', 0.25),
    ('subir(): los dos if (sube si está lanzado; vuelve abajo si y < -50)', 0.5),
    ('fuera(): devuelve true si y < 0', 0.5),
    ('dibujar(): triángulo gris claro sin borde', 0.25)],
   ['Una frase por función, en orden.',
    'Constructores: «sin parámetros» o «con parámetros», y cada variable con su valor.',
    'Funciones: si devuelven algo o no (void), y qué hacen.',
    '<code>update()</code> no hace nada por sí misma: llama a otras dos funciones. Dilo.',
    'En <code>subir()</code>, fíjate en los dos if por separado.'],
   codigo=C1,
   prueba='''void setup() {
  size(400, 400);
  Cohete a = new Cohete();
  println(a.x + " " + a.y + " " + a.vel + " " + a.lanzado);
  a.subir(); println(a.y);
  Cohete b = new Cohete(50, 100);
  for (int i = 0; i < 5; i++) { b.subir(); print(b.y + " " + b.fuera() + " | "); }
  println();
  exit();
}
''' + C1,
   salida='200.0 400.0 0.0 false\n400.0\n300.0 false | 200.0 false | 100.0 false | 0.0 false | 400.0 false |',
   antes=parte('C', 'Leer, completar y arreglar código', 40, '4 puntos en el parcial (3 o 4 en el final y la recuperación)',
               'Describir una clase, completar un programa, detectar un error y arreglarlo, y decir qué saldrá por consola. Haz de C1 a C4. C5 y C6, si te sobra tiempo.'))

C2 = '''Flor[] flores = new Flor[40];
int numFlores = 0;

void setup() {
  size(600, 400);
}

void draw() {
  background(120, 200, 120);
  // (A) todas las flores creadas crecen y se dibujan
  ________________________________
  ________________________________
}

void mousePressed() {
  // (B) una flor nueva donde está el ratón, si cabe
  ________________________________
  ________________________________
}

void keyPressed() {
  // (C) con b o B se borran todas
  ________________________________
}'''
C2_SOL = '''Flor[] flores = new Flor[40];
int numFlores = 0;

void setup() {
  size(600, 400);
}

void draw() {
  background(120, 200, 120);
  // (A) solo hasta numFlores, no hasta 40
  for (int i = 0; i < numFlores; i++) {
    flores[i].crecer();
    flores[i].dibujar();
  }
}

void mousePressed() {
  // (B) primero miras si cabe, luego creas y sumas 1
  if (numFlores < flores.length) {
    flores[numFlores] = new Flor(mouseX, mouseY);
    numFlores++;
  }
}

void keyPressed() {
  // (C) no hace falta tocar el array: con el contador a 0, draw() ya no dibuja ninguna
  if (key == 'b' || key == 'B') {
    numFlores = 0;
  }
}

// Si en (A) el for llegara hasta flores.length (40), las casillas que aún no tienen
// flor valen null. Al hacer flores[i].crecer() con una casilla null, el programa se para
// con un NullPointerException. Pasa ya en el primer fotograma: flores[0] todavía es null.'''
FLOR = '''
class Flor {
  float x, y, t;
  Flor(float _x, float _y) { x = _x; y = _y; t = 5; }
  void crecer() { if (t < 40) t = t + 0.5; }
  void dibujar() { fill(255, 120, 180); circle(x, y, t); }
}'''
ej('tc2', 'C2', 'Completa el programa de las flores', 2,
   '<p>La clase <code>Flor</code> tiene un constructor que recibe x e y, y las funciones <code>crecer()</code> y <code>dibujar()</code>. Este programa crea una flor en cada click, hasta 40, y con la tecla <b>b</b> las borra todas. Completa los huecos (A), (B) y (C).</p><p>Y al final: si en (A) el <code>for</code> llegara hasta <code>flores.length</code>, ¿qué pasaría al ejecutar? ¿Por qué?</p>',
   C2_SOL,
   [('(A) for hasta numFlores, con crecer() y dibujar()', 0.5),
    ('(B) if (numFlores < 40), new Flor(mouseX, mouseY) en la casilla numFlores y numFlores++', 0.5),
    ('(C) con b o B, numFlores = 0', 0.5),
    ('Hasta flores.length: NullPointerException porque las casillas vacías valen null', 0.5)],
   ['(A) es un for que va solo hasta el contador, no hasta 40.',
    '(B): primero miras si cabe, luego creas en la casilla del contador y luego sumas 1.',
    '(C): para «borrar» no hace falta tocar el array. Si el contador vuelve a 0, <code>draw()</code> ya no dibuja ninguna.'],
   codigo=C2,
   prueba=con_prueba(C2_SOL.split('\n\n// Si en (A)')[0], '''void probar() {
  int i = 0;
  try {                                   // (A) hasta flores.length, al empezar
    for (i = 0; i < flores.length; i++) { flores[i].crecer(); flores[i].dibujar(); }
  } catch (NullPointerException e) {
    println("Hasta flores.length: NullPointerException en i = " + i);
  }
  for (int k = 0; k < 45; k++) { mouseX = k * 10; mouseY = 200; mousePressed(); }
  draw(); println(numFlores);
  key = 'x'; keyPressed(); print(numFlores + " ");
  key = 'B'; keyPressed(); draw(); println(numFlores);
}''' + FLOR),
   salida='Hasta flores.length: NullPointerException en i = 0\n40\n40 0')

C3 = '''int maxPlanetas = 20;
int numPlanetas = 0;
Planeta[] planetas = new Planeta[maxPlanetas];

void setup() {
  size(800, 400);
}

void draw() {
  background(0);
  for (int i = 0; i < numPlanetas; i++) {
    planetas[i].dibujar();
  }
}

void mouseClicked() {
  planetas[numPlanetas] = new Planeta(mouseX, mouseY);
  numPlanetas++;
}'''
C3_SOL = '''// a) ArrayIndexOutOfBoundsException en la línea 17, en el click 21.
//    El array tiene 20 casillas (de la 0 a la 19). Después de 20 clicks,
//    numPlanetas vale 20 y el click 21 intenta guardar en planetas[20],
//    que no existe.

// b) Antes de crear, se pregunta si queda sitio:
void mouseClicked() {
  if (numPlanetas < maxPlanetas) {
    planetas[numPlanetas] = new Planeta(mouseX, mouseY);
    numPlanetas++;
  }
}'''
ej('tc3', 'C3', 'Detecta el error y arréglalo', 3,
   '<p>Este programa compila y empieza bien: cada click crea un planeta. Pero después de unos cuantos clicks se para con un error.</p><p><b>a) (1,5)</b> ¿Qué error sale, en qué línea y por qué? ¿En qué click pasa exactamente?</p><p><b>b) (1,5)</b> Escribe la función <code>mouseClicked()</code> arreglada.</p>',
   C3_SOL,
   [('a) ArrayIndexOutOfBoundsException', 0.5), ('a) En la línea 17 y en el click 21', 0.5),
    ('a) Por qué: el array tiene 20 casillas (0 a 19) y se intenta usar la 20', 0.5),
    ('b) if (numPlanetas < maxPlanetas) antes de crear', 1), ('b) Dentro del if, el new y el numPlanetas++', 0.5)],
   ['¿Cuántas casillas tiene el array? ¿Cuál es la última?',
    'Cuenta: después de 20 clicks, ¿cuánto vale <code>numPlanetas</code>? ¿Qué casilla intenta llenar el click 21?',
    'El arreglo es una pregunta antes de crear: ¿queda sitio?'],
   codigo=C3,
   prueba=con_prueba(C3.split('void mouseClicked()')[0] + C3_SOL.split('// b) Antes de crear, se pregunta si queda sitio:\n')[1], '''void probar() {
  int click = 0;
  try {
    for (click = 1; click <= 25; click++) {      // el mouseClicked() original
      planetas[numPlanetas] = new Planeta(10, 10);
      numPlanetas++;
    }
  } catch (ArrayIndexOutOfBoundsException e) {
    println("Original: ArrayIndexOutOfBoundsException en el click " + click);
  }
  numPlanetas = 0;
  for (int k = 0; k < 25; k++) mouseClicked();
  draw();
  println("Arreglado: 25 clicks, numPlanetas = " + numPlanetas);
}
class Planeta {
  float x, y;
  Planeta(float _x, float _y) { x = _x; y = _y; }
  void dibujar() { circle(x, y, 20); }
}'''),
   salida='Original: ArrayIndexOutOfBoundsException en el click 21\nArreglado: 25 clicks, numPlanetas = 20')

C4 = '''Globo globo;
boolean creado = false;

void setup() {
  size(400, 600);
}

void draw() {
  background(200, 230, 255);
  // (A) si ya hay globo, sube y se dibuja
  ________________________________
  ________________________________
  // (B) mientras se pulsa la F o la f, cambia de color
  ________________________________
  ________________________________
}

void mouseClicked() {
  // (C) solo el primer click crea el globo
  ________________________________
  ________________________________
}'''
C4_SOL = '''Globo globo;
boolean creado = false;

void setup() {
  size(400, 600);
}

void draw() {
  background(200, 230, 255);
  // (A) si ya hay globo, sube y se dibuja
  if (creado) {
    globo.subir();
    globo.dibujar();
  }
  // (B) mientras se pulsa la F o la f, cambia de color
  if (creado && keyPressed && (key == 'f' || key == 'F')) {
    globo.cambiarColor();
  }
}

void mouseClicked() {
  // (C) solo el primer click crea el globo
  if (!creado) {
    globo = new Globo(mouseX, mouseY);
    creado = true;
  }
}

// En (B), keyPressed va sin paréntesis: es la variable que vale true mientras hay
// una tecla pulsada. El creado && evita un NullPointerException si se pulsa la F
// antes del primer click (globo aún vale null).'''
GLOBO = '''
class Globo {
  float x, y;
  int cambios = 0;
  Globo(float _x, float _y) { x = _x; y = _y; }
  void subir() { y = y - 1; }
  void dibujar() { ellipse(x, y, 40, 50); }
  void cambiarColor() { cambios++; }
}'''
ej('tc4', 'C4', 'Completa: un globo y una tecla', 2,
   '<p>La clase <code>Globo</code> tiene un constructor que recibe x e y, y las funciones <code>subir()</code>, <code>dibujar()</code> y <code>cambiarColor()</code>. El programa tiene que hacer esto:</p><p>Al principio no hay globo. Con <b>el primer click</b> aparece un globo donde está el ratón; los clicks siguientes no hacen nada. El globo sube y se dibuja en cada fotograma. Mientras se mantiene pulsada la tecla <b>F</b> (mayúscula o minúscula), el globo cambia de color.</p><p>Completa los huecos (A), (B) y (C).</p>',
   C4_SOL,
   [('(A) if (creado) con subir() y dibujar()', 0.5),
    ('(B) keyPressed (la variable) y key == \'f\' || key == \'F\', y cambiarColor()', 0.75),
    ('(C) if (!creado): new Globo(mouseX, mouseY) y creado = true', 0.75)],
   ['Es como la Apple o la Pear de los parciales: un solo objeto y un boolean que dice si ya existe.',
    '(A): solo si <code>creado</code> es true.',
    '(B): <code>keyPressed</code> sin paréntesis vale true mientras hay una tecla pulsada; después miras cuál es con <code>key</code>.',
    '(C): <code>!creado</code> quiere decir «todavía no se ha creado».'],
   codigo=C4,
   prueba=con_prueba(C4_SOL.split('\n\n// En (B)')[0], '''void probar() {
  keyPressed = true; key = 'f'; draw(); keyPressed = false;   // F antes del click: no peta
  mouseX = 200; mouseY = 500; mouseClicked();
  println(creado + " " + globo.x + " " + globo.y);
  mouseX = 50; mouseY = 50; mouseClicked();
  println(globo.x + " " + globo.y);                           // el segundo click no hace nada
  draw(); draw(); println(globo.y + " " + globo.cambios);
  keyPressed = true; key = 'F'; draw(); draw(); draw();
  keyPressed = false; draw();
  println(globo.y + " " + globo.cambios);
}''' + GLOBO),
   salida='true 200.0 500.0\n200.0 500.0\n498.0 0\n494.0 3')

C5 = '''Pez[] peces = new Pez(10);
int numPeces = 0;

void setup() {
  size(500, 300);
}

void draw() {
  background(0, 60, 120);
  for (int i = 0; i <= numPeces; i++) {
    peces[i].nadar();
    peces[i].dibujar();
  }
}

void mousePressed() {
  if (numPeces < peces.length) {
    peces[numPeces] = Pez(mouseX, mouseY);
    numPeces++;
  }
}

class Pez {
  float x, y, vel;
  void Pez(float _x, float _y) {
    x = _x;
    y = _y;
    vel = random(1, 3);
  }
  void nadar() {
    x = x + vel;
    if (x > width) { x = 0 }
  }
  void dibujar() {
    fill(255, 150, 0);
    ellipse(x, y, 30, 15);
  }
}'''
C5_FIX = (C5.replace('new Pez(10);', 'new Pez[10];').replace('i <= numPeces', 'i < numPeces')
            .replace('= Pez(mouseX', '= new Pez(mouseX').replace('void Pez(', 'Pez(').replace('x = 0 }', 'x = 0; }'))
ej('tc5', 'C5', 'Encuentra los cinco errores', 1.5,
   '<p>Este programa tendría que crear un pez en cada click, hasta 10, y hacerlos nadar. Tiene cinco errores. Márcalos y escribe la línea bien.</p>',
   '''Línea 1:   Pez[] peces = new Pez[10];
           Un array se crea con corchetes; new Pez(10) llamaría a un constructor.

Línea 10:  for (int i = 0; i < numPeces; i++) {
           Con <= se usa la casilla numPeces, que aún está vacía (null): NullPointerException.

Línea 18:  peces[numPeces] = new Pez(mouseX, mouseY);
           Para crear un objeto hace falta new.

Línea 25:  Pez(float _x, float _y) {
           El constructor no lleva tipo, ni siquiera void. Con void es una función normal
           y el new Pez(mouseX, mouseY) no encuentra ningún constructor con dos parámetros.

Línea 32:  if (x > width) { x = 0; }
           Falta el punto y coma después de x = 0.''',
   [('Línea 1: new Pez[10]', 0.3), ('Línea 10: i < numPeces', 0.3), ('Línea 18: new Pez(mouseX, mouseY)', 0.3),
    ('Línea 25: constructor sin void', 0.3), ('Línea 32: x = 0;', 0.3)],
   ['Mira línea a línea: ¿compila? ¿Hace lo que tiene que hacer?',
    'Dos errores son de los <code>new</code>, uno es de un for, uno del constructor y uno de un punto y coma.'],
   codigo=C5,
   prueba=con_prueba(C5_FIX, '''void probar() {
  draw();
  for (int k = 0; k < 12; k++) { mouseX = 40 * k; mouseY = 150; mousePressed(); }
  for (int f = 0; f < 300; f++) draw();
  boolean dentro = true;
  for (int i = 0; i < numPeces; i++) if (peces[i].x < 0 || peces[i].x > width) dentro = false;
  println("Corregido: " + numPeces + " peces, todos dentro: " + dentro);
}'''),
   salida='Corregido: 10 peces, todos dentro: true')

C6 = '''Caja[] cajas = new Caja[5];
int num = 0;

for (int i = 0; i < 8; i++) {
  if (num < cajas.length && i % 2 == 0) {
    cajas[num] = new Caja(i * 10);
    num++;
  }
}
println(num);
println(cajas[2].x);
println(cajas[4] == null);

Caja p = cajas[0];
p.x = 99;
println(cajas[0].x);'''
ej('tc6', 'C6', '¿Qué saldrá en la consola?', 1,
   '<p>La clase <code>Caja</code> tiene una variable <code>float x</code> y un constructor que la recibe. Escribe las cuatro líneas que saldrán en la consola, sin ejecutar.</p>',
   '''4
40.0
true
99.0

i  ¿se cumple el if?   caja que se crea     num
0  sí                  cajas[0] = Caja(0)    1
1  no (impar)          -                     1
2  sí                  cajas[1] = Caja(20)   2
3  no                  -                     2
4  sí                  cajas[2] = Caja(40)   3
5  no                  -                     3
6  sí                  cajas[3] = Caja(60)   4
7  no                  -                     4

- num vale 4: solo se han creado 4 cajas.
- cajas[2].x es 40 y, como x es float, Processing lo escribe como 40.0.
- cajas[4] no se ha llenado nunca: vale null, así que la comparación da true.
- p no es una copia: es otra forma de llamar a la misma caja que cajas[0].
  Al cambiar p.x, cambia cajas[0].x: 99.0.''',
   [('4', 0.25), ('40.0 (con .0, porque x es float)', 0.25), ('true', 0.25), ('99.0 (p y cajas[0] son la misma caja)', 0.25)],
   ['Haz una tabla con i, si se cumple el if, qué caja se crea y cuánto vale num.',
    '<code>x</code> es float: Processing lo escribe con <code>.0</code>.'],
   codigo=C6,
   prueba='class Caja {\n  float x;\n  Caja(float _x) { x = _x; }\n}\nvoid setup() {\n' + '\n'.join('  ' + l for l in C6.split('\n')) + '\n  exit();\n}',
   salida='4\n40.0\ntrue\n99.0')

# =============================================================================== PARTE E
CRIT_E = [('Explicación corta y correcta', 0.5), ('Ejemplo de código que lo muestra', 0.5)]
E = [
 ('te1', 'E1', 'El constructor', '¿Para qué sirve el constructor de una clase? Escribe un ejemplo.',
  '''// El constructor es la función de la clase que se ejecuta al hacer new: da el valor
// inicial a las variables del objeto. Se llama igual que la clase y no lleva tipo de
// retorno, ni siquiera void. Puede haber más de uno, con parámetros distintos.

class Bola {
  float x, y;

  Bola(float _x, float _y) {   // constructor
    x = _x;
    y = _y;
  }
}

Bola b = new Bola(100, 50);    // aquí se ejecuta el constructor: b.x = 100, b.y = 50''',
  'class Bola {\n  float x, y;\n  Bola(float _x, float _y) {\n    x = _x;\n    y = _y;\n  }\n}\nvoid setup() {\n  Bola b = new Bola(100, 50);\n  println(b.x + " " + b.y);\n  exit();\n}', '100.0 50.0'),
 ('te2', 'E2', 'Con retorno y sin retorno', '¿Qué diferencia hay entre una función con retorno y una sin retorno? Un ejemplo de cada.',
  '''// Con retorno: delante del nombre lleva el tipo de lo que devuelve (int, float, boolean...)
// y acaba con return valor. La llamada vale ese valor: se puede guardar o usar en una cuenta.
// Sin retorno: es void. Hace algo (dibujar, escribir, cambiar variables) pero no devuelve nada.

int doble(int n) {           // con retorno: devuelve un int
  return n * 2;
}

void saluda(String nombre) { // sin retorno: solo hace algo
  println("Hola " + nombre);
}

void setup() {
  int r = doble(4);          // r vale 8
  println(r);
  saluda("Ana");
}''', None, '8\nHola Ana'),
 ('te3', 'E3', 'if/else y switch', 'Explica if/else y switch con un ejemplo de cada.',
  '''// if/else: comprueba una condición (true o false, con >, <, ==, &&, ||...) y ejecuta un
// bloque u otro. Sirve para rangos y condiciones combinadas.
// switch: compara una variable (int, char o String) con valores concretos (case).
// Cada case acaba con break; default se ejecuta si no coincide ninguno.

int nota = 7;
if (nota >= 5) {
  println("Aprobado");
} else {
  println("Suspendido");
}

int estado = 2;
switch (estado) {
  case 1:
    println("Menú");
    break;
  case 2:
    println("Juego");
    break;
  default:
    println("Otro");
}''', None, 'Aprobado\nJuego'),
 ('te4', 'E4', 'for y while', '¿Qué diferencia hay entre for y while? Un ejemplo de cada.',
  '''// for: para repetir un número de veces que se sabe. El inicio, la condición y el
// incremento van en la misma línea.
// while: repite mientras se cumple una condición, sin saber cuántas veces. La variable
// se cambia dentro; si no cambia nunca, el bucle no acaba.

for (int i = 0; i < 5; i++) {
  print(i + " ");            // 0 1 2 3 4
}
println();

int n = 1;
while (n < 100) {
  n = n * 2;                 // 2, 4, 8 ... 128
}
println(n);''', None, '0 1 2 3 4\n128'),
 ('te5', 'E5', 'public, private, getter y setter', '¿Qué quiere decir public y private? ¿Para qué sirven un getter y un setter?',
  '''// public: la variable o la función se puede usar desde fuera de la clase.
// private: solo se puede usar desde dentro de la clase.
// Getter: función con retorno que devuelve el valor de una variable privada.
// Setter: función void que recibe un valor nuevo y lo guarda; puede comprobar que sea válido.

class Cuenta {
  private float saldo = 0;

  float getSaldo() {         // getter
    return saldo;
  }

  void setSaldo(float s) {   // setter: no deja guardar un saldo negativo
    if (s >= 0) {
      saldo = s;
    }
  }
}

Cuenta c = new Cuenta();
c.setSaldo(50);
c.setSaldo(-10);             // no cambia nada
println(c.getSaldo());       // 50.0''', None, '50.0'),
]
for k, (id, n, tit, pregunta, sol, sketch, sal) in enumerate(E):
    if sketch is None:
        cuerpo = sol.split('\n\n', 1)[1]
        if 'void setup()' in cuerpo:
            sketch = cuerpo.replace('  saluda("Ana");\n}', '  saluda("Ana");\n  exit();\n}')
        else:
            partes = cuerpo.split('\n\nCuenta c') if 'class Cuenta' in cuerpo else [cuerpo]
            clase = partes[0] + '\n' if len(partes) > 1 else ''
            main = ('Cuenta c' + partes[1]) if len(partes) > 1 else partes[0]
            sketch = clase + 'void setup() {\n' + '\n'.join('  ' + l for l in main.split('\n')) + '\n  exit();\n}'
    ej(id, n, tit, 1,
       '<p>' + pregunta + ' Una explicación corta y un ejemplo de código.</p>', sol, CRIT_E,
       ['Siempre las dos cosas: qué es (una o dos frases) y un ejemplo de código pequeño que lo muestre.'],
       prueba=sketch, salida=sal,
       antes=parte('E', 'Teoría', 10, '2 puntos en el parcial',
                   'En el parcial hay dos preguntas de 1 punto. Siempre: una explicación corta y un ejemplo de código. Elige dos y escríbelas como en el examen.') if k == 0 else None)

TALLER = dict(id='tr', titulo='Taller de repaso del profesor', min=120, ej=EJ,
  resumen=['A · Funciones con retorno · A1–A4', 'B · Escribir una clase · B1–B3', 'C · Leer, completar y arreglar · C1–C6', 'E · Teoría · E1–E5', 'Con las pistas «Si te atascas» del dossier'],
  intro='''<div class="card taller-intro"><span class="lbl">Del dossier del profesor (Talleres 4 y 9)</span>
<p style="margin:6px 0 0">Dos horas de examen en pequeño: los ejercicios son del mismo tipo que los de los exámenes de los dos últimos cursos, con los mismos puntos. La parte D (test del bloque 1) está en <a href="#test" data-go="b1">Autoevaluación</a>: sale en el final, no en el parcial.</p>
<ul class="small" style="margin:10px 0 0;padding-left:18px"><li>Primero en papel, sin ordenador; después pásalo a Processing.</li>
<li>Si te atascas más de 5 minutos, abre la pista «Si te atascas». No mires la solución hasta acabar.</li>
<li>Unos 10 minutos por punto.</li>
<li>Lee el enunciado dos veces y subraya números y nombres: el examen los pide exactos.</li></ul>
<p class="small muted" style="margin:10px 0 0">Los puntos son los del dossier. Donde el dossier no los reparte por apartados (C1, C2, C4, C5, C6 y la teoría), el reparto de los criterios es orientativo. Las soluciones no son del dossier: están hechas aquí y comprobadas en Processing.</p></div>''')
