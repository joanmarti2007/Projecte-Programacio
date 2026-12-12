# -*- coding: utf-8 -*-
# Tres exámenes de prueba del Bloque 2, con la estructura del parcial 1 (4 ejercicios, 10 puntos).
# Cada ejercicio: enunciado (HTML), datos (ficheros que se muestran), solución (código Processing),
# criterios (puntos) y una prueba automática: el sketch de la solución con probar() al final de setup().

NOTES_CSV = open(__file__.replace('simulacros.py', '../notes.csv'), encoding='utf-8').read().replace('\r\n', '\n').strip('\n') + '\n'

PUNTOS_TXT = "40\t300\n120\t80\n200\t250\n310\t120\n380\t330\n260\t380\n"
TEMPS_TXT = "Lun\t4\t12\nMar\t6\t15\nMié\t3\t10\nJue\t7\t18\nVie\t9\t16\nSáb\t5\t11\nDom\t2\t13\n"

def con_prueba(sol, prueba):
    """Renombra setup() de la solución, la llama, ejecuta probar() y sale."""
    assert sol.count('void setup() {') == 1
    return sol.replace('void setup() {', 'void setup() {\n  setupOriginal();\n  probar();\n  exit();\n}\nvoid setupOriginal() {', 1) + '\n' + prueba

SIMS = []

# =====================================================================================  SIMULACRO 1
S1 = dict(id='s1', titulo='Examen de prueba 1', ej=[])

S1['ej'].append(dict(id='s1e1', titulo='Funciones', puntos=2,
  enunciado='''<p><b>a) (1,25 p)</b> Escribe la función <code>mediaPositivos</code>, que recibe un array de enteros y <b>devuelve</b> la media de los valores mayores que 0. Si no hay ninguno, devuelve 0. Con <code>{4, -2, 6, 0, 5}</code> devuelve 5.0, y con <code>{-1, -3}</code>, 0.0.</p>
<p><b>b) (0,75 p)</b> ¿Qué sale por consola al ejecutar este programa?</p>''',
  codigo='''void setup() {
  muestra(3);
  muestra(2.5);
  muestra(3, 4);
}

void muestra(int a) {
  println("int " + a);
}

void muestra(float a) {
  println("float " + a);
}

void muestra(int a, int b) {
  muestra(a * b);
}''',
  solucion='''// a)
float mediaPositivos(int[] v) {
  float suma = 0;
  int cuantos = 0;
  for (int i = 0; i < v.length; i++) {
    if (v[i] > 0) {
      suma = suma + v[i];
      cuantos++;
    }
  }
  if (cuantos == 0) {
    return 0;
  }
  return suma / cuantos;   // suma es float: la división tiene decimales
}

// b) Por consola sale:
// int 3
// float 2.5
// int 12      (muestra(3, 4) llama a muestra(12), la versión int)''',
  criterios=[('Cabecera correcta: devuelve float y recibe int[]', 0.25),
             ('Recorre el array con for y v.length', 0.25),
             ('Suma y cuenta solo los valores mayores que 0', 0.25),
             ('Devuelve 0 si no hay ninguno positivo', 0.25),
             ('Devuelve la media con decimales (suma float o conversión)', 0.25),
             ('b) Cada una de las tres líneas, bien y en orden (0,25 cada una)', 0.75)],
  prueba=dict(sketch='''float mediaPositivos(int[] v) {
  float suma = 0;
  int cuantos = 0;
  for (int i = 0; i < v.length; i++) {
    if (v[i] > 0) {
      suma = suma + v[i];
      cuantos++;
    }
  }
  if (cuantos == 0) {
    return 0;
  }
  return suma / cuantos;
}
void muestra(int a) {
  println("int " + a);
}
void muestra(float a) {
  println("float " + a);
}
void muestra(int a, int b) {
  muestra(a * b);
}
void setup() {
  int[] a = {4, -2, 6, 0, 5};
  int[] b = {-1, -3};
  println(mediaPositivos(a));
  println(mediaPositivos(b));
  muestra(3);
  muestra(2.5);
  muestra(3, 4);
  exit();
}''', salida='5.0\n0.0\nint 3\nfloat 2.5\nint 12')))

S1_E2 = '''int estado = 0;

void setup() {
  size(400, 400);
  noStroke();
}

void draw() {
  background(255);
  if (estado == 0) {
    pantalla0();
  } else if (estado == 1) {
    pantalla1();
  }
}

void pantalla0() {
  fill(255, 0, 0);
  rect(150, 150, 100, 100);
}

void pantalla1() {
  fill(0, 0, 255);
  circle(200, 200, 100);
}

void mousePressed() {
  if (estado == 0) {
    // dentro del cuadrado: entre los dos lados en x y en y
    if (mouseX > 150 && mouseX < 250 && mouseY > 150 && mouseY < 250) {
      estado = 1;
    }
  } else if (estado == 1) {
    // dentro del círculo: distancia al centro menor que el radio
    if (dist(mouseX, mouseY, 200, 200) < 50) {
      estado = 0;
    }
  }
}

void keyPressed() {
  if (key == 'r' || key == 'R') {
    estado = 0;
  }
}'''
S1['ej'].append(dict(id='s1e2', titulo='Cambio de estado', puntos=2.5,
  enunciado='''<p>Haz un programa con una ventana de 400 × 400 y fondo blanco que tenga dos estados:</p>
<ul><li><b>Estado 0:</b> un cuadrado rojo de 100 × 100 con la esquina superior izquierda en (150, 150).</li>
<li><b>Estado 1:</b> un círculo azul de diámetro 100 con el centro en (200, 200).</li></ul>
<p>Un clic dentro del cuadrado pasa al estado 1, y un clic dentro del círculo vuelve al estado 0. Un clic fuera de la figura no hace nada. La tecla <code>r</code> o <code>R</code> vuelve al estado 0 desde cualquier estado. Dibuja cada estado con su propia función: <code>pantalla0()</code> y <code>pantalla1()</code>.</p>''',
  solucion=S1_E2,
  criterios=[('Variable de estado y draw() con background() e if / else if', 0.5),
             ('Funciones pantalla0() y pantalla1() con las figuras correctas', 0.5),
             ('Clic dentro del cuadrado (4 condiciones con &&)', 0.5),
             ('Clic dentro del círculo (dist() menor que el radio)', 0.5),
             ("keyPressed() con key == 'r' || key == 'R'", 0.5)],
  prueba=dict(sketch=con_prueba(S1_E2, '''void clic(int x, int y) { mouseX = x; mouseY = y; mousePressed(); print(estado + " "); }
void probar() {
  clic(10, 10); clic(200, 200); clic(240, 240); clic(200, 200);
  clic(160, 160); key = 'R'; keyPressed(); println(estado);
}'''), salida='0 1 1 0 1 0')))

S1_E3 = '''void setup() {
  BufferedReader reader = createReader("notes.csv");
  String line = null;
  String mejorNombre = "";
  float mejorMedia = -1;
  try {
    line = reader.readLine();   // cabecera: no son datos
    line = reader.readLine();
    while (line != null) {
      String[] p = split(line, ',');
      float suma = 0;
      for (int i = 1; i < p.length; i++) {
        suma = suma + float(p[i]);
      }
      float media = suma / (p.length - 1);
      println(p[0] + ": " + media);
      if (media > mejorMedia) {
        mejorMedia = media;
        mejorNombre = p[0];
      }
      line = reader.readLine();
    }
    reader.close();
  }
  catch (IOException e) {
    e.printStackTrace();
  }
  println("Mejor media: " + mejorNombre + " (" + mejorMedia + ")");
}'''
S1['ej'].append(dict(id='s1e3', titulo='Lectura de ficheros', puntos=2.5,
  enunciado='''<p>El fichero <code>notes.csv</code> del campus tiene una línea de cabecera y, en cada línea, el nombre de un alumno y sus 5 notas separadas por comas.</p>
<p>Escribe un programa que lo lea con <code>BufferedReader</code> y escriba por consola la media de cada alumno con el formato <code>Nombre: media</code>. Al final, escribe quién tiene la mejor media. Gestiona las excepciones con <code>try</code> / <code>catch</code>.</p>''',
  datos=[('notes.csv', NOTES_CSV)],
  solucion=S1_E3,
  criterios=[('createReader() y try / catch (IOException e)', 0.5),
             ('Se salta la cabecera (un readLine() antes del bucle)', 0.25),
             ('Bucle while (line != null) con readLine() al final', 0.5),
             ("split(line, ',') y conversión con float()", 0.5),
             ('Media correcta de las 5 notas', 0.25),
             ('Búsqueda de la mejor media guardando el nombre', 0.5)],
  prueba=dict(sketch=S1_E3.replace('println("Mejor media: " + mejorNombre + " (" + mejorMedia + ")");\n}',
                                  'println("Mejor media: " + mejorNombre + " (" + mejorMedia + ")");\n  exit();\n}'),
              datos=[('notes.csv', NOTES_CSV)], salida=None)))

S1_E4 = '''Burbuja[] burbujas = new Burbuja[20];

void setup() {
  size(400, 400);
  for (int i = 0; i < burbujas.length; i++) {
    burbujas[i] = new Burbuja(random(width), random(height), random(20, 60));
  }
}

void draw() {
  background(255);
  for (int i = 0; i < burbujas.length; i++) {
    burbujas[i].subir();
    burbujas[i].mostrar();
  }
}

void mousePressed() {
  int cuantas = 0;
  for (int i = 0; i < burbujas.length; i++) {
    if (burbujas[i].contiene(mouseX, mouseY)) {
      cuantas++;
    }
  }
  println("Burbujas bajo el ratón: " + cuantas);
}

class Burbuja {
  float x, y, diametro, velocidad;

  Burbuja(float x_, float y_, float d_) {
    x = x_;
    y = y_;
    diametro = d_;
    velocidad = random(1, 3);
  }

  void subir() {
    y = y - velocidad;
    if (y < -diametro / 2) {        // ha salido por arriba
      y = height + diametro / 2;    // vuelve a entrar por abajo
    }
  }

  void mostrar() {
    stroke(0, 100, 200);
    fill(0, 150, 255, 80);
    circle(x, y, diametro);
  }

  boolean contiene(float px, float py) {
    return dist(px, py, x, y) < diametro / 2;
  }

  float getDiametro() {
    return diametro;
  }
}'''
S1['ej'].append(dict(id='s1e4', titulo='Programación orientada a objetos', puntos=3,
  enunciado='''<p>Crea la clase <code>Burbuja</code>, con los atributos <code>x</code>, <code>y</code>, <code>diametro</code> y <code>velocidad</code> (todos <code>float</code>).</p>
<p><b>a) (0,75 p)</b> Un constructor <code>Burbuja(float x_, float y_, float d_)</code> que guarde la posición y el diámetro y dé a <code>velocidad</code> un valor aleatorio entre 1 y 3.</p>
<p><b>b) (1,25 p)</b> Los métodos <code>subir()</code> (la burbuja sube <code>velocidad</code> píxeles; si sale por arriba, vuelve a entrar por abajo), <code>mostrar()</code>, <code>boolean contiene(float px, float py)</code> (dice si el punto está dentro de la burbuja) y el getter <code>getDiametro()</code>.</p>
<p><b>c) (1 p)</b> Un programa con un array de 20 burbujas, con posición aleatoria y diámetro entre 20 y 60, que las suba y las dibuje en cada frame. Al hacer clic, escribe por consola cuántas burbujas hay bajo el ratón.</p>''',
  solucion=S1_E4,
  criterios=[('a) Constructor con el nombre de la clase, sin tipo, guardando los parámetros', 0.5),
             ('a) velocidad = random(1, 3)', 0.25),
             ('b) subir() con la vuelta por abajo', 0.5),
             ('b) mostrar()', 0.25),
             ('b) contiene() devuelve boolean con dist() < diametro / 2', 0.25),
             ('b) getDiametro() devuelve el atributo', 0.25),
             ('c) Array creado y cada burbuja creada con new en un for', 0.5),
             ('c) draw() recorre el array llamando a subir() y mostrar()', 0.25),
             ('c) mousePressed() cuenta con contiene()', 0.25)],
  prueba=dict(sketch=con_prueba(S1_E4, '''void probar() {
  Burbuja b = new Burbuja(100, 5, 40);
  print(b.contiene(110, 10) + " " + b.contiene(150, 5) + " " + b.getDiametro() + " ");
  b.velocidad = 30; b.subir();
  println(b.y > height);
  for (int i = 0; i < burbujas.length; i++) burbujas[i] = new Burbuja(200, 200, 50);
  mouseX = 210; mouseY = 190; mousePressed();
}'''), salida='true false 40.0 true\nBurbujas bajo el ratón: 20')))
SIMS.append(S1)

# =====================================================================================  SIMULACRO 2
S2 = dict(id='s2', titulo='Examen de prueba 2', ej=[])
S2['ej'].append(dict(id='s2e1', titulo='Funciones', puntos=2,
  enunciado='''<p><b>a) (1,25 p)</b> Escribe la función <code>boolean esCapicua3(int n)</code>, que devuelve <code>true</code> si <code>n</code> tiene tres cifras y la primera es igual a la última. Úsala en <code>setup()</code> para escribir, para cada número de <code>{121, 484, 123, 909, 77, 1991}</code>, una línea como <code>121: true</code>.</p>
<p><b>b) (0,75 p)</b> ¿Qué sale por consola?</p>''',
  codigo='''int a = 1;

void setup() {
  int b = doble(a);
  a = a + 10;
  println(a + " " + b);
  println(doble(b));
}

int doble(int a) {
  a = a * 2;
  return a;
}''',
  solucion='''// a)
int[] numeros = {121, 484, 123, 909, 77, 1991};

boolean esCapicua3(int n) {
  if (n < 100 || n > 999) {
    return false;              // no tiene tres cifras
  }
  int unidades = n % 10;       // última cifra
  int centenas = n / 100;      // primera cifra (división entera)
  return unidades == centenas;
}

void setup() {
  for (int i = 0; i < numeros.length; i++) {
    println(numeros[i] + ": " + esCapicua3(numeros[i]));
  }
}

// b) Por consola sale:
// 11 2   (doble recibe una copia: la a global no cambia dentro de doble)
// 4''',
  criterios=[('Cabecera boolean esCapicua3(int n)', 0.25),
             ('Comprueba que tiene tres cifras', 0.25),
             ('Primera y última cifra con / y %', 0.25),
             ('Devuelve el resultado con return', 0.25),
             ('Bucle en setup() con el formato pedido', 0.25),
             ('b) Primera línea 11 2 (0,5) y segunda línea 4 (0,25)', 0.75)],
  prueba=dict(sketch='''int[] numeros = {121, 484, 123, 909, 77, 1991};
boolean esCapicua3(int n) {
  if (n < 100 || n > 999) {
    return false;
  }
  int unidades = n % 10;
  int centenas = n / 100;
  return unidades == centenas;
}
int a = 1;
int doble(int a) {
  a = a * 2;
  return a;
}
void setup() {
  for (int i = 0; i < numeros.length; i++) {
    println(numeros[i] + ": " + esCapicua3(numeros[i]));
  }
  int b = doble(a);
  a = a + 10;
  println(a + " " + b);
  println(doble(b));
  exit();
}''', salida='121: true\n484: true\n123: false\n909: true\n77: false\n1991: false\n11 2\n4')))

S2_E2 = '''int estado = 0;   // 0 verde, 1 ámbar, 2 rojo

void setup() {
  size(200, 500);
  noStroke();
}

void draw() {
  background(30);
  dibujarLuz(100, color(0, 200, 0), estado == 0);
  dibujarLuz(250, color(255, 170, 0), estado == 1);
  dibujarLuz(400, color(220, 0, 0), estado == 2);
}

void dibujarLuz(float y, color c, boolean encendida) {
  if (encendida) {
    fill(c);
  } else {
    fill(70);
  }
  circle(100, y, 120);
}

void keyPressed() {
  if (key == ' ') {
    estado = estado + 1;
    if (estado > 2) {
      estado = 0;
    }
  }
}

void mousePressed() {
  if (estado == 2 && dist(mouseX, mouseY, 100, 400) < 60) {
    estado = 0;
  }
}'''
S2['ej'].append(dict(id='s2e2', titulo='Cambio de estado', puntos=2.5,
  enunciado='''<p>Programa un semáforo en una ventana de 200 × 500 con tres estados: 0 verde, 1 ámbar y 2 rojo. Las tres luces son círculos de diámetro 120 en x = 100 y en y = 100, 250 y 400. La luz del estado actual se pinta de su color y las otras dos de gris.</p>
<ul><li>Dibuja cada luz con una función <code>dibujarLuz(float y, color c, boolean encendida)</code>.</li>
<li>La barra espaciadora avanza de estado: 0 → 1 → 2 → 0.</li>
<li>En el estado 2 (rojo), un clic dentro de la luz roja vuelve al verde.</li></ul>''',
  solucion=S2_E2,
  criterios=[('Variable de estado y draw() que llama a dibujarLuz() tres veces', 0.5),
             ('dibujarLuz() con los tres parámetros y el if del boolean', 0.75),
             ("keyPressed() con key == ' ' y vuelta de 2 a 0", 0.75),
             ('mousePressed() solo en el estado 2 y con dist() < 60', 0.5)],
  prueba=dict(sketch=con_prueba(S2_E2, '''void tecla(char k) { key = k; keyPressed(); print(estado + " "); }
void probar() {
  tecla(' '); tecla('x'); tecla(' '); tecla(' '); tecla(' ');
  mouseX = 100; mouseY = 400; mousePressed(); print(estado + " ");
  estado = 2; mouseX = 100; mouseY = 100; mousePressed(); print(estado + " ");
  mouseX = 110; mouseY = 390; mousePressed(); println(estado);
}'''), salida='1 1 2 0 1 1 2 0')))

S2_E3 = '''void setup() {
  size(420, 420);
  background(255);
  String[] lineas = loadStrings("puntos.txt");
  int maxX = -1;
  int posMax = -1;
  float xAnt = 0, yAnt = 0;
  for (int i = 0; i < lineas.length; i++) {
    String[] p = split(lineas[i], TAB);
    int x = int(p[0]);
    int y = int(p[1]);
    fill(0);
    circle(x, y, 10);
    if (i > 0) {
      line(xAnt, yAnt, x, y);   // une con el punto anterior
    }
    xAnt = x;
    yAnt = y;
    if (x > maxX) {
      maxX = x;
      posMax = i;
    }
  }
  println("x máxima: " + maxX + " (posición " + posMax + ")");
}

// Teoría: loadStrings() carga todo el fichero de golpe en un String[]
// (no pide try/catch); BufferedReader lee de una línea en una con
// readLine() y necesita try/catch (IOException).'''
S2['ej'].append(dict(id='s2e3', titulo='Lectura de ficheros', puntos=2.5,
  enunciado='''<p>El fichero <code>puntos.txt</code> tiene en cada línea una coordenada x y una y separadas por un tabulador, como el <code>positions.txt</code> del campus.</p>
<p><b>a) (2 p)</b> Léelo con <code>loadStrings()</code>. Dibuja un círculo de diámetro 10 en cada punto, une cada punto con el anterior con una línea y escribe por consola la x más grande y en qué posición del array está.</p>
<p><b>b) (0,5 p)</b> ¿Qué diferencia hay entre leer con <code>loadStrings()</code> y con <code>BufferedReader</code>?</p>''',
  datos=[('puntos.txt', PUNTOS_TXT)],
  solucion=S2_E3,
  criterios=[('loadStrings() y bucle for sobre las líneas', 0.25),
             ('split(…, TAB) en cada línea', 0.25),
             ('Conversión con int()', 0.25),
             ('Círculo en cada punto y línea con el anterior', 0.5),
             ('Búsqueda del máximo guardando la posición', 0.5),
             ('Escribe el resultado por consola', 0.25),
             ('b) Todo de golpe frente a línea a línea (y el try / catch)', 0.5)],
  prueba=dict(sketch=S2_E3.split('// Teoría')[0].replace('println("x máxima: " + maxX + " (posición " + posMax + ")");\n}',
                                                          'println("x máxima: " + maxX + " (posición " + posMax + ")");\n  exit();\n}'),
              datos=[('puntos.txt', PUNTOS_TXT)], salida='x máxima: 380 (posición 4)')))

S2_E4 = '''Coche[] coches = new Coche[5];

void setup() {
  size(600, 420);
  for (int i = 0; i < coches.length; i++) {
    if (i == 0) {
      coches[i] = new Coche(color(255, 0, 0), 0, 50, 2);
    } else {
      coches[i] = new Coche(0, 50 + i * 80, i);   // color aleatorio
    }
  }
}

void draw() {
  background(255);
  for (int i = 0; i < coches.length; i++) {
    coches[i].mover();
    coches[i].mostrar();
  }
}

void keyPressed() {
  for (int i = 0; i < coches.length; i++) {
    if (key == '+') {
      coches[i].setVelocidad(coches[i].getVelocidad() + 1);
    } else if (key == '-') {
      coches[i].setVelocidad(coches[i].getVelocidad() - 1);
    }
  }
}

class Coche {
  color c;
  float x, y;
  private float velocidad;

  Coche(color c_, float x_, float y_, float v_) {
    c = c_;
    x = x_;
    y = y_;
    setVelocidad(v_);
  }

  Coche(float x_, float y_, float v_) {
    c = color(random(255), random(255), random(255));
    x = x_;
    y = y_;
    setVelocidad(v_);
  }

  void mover() {
    x = x + velocidad;
    if (x > width) {
      x = 0;
    } else if (x < 0) {
      x = width;
    }
  }

  void mostrar() {
    fill(c);
    rectMode(CENTER);
    rect(x, y, 40, 20);
  }

  float getVelocidad() {
    return velocidad;
  }

  void setVelocidad(float v) {
    if (v >= -5 && v <= 5) {   // fuera del rango no cambia
      velocidad = v;
    }
  }
}'''
S2['ej'].append(dict(id='s2e4', titulo='Programación orientada a objetos', puntos=3,
  enunciado='''<p>Crea la clase <code>Coche</code> (a partir del <code>Car</code> de clase) con un color <code>c</code>, una posición <code>x</code> e <code>y</code> y una <code>velocidad</code> privada (<code>private</code>).</p>
<p><b>a) (1 p)</b> Dos constructores: uno que recibe color, x, y y velocidad, y otro que no recibe el color y lo genera al azar.</p>
<p><b>b) (1 p)</b> Los métodos <code>mover()</code> (avanza y, si sale por un lado, entra por el otro), <code>mostrar()</code>, el getter <code>getVelocidad()</code> y el setter <code>setVelocidad(float v)</code>, que solo acepta valores entre -5 y 5 (fuera de ese rango no cambia nada).</p>
<p><b>c) (1 p)</b> Un programa con 5 coches en filas distintas. Las teclas <code>+</code> y <code>-</code> suben y bajan 1 la velocidad de todos, usando el getter y el setter.</p>''',
  solucion=S2_E4,
  criterios=[('a) Constructor con 4 parámetros', 0.5),
             ('a) Segundo constructor con color aleatorio', 0.5),
             ('b) mover() con las dos vueltas', 0.25),
             ('b) mostrar()', 0.25),
             ('b) Getter y setter con la comprobación del rango', 0.5),
             ('c) Array de 5 coches creados con new', 0.5),
             ('c) keyPressed() cambia todas las velocidades con getVelocidad() y setVelocidad()', 0.5)],
  prueba=dict(sketch=con_prueba(S2_E4, '''void probar() {
  Coche k = new Coche(0, 0, 3);
  k.setVelocidad(10); print(k.getVelocidad() + " ");
  k.setVelocidad(-4); print(k.getVelocidad() + " ");
  k.x = 1; k.mover(); print(k.x + " ");
  key = '+'; keyPressed(); keyPressed(); keyPressed(); keyPressed();
  println(coches[0].getVelocidad() + " " + coches[4].getVelocidad());
}'''), salida='3.0 -4.0 600.0 5.0 5.0')))
SIMS.append(S2)

# =====================================================================================  SIMULACRO 3
S3 = dict(id='s3', titulo='Examen de prueba 3', ej=[])
S3['ej'].append(dict(id='s3e1', titulo='Funciones', puntos=2,
  enunciado='''<p><b>a) (1,25 p)</b> Escribe la función <code>int[] invertir(int[] v)</code>, que devuelve un array <b>nuevo</b> con los elementos de <code>v</code> al revés, sin modificar <code>v</code>. Con <code>{1, 2, 3, 4}</code> devuelve <code>{4, 3, 2, 1}</code>.</p>
<p><b>b) (0,75 p)</b> ¿Qué sale por consola? Explica por qué.</p>''',
  codigo='''int n = 5;
int[] v = {5};

void setup() {
  cambia(n, v);
  println(n + " " + v[0]);
}

void cambia(int a, int[] b) {
  a = a * 2;
  b[0] = b[0] * 2;
}''',
  solucion='''// a)
int[] invertir(int[] v) {
  int[] r = new int[v.length];
  for (int i = 0; i < v.length; i++) {
    r[i] = v[v.length - 1 - i];
  }
  return r;
}

// b) Sale: 5 10
// El int se pasa como copia: cambiar a no toca n.
// El array no se copia: b y v son el mismo array, así que v[0] pasa a 10.''',
  criterios=[('Cabecera que devuelve int[]', 0.25),
             ('Crea un array nuevo del mismo tamaño', 0.25),
             ('Índice al revés: v.length - 1 - i', 0.5),
             ('return del array nuevo, sin tocar v', 0.25),
             ('b) Resultado 5 10 (0,25) y explicación copia frente a array (0,5)', 0.75)],
  prueba=dict(sketch='''int[] invertir(int[] v) {
  int[] r = new int[v.length];
  for (int i = 0; i < v.length; i++) {
    r[i] = v[v.length - 1 - i];
  }
  return r;
}
int n = 5;
int[] v = {5};
void cambia(int a, int[] b) {
  a = a * 2;
  b[0] = b[0] * 2;
}
void setup() {
  int[] x = {1, 2, 3, 4};
  int[] y = invertir(x);
  println(join(str(y), " ") + " | " + join(str(x), " "));
  cambia(n, v);
  println(n + " " + v[0]);
  exit();
}''', salida='4 3 2 1 | 1 2 3 4\n5 10')))

S3_E2 = '''int estado = 0;   // 0 menú, 1 juego, 2 ayuda

void setup() {
  size(400, 400);
  textAlign(CENTER, CENTER);
  textSize(24);
}

void draw() {
  background(240);
  if (estado == 0) {
    pantallaMenu();
  } else if (estado == 1) {
    pantallaJuego();
  } else if (estado == 2) {
    pantallaAyuda();
  }
}

void pantallaMenu() {
  fill(0, 120, 255);
  rect(100, 150, 200, 60);
  rect(100, 250, 200, 60);
  fill(255);
  text("Jugar", 200, 180);
  text("Ayuda", 200, 280);
}

void pantallaJuego() {
  fill(255, 80, 0);
  circle(mouseX, mouseY, 40);
}

void pantallaAyuda() {
  fill(0);
  text("Pulsa M para volver", 200, 200);
}

boolean dentro(float x, float y, float w, float h) {
  return mouseX > x && mouseX < x + w && mouseY > y && mouseY < y + h;
}

void mouseClicked() {
  if (estado == 0) {
    if (dentro(100, 150, 200, 60)) {
      estado = 1;
    } else if (dentro(100, 250, 200, 60)) {
      estado = 2;
    }
  }
}

void keyPressed() {
  if ((estado == 1 || estado == 2) && (key == 'm' || key == 'M')) {
    estado = 0;
  }
}'''
S3['ej'].append(dict(id='s3e2', titulo='Cambio de estado', puntos=2.5,
  enunciado='''<p>Haz un programa de 400 × 400 con tres pantallas:</p>
<ul><li><b>0, menú:</b> dos botones (rectángulos de 200 × 60 con la esquina en (100, 150) y en (100, 250)) con los textos «Jugar» y «Ayuda».</li>
<li><b>1, juego:</b> un círculo que sigue al ratón.</li>
<li><b>2, ayuda:</b> el texto «Pulsa M para volver».</li></ul>
<p>En el menú, un clic en un botón lleva a su pantalla. En el juego y en la ayuda, la tecla <code>m</code> o <code>M</code> vuelve al menú. Escribe una función <code>boolean dentro(float x, float y, float w, float h)</code> que diga si el ratón está dentro de un rectángulo, y úsala para los botones.</p>''',
  solucion=S3_E2,
  criterios=[('draw() con las tres pantallas, cada una en su función', 0.75),
             ('Función dentro() con retorno boolean y las 4 condiciones', 0.75),
             ('mouseClicked() solo en el menú, usando dentro()', 0.5),
             ("keyPressed() vuelve al menú con 'm' o 'M'", 0.5)],
  prueba=dict(sketch=con_prueba(S3_E2, '''void clic(int x, int y) { mouseX = x; mouseY = y; mouseClicked(); print(estado + " "); }
void probar() {
  clic(50, 50); clic(150, 280); clic(150, 180);
  key = 'm'; keyPressed(); print(estado + " ");
  clic(150, 180); key = 'x'; keyPressed(); print(estado + " ");
  key = 'M'; keyPressed(); println(estado);
}'''), salida='0 2 2 0 1 1 0')))

S3_E3 = '''BufferedReader reader;
String line;
int dia = 0;
float sumaMax = 0;
int mayorAmplitud = -1;
String diaMayor = "";

void setup() {
  size(420, 300);
  background(255);
  reader = createReader("temperaturas.txt");
}

void draw() {
  try {
    line = reader.readLine();
  } catch (IOException e) {
    e.printStackTrace();
    line = null;
  }
  if (line == null) {
    println("Media de las máximas: " + sumaMax / dia);
    println("Mayor amplitud: " + diaMayor + " (" + mayorAmplitud + ")");
    noLoop();                    // el fichero se ha acabado
  } else {
    String[] p = split(line, TAB);
    int tMin = int(p[1]);
    int tMax = int(p[2]);
    fill(255, 120, 0);
    rect(20 + dia * 55, height - tMax * 12, 40, tMax * 12);
    sumaMax = sumaMax + tMax;
    if (tMax - tMin > mayorAmplitud) {
      mayorAmplitud = tMax - tMin;
      diaMayor = p[0];
    }
    dia++;
  }
}'''
S3['ej'].append(dict(id='s3e3', titulo='Lectura de ficheros', puntos=2.5,
  enunciado='''<p>El fichero <code>temperaturas.txt</code> tiene, en cada línea, el día, la mínima y la máxima, separados por tabuladores.</p>
<p>Como en el problema 17 del Tema 6, léelo con <code>BufferedReader</code> <b>una línea en cada frame</b> de <code>draw()</code>. Por cada día, dibuja una barra de altura proporcional a la máxima. Cuando se acabe el fichero, escribe la media de las máximas y el día con más diferencia entre máxima y mínima, y para <code>draw()</code>.</p>''',
  datos=[('temperaturas.txt', TEMPS_TXT)],
  solucion=S3_E3,
  criterios=[('Canal global, createReader() en setup()', 0.25),
             ('readLine() dentro de try / catch en draw()', 0.5),
             ('Detecta el final (null) y para con noLoop()', 0.5),
             ('split(…, TAB) e int()', 0.25),
             ('Barra de altura proporcional a la máxima', 0.25),
             ('Media de las máximas', 0.25),
             ('Búsqueda del día con mayor amplitud', 0.5)],
  prueba=dict(sketch=S3_E3.replace('    noLoop();                    // el fichero se ha acabado', '    noLoop();\n    exit();'),
              datos=[('temperaturas.txt', TEMPS_TXT)], salida='Media de las máximas: 13.571428\nMayor amplitud: Jue (11)')))

S3_E4 = '''Agente agente;
Comida[] comidas = new Comida[30];

void setup() {
  size(500, 500);
  agente = new Agente(width / 2, height / 2);
  for (int i = 0; i < comidas.length; i++) {
    comidas[i] = new Comida(random(width), random(height));
  }
}

void draw() {
  background(255);
  int k = agente.masCercana(comidas);   // índice de la comida más cercana
  agente.irHacia(comidas[k].x, comidas[k].y);
  agente.comer(comidas[k]);
  for (int i = 0; i < comidas.length; i++) {
    comidas[i].mostrar();
  }
  agente.mostrar();
}

class Comida {
  float x, y;

  Comida(float x_, float y_) {
    x = x_;
    y = y_;
  }

  void mostrar() {
    noStroke();
    fill(0, 180, 0);
    circle(x, y, 8);
  }
}

class Agente {
  float x, y;
  int salud;

  Agente(float x_, float y_) {
    x = x_;
    y = y_;
    salud = 100;
  }

  void irHacia(float tx, float ty) {
    x = x + (tx - x) * 0.05;
    y = y + (ty - y) * 0.05;
  }

  int masCercana(Comida[] cs) {
    int mejor = 0;
    float record = dist(x, y, cs[0].x, cs[0].y);
    for (int i = 1; i < cs.length; i++) {
      float d = dist(x, y, cs[i].x, cs[i].y);
      if (d < record) {
        record = d;
        mejor = i;
      }
    }
    return mejor;
  }

  void comer(Comida c) {
    if (dist(x, y, c.x, c.y) < 10) {
      salud = salud + 10;
      c.x = random(width);     // la comida reaparece en otro sitio
      c.y = random(height);
    }
  }

  void mostrar() {
    fill(255, 0, 0);
    circle(x, y, 20);
  }
}'''
S3['ej'].append(dict(id='s3e4', titulo='Programación orientada a objetos', puntos=3,
  enunciado='''<p>Basado en el Proyecto 2, sin vectores. Crea dos clases:</p>
<ul><li><code>Comida</code>: posición <code>x</code>, <code>y</code>, constructor con la posición y <code>mostrar()</code> (un círculo verde).</li>
<li><code>Agente</code>: posición y <code>salud</code> (empieza en 100), con los métodos:
<ul><li><code>irHacia(float tx, float ty)</code>, que avanza un 5 % de la distancia que le falta en x y en y;</li>
<li><code>int masCercana(Comida[] cs)</code>, que devuelve la posición en el array de la comida más cercana;</li>
<li><code>comer(Comida c)</code>, que, si la comida está a menos de 10 píxeles, suma 10 de salud y mueve la comida a otro sitio al azar;</li>
<li><code>mostrar()</code>.</li></ul></li></ul>
<p>En <code>draw()</code>, el agente va hacia la comida más cercana de un array de 30 y se la come.</p>''',
  solucion=S3_E4,
  criterios=[('Clase Comida con constructor y mostrar()', 0.5),
             ('Clase Agente: atributos y constructor (salud = 100)', 0.5),
             ('irHacia() con el 5 % de la distancia', 0.25),
             ('masCercana(): búsqueda del mínimo devolviendo el índice', 0.75),
             ('comer() con dist() < 10, salud += 10 y recolocar la comida', 0.5),
             ('Programa: array de 30 comidas creadas con new y draw() que las usa', 0.5)],
  prueba=dict(sketch=con_prueba(S3_E4, '''void probar() {
  Agente a = new Agente(100, 100);
  Comida[] cs = {new Comida(300, 300), new Comida(110, 90), new Comida(105, 130), new Comida(50, 100)};
  print(a.masCercana(cs) + " ");
  a.irHacia(200, 100); print(a.x + " ");
  a.x = 110; a.y = 92; a.comer(cs[1]); println(a.salud + " " + (cs[1].x != 110 || cs[1].y != 90));
}'''), salida='1 105.0 110 true')))
SIMS.append(S3)
