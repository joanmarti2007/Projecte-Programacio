# -*- coding: utf-8 -*-
# Tres exámenes de prueba del FINAL: dos ejercicios nuevos del Bloque 1 (con funciones) y
# dos del Bloque 2 (ficheros y objetos) recombinados de los exámenes de prueba del parcial 2.
import copy
from simulacros import SIMS as P2, con_prueba

E = {e['id']: e for S in P2 for e in S['ej']}
S1E3_SALIDA = "Joan: 3.6\nPere: 6.6\nAnna: 7.6\nJofre: 2.6\nArnau: 8.2\nCarles: 3.4\nJoana: 5.4\nAina: 5.8\nJúlia: 9.2\nTeresa: 2.2\nMejor media: Júlia (9.2)"

def reuse(src_id, new_id):
    e = copy.deepcopy(E[src_id]); e['id'] = new_id; e['origen'] = src_id
    if src_id == 's1e3' and not e['prueba'].get('salida'):
        e['prueba']['salida'] = S1E3_SALIDA
    return e

NEW = []

# ============================================================ FINAL 1
F1E1_SOL = '''// a) Por consola sale:
// 2 4 6 8
// 3

// b)
void setup() {
  int[] temps = {-3, 8, 15, 30, 24};
  for (int i = 0; i < temps.length; i++) {
    println(temps[i] + ": " + clasifica(temps[i]));
  }
}

String clasifica(int t) {
  if (t < 0) {
    return "Helada";
  } else if (t < 15) {
    return "Frío";
  } else if (t < 25) {
    return "Templado";
  } else {
    return "Calor";
  }
}'''
F1E1 = dict(id='f1e1', titulo='Condicionales y bucles', puntos=2,
  enunciado='''<p><b>a) (0,75 p)</b> ¿Qué sale por consola?</p>''',
  codigo='''int n = 0;
for (int i = 1; i <= 9; i++) {
  if (i % 2 == 0) {
    print(i + " ");
  } else if (i > 6) {
    n++;
  }
}
println();
println(n + 1);''',
  enunciado2='''<p><b>b) (1,25 p)</b> Escribe la función <code>clasifica</code>, que recibe una temperatura entera y <b>devuelve</b> un String: «Helada» si es menor que 0, «Frío» de 0 a 14, «Templado» de 15 a 24 y «Calor» a partir de 25. En <code>setup()</code>, recorre el array <code>{-3, 8, 15, 30, 24}</code> y escribe cada temperatura con su clase (<code>-3: Helada</code>…).</p>''',
  solucion=F1E1_SOL,
  criterios=[('a) Primera línea: 2 4 6 8 (los pares)', 0.5), ('a) Segunda línea: 3 (n cuenta el 7 y el 9, más 1)', 0.25),
             ('b) Cabecera String clasifica(int t) y return en cada rama', 0.25),
             ('b) Cadena if / else if / else con los límites correctos (0, 15, 25)', 0.5),
             ('b) Bucle for sobre el array con length y la llamada a la función', 0.5)],
  prueba=dict(sketch='''void setup() {
  int n = 0;
  for (int i = 1; i <= 9; i++) {
    if (i % 2 == 0) {
      print(i + " ");
    } else if (i > 6) {
      n++;
    }
  }
  println();
  println(n + 1);
  setupB();
  exit();
}
''' + F1E1_SOL.split('// b)\n')[1].replace('void setup() {', 'void setupB() {'),
  salida='2 4 6 8\n3\n-3: Helada\n8: Frío\n15: Templado\n30: Calor\n24: Templado'))
NEW.append(F1E1)

F1E2_SOL = '''int[][] tabla(int n) {
  int[][] m = new int[n][n];
  for (int f = 0; f < n; f++) {
    for (int c = 0; c < n; c++) {
      m[f][c] = (f + 1) * (c + 1);
    }
  }
  return m;
}

int sumaDiagonal(int[][] m) {
  int s = 0;
  for (int i = 0; i < m.length; i++) {
    s = s + m[i][i];
  }
  return s;
}

void setup() {
  int[][] t = tabla(4);
  for (int f = 0; f < t.length; f++) {
    for (int c = 0; c < t[f].length; c++) {
      print(t[f][c] + "\\t");
    }
    println();
  }
  println("Diagonal: " + sumaDiagonal(t));
}'''
F1E2 = dict(id='f1e2', titulo='Matrices y funciones', puntos=2.5,
  enunciado='''<p><b>a) (1 p)</b> Escribe la función <code>tabla</code>, que recibe un entero <code>n</code> y <b>devuelve</b> una matriz n × n con la tabla de multiplicar: la casilla de la fila <code>f</code> y la columna <code>c</code> vale (f + 1) · (c + 1).</p>
<p><b>b) (0,75 p)</b> Escribe la función <code>sumaDiagonal</code>, que recibe una matriz cuadrada y devuelve la suma de su diagonal principal.</p>
<p><b>c) (0,75 p)</b> En <code>setup()</code>, crea la tabla de 4, escríbela por consola fila a fila (separando con tabuladores) y escribe la suma de la diagonal. Con n = 4 la diagonal es 1 + 4 + 9 + 16 = 30.</p>''',
  solucion=F1E2_SOL,
  criterios=[('a) Cabecera int[][] tabla(int n) y new int[n][n]', 0.25), ('a) Dos for anidados y la fórmula (f + 1) * (c + 1)', 0.5), ('a) return m', 0.25),
             ('b) Un solo bucle con m[i][i] y return', 0.75),
             ('c) Recorrido fila a fila con println() al final de cada fila', 0.5), ('c) Llamadas a las dos funciones', 0.25)],
  prueba=dict(sketch=con_prueba(F1E2_SOL, 'void probar() { println(sumaDiagonal(tabla(1)) + " " + sumaDiagonal(tabla(3))); }'),
  salida='1\t2\t3\t4\n2\t4\t6\t8\n3\t6\t9\t12\n4\t8\t12\t16\nDiagonal: 30\n1 14'))
NEW.append(F1E2)

# ============================================================ FINAL 2
F2E1_SOL = '''// a) Por consola sale:
// B
// C
// 7

// b)
void setup() {
  int i = 1, cuantos = 0, suma = 0;
  while (i <= 50) {
    if (i % 3 == 0 && i % 2 != 0) {
      cuantos++;
      suma += i;
    }
    i++;
  }
  println(cuantos + " números, suma " + suma);
}'''
F2E1 = dict(id='f2e1', titulo='Switch, while y expresiones', puntos=2,
  enunciado='''<p><b>a) (0,75 p)</b> ¿Qué sale por consola?</p>''',
  codigo='''int x = 17;
switch (x % 4) {
  case 0:
    println("A");
    break;
  case 1:
    println("B");
  case 2:
    println("C");
    break;
  default:
    println("D");
}
println(x / 2 - 1);''',
  enunciado2='''<p><b>b) (1,25 p)</b> Con un bucle <code>while</code>, cuenta cuántos números del 1 al 50 son múltiplos de 3 e impares, y súmalos. Escribe el resultado con el formato <code>N números, suma S</code>.</p>''',
  solucion=F2E1_SOL,
  criterios=[('a) B y C (17 % 4 = 1 y al case 1 le falta el break)', 0.5), ('a) 7 (17 / 2 es división entera: 8, menos 1)', 0.25),
             ('b) while con contador que avanza (i++) y condición de salida correcta', 0.5),
             ('b) Condición con % y && (múltiplo de 3 e impar)', 0.5),
             ('b) Contador, acumulador y println con el formato', 0.25)],
  prueba=dict(sketch='''void setup() {
  int x = 17;
  switch (x % 4) {
    case 0:
      println("A");
      break;
    case 1:
      println("B");
    case 2:
      println("C");
      break;
    default:
      println("D");
  }
  println(x / 2 - 1);
  setupB();
  exit();
}
''' + F2E1_SOL.split('// b)\n')[1].replace('void setup() {', 'void setupB() {'),
  salida='B\nC\n7\n8 números, suma 192'))
NEW.append(F2E1)

F2E2_SOL = '''float[][] notas = {
  {6.5, 7, 8},
  {4, 3.5, 5},
  {9, 8.5, 10},
  {5, 6, 4.5}
};
String[] nombres = {"Aina", "Pol", "Júlia", "Marc"};

float mediaFila(float[][] m, int f) {
  float s = 0;
  for (int c = 0; c < m[f].length; c++) {
    s = s + m[f][c];
  }
  return s / m[f].length;
}

void setup() {
  int mejor = 0;
  for (int f = 0; f < notas.length; f++) {
    float media = mediaFila(notas, f);
    if (media >= 5) {
      println(nombres[f] + ": " + media + " aprobado");
    } else {
      println(nombres[f] + ": " + media + " suspendido");
    }
    if (media > mediaFila(notas, mejor)) {
      mejor = f;
    }
  }
  println("Mejor: " + nombres[mejor]);
}'''
F2E2 = dict(id='f2e2', titulo='Matrices, arrays y funciones', puntos=2.5,
  enunciado='''<p>Tienes la matriz <code>notas</code> (una fila por alumno, una columna por examen) y el array <code>nombres</code>:</p>''',
  codigo='''float[][] notas = {
  {6.5, 7, 8},
  {4, 3.5, 5},
  {9, 8.5, 10},
  {5, 6, 4.5}
};
String[] nombres = {"Aina", "Pol", "Júlia", "Marc"};''',
  enunciado2='''<p><b>a) (1 p)</b> Escribe la función <code>mediaFila</code>, que recibe la matriz y un número de fila y <b>devuelve</b> la media de esa fila.</p>
<p><b>b) (1,5 p)</b> En <code>setup()</code>, escribe para cada alumno su media y si está aprobado (media ≥ 5) o suspendido, por ejemplo <code>Pol: 4.1666665 suspendido</code>. Al final, escribe el nombre del alumno con la mejor media.</p>''',
  solucion=F2E2_SOL,
  criterios=[('a) Cabecera float mediaFila(float[][] m, int f)', 0.25), ('a) Recorre las columnas de la fila f con m[f].length', 0.5), ('a) Devuelve suma / número de columnas', 0.25),
             ('b) Bucle por las filas con notas.length y la llamada a mediaFila', 0.5),
             ('b) if / else aprobado o suspendido con el nombre del mismo índice', 0.5),
             ('b) Búsqueda del máximo guardando la posición', 0.5)],
  prueba=dict(sketch=F2E2_SOL + '\n', salida='Aina: 7.1666665 aprobado\nPol: 4.1666665 suspendido\nJúlia: 9.166667 aprobado\nMarc: 5.1666665 aprobado\nMejor: Júlia'))
NEW.append(F2E2)

# ============================================================ FINAL 3
F3E1_SOL = '''// a) Por consola sale:
// 1
// 1 2
// 1 2 3
// 10

// b)
void setup() {
  size(500, 500);
  background(255);
  noStroke();
  for (int f = 0; f < 5; f++) {
    for (int c = 0; c < 5; c++) {
      if (f == c) {
        fill(245, 78, 0);     // diagonal: naranja
      } else {
        fill(200);            // el resto: gris
      }
      ellipse(50 + c * 100, 50 + f * 100, 80, 80);
    }
  }
}'''
F3E1 = dict(id='f3e1', titulo='Bucles anidados y dibujo', puntos=2,
  enunciado='''<p><b>a) (0,75 p)</b> ¿Qué sale por consola?</p>''',
  codigo='''int total = 0;
for (int i = 1; i <= 3; i++) {
  for (int j = 1; j <= i; j++) {
    print(j);
    if (j < i) {
      print(" ");
    }
    total += j;
  }
  println();
}
println(total);''',
  enunciado2='''<p><b>b) (1,25 p)</b> En una ventana de 500 × 500 con fondo blanco, dibuja una cuadrícula de 5 × 5 círculos de diámetro 80, sin borde, cada uno centrado en su celda de 100 × 100. Los círculos de la diagonal (fila igual a columna) son naranjas (245, 78, 0) y el resto grises (200).</p>''',
  solucion=F3E1_SOL,
  criterios=[('a) El triángulo 1 / 1 2 / 1 2 3', 0.5), ('a) total = 10 (1 + 1+2 + 1+2+3)', 0.25),
             ('b) size, background y noStroke', 0.25), ('b) Dos for anidados de 5 vueltas', 0.25),
             ('b) Centro 50 + c * 100, 50 + f * 100', 0.5), ('b) if (f == c) con los dos fill', 0.25)],
  prueba=dict(sketch=con_prueba(F3E1_SOL.split('// b)\n')[1], '''void probar() {
  int total = 0;
  for (int i = 1; i <= 3; i++) {
    for (int j = 1; j <= i; j++) {
      print(j);
      if (j < i) {
        print(" ");
      }
      total += j;
    }
    println();
  }
  println(total);
  loadPixels();
  println(hex(get(250, 250), 6) + " " + hex(get(150, 250), 6) + " " + hex(get(100, 100), 6));
}'''), salida='1\n1 2\n1 2 3\n10\nF54E00 C8C8C8 FFFFFF'))
NEW.append(F3E1)

F3E2_SOL = '''int[] ventas = {40, 75, 120, 60, 95, 30, 110, 140, 85, 50};

int posMax(int[] v) {
  int pos = 0;
  for (int i = 1; i < v.length; i++) {
    if (v[i] > v[pos]) {
      pos = i;
    }
  }
  return pos;
}

void setup() {
  size(500, 300);
  background(255);
  noStroke();
  int m = posMax(ventas);
  for (int i = 0; i < ventas.length; i++) {
    if (i == m) {
      fill(245, 78, 0);
    } else {
      fill(150);
    }
    float h = ventas[i] * 2;
    rect(i * 50 + 5, height - h, 40, h);
  }
  println("Máximo: " + ventas[m] + " en la posición " + m);
}'''
F3E2 = dict(id='f3e2', titulo='Arrays, funciones y dibujo', puntos=2.5,
  enunciado='''<p>Tienes las ventas de 10 días: <code>int[] ventas = {40, 75, 120, 60, 95, 30, 110, 140, 85, 50};</code></p>
<p><b>a) (1 p)</b> Escribe la función <code>posMax</code>, que recibe un array de enteros y <b>devuelve la posición</b> del valor más grande.</p>
<p><b>b) (1,5 p)</b> En una ventana de 500 × 300 con fondo blanco, dibuja un gráfico de barras: una barra por día, de 40 px de ancho, separadas 50 px (la primera en x = 5), apoyadas en el borde de abajo y de altura <code>ventas[i] * 2</code>. La barra del máximo es naranja (245, 78, 0) y las demás grises (150). Escribe por consola el máximo y su posición.</p>''',
  solucion=F3E2_SOL,
  criterios=[('a) Cabecera int posMax(int[] v) y return de la posición', 0.25), ('a) Empieza en la posición 0 y compara desde la 1', 0.25), ('a) Guarda la posición (no el valor) al encontrar uno mayor', 0.5),
             ('b) Bucle con ventas.length y la llamada a posMax fuera del bucle', 0.5),
             ('b) rect con y = height - h (la barra crece hacia arriba)', 0.5),
             ('b) Color distinto para la barra del máximo', 0.5)],
  prueba=dict(sketch=con_prueba(F3E2_SOL, '''void probar() {
  loadPixels();
  println(hex(get(375, 290), 6) + " " + hex(get(25, 290), 6) + " " + hex(get(25, 100), 6));
}'''), salida='Máximo: 140 en la posición 7\nF54E00 969696 FFFFFF'))
NEW.append(F3E2)

# ============================================================ Composición
def ej(e):
    e = dict(e)
    if 'enunciado2' in e:
        e['enunciado'] = e['enunciado']; e['despues'] = e.pop('enunciado2')
    return e

FINALS = [
  dict(id='f1', titulo='Examen final de prueba 1', ej=[ej(F1E1), ej(F1E2), reuse('s2e3', 'f1e3'), reuse('s3e4', 'f1e4')]),
  dict(id='f2', titulo='Examen final de prueba 2', ej=[ej(F2E1), ej(F2E2), reuse('s3e3', 'f2e3'), reuse('s1e4', 'f2e4')]),
  dict(id='f3', titulo='Examen final de prueba 3', ej=[ej(F3E1), ej(F3E2), reuse('s1e3', 'f3e3'), reuse('s2e4', 'f3e4')]),
]
