# -*- coding: utf-8 -*-
# Banco de preguntas de autoevaluación (Bloque 2). Las de "¿qué sale por consola?"
# llevan `run` (sketch completo) y se verifican con Processing (pde2java.py).
# t: fun (funciones y parámetros) · ret (retorno) · est (cambio de estado y eventos)
#    fic (ficheros: entrada y salida) · poo (objetos) · bus (esquemas de búsqueda)

Q = []
def q(id, t, pregunta, o, a, e, code=None, run=None):
    Q.append(dict(id=id, t=t, q=pregunta, code=code, o=o, a=a, e=e, run=run))

# ------------------------------------------------------------------ FUNCIONES
q('fun01', 'fun', '¿Qué indica la palabra <code>void</code> en <code>void dibujarCasa()</code>?',
  ['Que la función no devuelve ningún valor', 'Que la función no tiene parámetros',
   'Que la función solo se ejecuta una vez', 'Que la función está vacía'], 0,
  'En la cabecera, antes del nombre, va el tipo de lo que devuelve la función. <code>void</code> significa «no devuelve nada». Que no tenga parámetros lo dicen los paréntesis vacíos, no el <code>void</code>.')

q('fun02', 'fun', '¿Qué sale por consola?',
  ['9\n7\n16', '4 5\n1 6\n7 9', '45\n16\n79', 'Error: falta return'], 0,
  'Cada llamada copia los dos valores en <code>a</code> y <code>b</code>, suma y escribe el total: 4+5, 1+6 y 7+9. Una función <code>void</code> no necesita <code>return</code>.',
  code='void calcular(int a, int b) {\n  int total = a + b;\n  println(total);\n}\n\nvoid setup() {\n  calcular(4, 5);\n  calcular(1, 6);\n  calcular(7, 9);\n}',
  run='void calcular(int a, int b) {\n  int total = a + b;\n  println(total);\n}\nvoid setup() {\n  calcular(4, 5);\n  calcular(1, 6);\n  calcular(7, 9);\n  exit();\n}')

q('fun03', 'fun', 'Solo existe <code>void calcular(int a, int b)</code>. ¿Qué pasa con la llamada <code>calcular(7, 8, 9);</code>?',
  ['Error: no hay ninguna versión de calcular con 3 parámetros', 'Suma los tres números',
   'Ignora el 9 y suma 7 + 8', 'Suma 7 + 8 y luego 9 aparte'], 0,
  'Los argumentos de la llamada tienen que coincidir en número y tipo con los parámetros de la cabecera. Processing no compila la llamada (es el error del problema 2 del Tema 6).')

q('fun04', 'fun', 'Con estas tres funciones <code>muestra</code>, ¿qué escribe <code>muestra(d)</code> si <code>float d = 6;</code>?',
  ['El valor decimal es 6.0', 'El valor entero es 6', 'El valor decimal es 6', 'Error: hay tres funciones con el mismo nombre'], 0,
  'Es <b>sobrecarga</b>: varias funciones con el mismo nombre y parámetros distintos. Processing elige la que encaja con el tipo del argumento: <code>d</code> es <code>float</code>, y un float se escribe con decimal.',
  code='void muestra(int a) {\n  println("El valor entero es " + a);\n}\nvoid muestra(float a) {\n  println("El valor decimal es " + a);\n}\nvoid muestra(char a) {\n  println("El caracter es " + a);\n}',
  run='float d = 6;\nvoid muestra(int a) {\n  println("El valor entero es " + a);\n}\nvoid muestra(float a) {\n  println("El valor decimal es " + a);\n}\nvoid muestra(char a) {\n  println("El caracter es " + a);\n}\nvoid setup() {\n  muestra(d);\n  exit();\n}')

q('fun05', 'fun', '¿Qué escribe <code>calcula(4, 7, 4, 5);</code>?',
  ['560', '20', '28', '140'], 0,
  'La versión de 4 parámetros llama a la de 3 con <code>(4*7, 4, 5)</code>, que llama a la de 2 con <code>(28*4, 5)</code>, que escribe 112 × 5 = 560. Es el problema 6 del Tema 6 PLUS.',
  code='void calcula(int a, int b) {\n  println(a * b);\n}\nvoid calcula(int a, int b, int c) {\n  calcula(a * b, c);\n}\nvoid calcula(int a, int b, int c, int d) {\n  calcula(a * b, c, d);\n}',
  run='void calcula(int a, int b) {\n  println(a * b);\n}\nvoid calcula(int a, int b, int c) {\n  calcula(a * b, c);\n}\nvoid calcula(int a, int b, int c, int d) {\n  calcula(a * b, c, d);\n}\nvoid setup() {\n  calcula(4, 7, 4, 5);\n  exit();\n}')

q('fun06', 'fun', '¿Qué sale por consola?',
  ['10', '15', '5', 'Error: x está declarada dos veces'], 0,
  'El parámetro <code>x</code> de <code>cambiar</code> es una <b>copia local</b>: sumarle 5 no toca la variable global. Al volver a <code>setup()</code>, la global sigue valiendo 10.',
  code='int x = 10;\n\nvoid setup() {\n  cambiar(x);\n  println(x);\n}\n\nvoid cambiar(int x) {\n  x = x + 5;\n}',
  run='int x = 10;\nvoid setup() {\n  cambiar(x);\n  println(x);\n  exit();\n}\nvoid cambiar(int x) {\n  x = x + 5;\n}')

q('fun07', 'fun', '¿Qué sale por consola?',
  ['12', '6', '0', 'Error: no se puede pasar un array'], 0,
  'Con un <b>array</b> la función recibe el mismo array, no una copia: lo que cambie dentro se ve fuera. Queda {2, 4, 6} y la suma es 12. Por eso <code>fillLists(listado1)</code> del Tema 6 PLUS puede rellenar el array original.',
  code='int[] v = {1, 2, 3};\n\nvoid setup() {\n  doblar(v);\n  println(v[0] + v[1] + v[2]);\n}\n\nvoid doblar(int[] a) {\n  for (int i = 0; i < a.length; i++) {\n    a[i] = a[i] * 2;\n  }\n}',
  run='int[] v = {1, 2, 3};\nvoid setup() {\n  doblar(v);\n  println(v[0] + v[1] + v[2]);\n  exit();\n}\nvoid doblar(int[] a) {\n  for (int i = 0; i < a.length; i++) {\n    a[i] = a[i] * 2;\n  }\n}')

q('fun08', 'fun', '¿En qué orden salen las letras?',
  ['A\nB\nC', 'A\nC\nB', 'B\nA\nC', 'A\nC'], 0,
  'Al llamar a <code>saludo()</code> el programa salta al cuerpo de la función, lo ejecuta y vuelve justo después de la llamada. Es el «orden de ejecución» de M6.',
  code='void setup() {\n  println("A");\n  saludo();\n  println("C");\n}\n\nvoid saludo() {\n  println("B");\n}',
  run='void setup() {\n  println("A");\n  saludo();\n  println("C");\n  exit();\n}\nvoid saludo() {\n  println("B");\n}')

q('fun09', 'fun', '¿Dónde se escribe una función propia en un sketch de Processing?',
  ['Fuera de las demás funciones, al mismo nivel que setup() y draw()', 'Dentro de setup()',
   'Dentro de draw(), para que se repita', 'En un fichero aparte obligatoriamente'], 0,
  'Una función no puede ir dentro de otra. Se escribe fuera, normalmente debajo de <code>draw()</code>, y se <b>llama</b> desde donde haga falta.')

q('fun10', 'fun', '¿Qué pasa al ejecutar este programa?',
  ['Error: total no existe en setup()', 'Escribe 5', 'Escribe 0', 'Escribe null'], 0,
  '<code>total</code> se declara dentro de <code>sumar()</code>: es <b>local</b> y solo existe ahí. Para usarla fuera hay que hacerla global o, mejor, que <code>sumar()</code> la devuelva con <code>return</code>.',
  code='void setup() {\n  sumar();\n  println(total);\n}\n\nvoid sumar() {\n  int total = 5;\n}')

q('fun11', 'fun', '¿Qué escribe <code>calcular(lista1)</code>?',
  ['El valor calculado es 17', 'El valor calculado es 17.777779', 'El valor calculado es 18', 'El valor calculado es 160'], 0,
  'Suma 160 entre 9 elementos. <code>total</code> y <code>lista.length</code> son <code>int</code>, así que la división es <b>entera</b>: 17. Para tener decimales, <code>total</code> tendría que ser <code>float</code>.',
  code='int[] lista1 = {17, 17, 17, 18, 17, 19, 20, 17, 18};\n\nvoid calcular(int[] lista) {\n  int total = 0;\n  for (int i = 0; i < lista.length; i++) {\n    total += lista[i];\n  }\n  println("El valor calculado es " + (total / lista.length));\n}',
  run='int[] lista1 = {17, 17, 17, 18, 17, 19, 20, 17, 18};\nvoid calcular(int[] lista) {\n  int total = 0;\n  for (int i = 0; i < lista.length; i++) {\n    total += lista[i];\n  }\n  println("El valor calculado es " + (total / lista.length));\n}\nvoid setup() {\n  calcular(lista1);\n  exit();\n}')

q('fun12', 'fun', 'En <code>circle(50, 80, 20)</code>, ¿qué son 50, 80 y 20?',
  ['Los argumentos: los valores que reciben los parámetros x, y y diámetro', 'Los valores que devuelve circle()',
   'Variables globales', 'El nombre de la función'], 0,
  'Los <b>parámetros</b> son los huecos de la cabecera (<code>x, y, diámetro</code>). Los <b>argumentos</b> son los valores concretos que se ponen en cada llamada.')

q('fun13', 'fun', '¿Qué tipos de datos se pueden pasar como parámetro a una función, según M6?',
  ['boolean, byte, char, int, float, String y arrays de ellos', 'Solo int y float',
   'Solo números', 'Cualquier tipo, pero solo uno por función'], 0,
  'La diapositiva «Paso de parámetros» lista boolean, byte, char, int, float, String, boolean[], byte[], char[], int[], float[] y String[]. Una función puede tener varios parámetros, separados por comas.')

# ------------------------------------------------------------------ RETORNO
q('ret01', 'ret', '¿Qué hace <code>return</code> dentro de una función?',
  ['Devuelve un valor a quien la ha llamado y termina la función', 'Vuelve a empezar la función',
   'Escribe el valor por consola', 'Guarda el valor en una variable global'], 0,
  'El valor de <code>return</code> sustituye a la llamada: en <code>mediaA = mediaElementosVector(A);</code> la llamada «vale» la media. Lo que haya después del <code>return</code> ya no se ejecuta.')

q('ret02', 'ret', '¿Qué sale por consola?',
  ['El 4% es: 4.0\nEl 4% es: 8.0\nEl 4% es: 0.16', 'El 4% es: 4\nEl 4% es: 8\nEl 4% es: 0.16',
   'El 4% es: 4.0\nEl 4% es: 8.0\nEl 4% es: 4.0', 'El 4% es: 0.04\nEl 4% es: 0.08\nEl 4% es: 0.16'], 0,
  'La función devuelve un <code>float</code> (por eso sale con decimal). La tercera llamada usa <code>numero</code>, que ya vale 4.0: 4 % de 4 = 0.16. Es el problema 9 del Tema 6 PLUS.',
  code='float cuatro_porciento(float n) {\n  return 0.04 * n;\n}\n\nvoid setup() {\n  float numero = cuatro_porciento(100.0);\n  println("El 4% es: " + numero);\n  println("El 4% es: " + cuatro_porciento(200.0));\n  println("El 4% es: " + cuatro_porciento(numero));\n}',
  run='float cuatro_porciento(float n) {\n  return 0.04 * n;\n}\nvoid setup() {\n  float numero = cuatro_porciento(100.0);\n  println("El 4% es: " + numero);\n  println("El 4% es: " + cuatro_porciento(200.0));\n  println("El 4% es: " + cuatro_porciento(numero));\n  exit();\n}')

q('ret03', 'ret', 'Quieres una función que diga si un número es par. ¿Qué cabecera es la adecuada?',
  ['boolean esPar(int n)', 'void esPar(int n)', 'int esPar(boolean n)', 'esPar(int n)'], 0,
  'Responde sí o no, así que devuelve <code>boolean</code> (<code>return n % 2 == 0;</code>). Con <code>void</code> no podría devolver nada, y toda cabecera necesita un tipo de retorno.')

q('ret04', 'ret', '¿Qué sale por consola?',
  ['** Ya esta! **\n** Hola chicas! **\n** Hola chicas! **', '** Ya esta! **\n** Ya esta! **\n** Hola chicas! **',
   '** Ya esta! **\n** Hola chicas! **', '** Hola chicas! **\n** Hola chicas! **\n** Hola chicas! **'], 0,
  'Cada llamada a <code>escribir</code> escribe lo que recibe y devuelve siempre «Hola chicas!». <code>b</code> y <code>c</code> reciben ese texto, y la última línea escribe <code>c</code>. Es el problema 8 del Tema 6 (sin los signos de apertura).',
  code='String escribir(String mensaje) {\n  println("** " + mensaje + " **");\n  return "Hola chicas!";\n}\n\nvoid setup() {\n  String a, b, c;\n  a = "Ya esta!";\n  b = escribir(a);\n  c = escribir(b);\n  println("** " + c + " **");\n}',
  run='String escribir(String mensaje) {\n  println("** " + mensaje + " **");\n  return "Hola chicas!";\n}\nvoid setup() {\n  String a, b, c;\n  a = "Ya esta!";\n  b = escribir(a);\n  c = escribir(b);\n  println("** " + c + " **");\n  exit();\n}')

q('ret05', 'ret', '¿Qué le pasa a esta función?',
  ['No compila: le falta el return con un int', 'Devuelve 0', 'Devuelve x * 2 automáticamente', 'Nada, está bien'], 0,
  'Si la cabecera dice <code>int</code>, todos los caminos de la función tienen que acabar en un <code>return</code> con un entero. Calcular <code>r</code> no basta: hay que escribir <code>return r;</code>.',
  code='int doble(int x) {\n  int r = x * 2;\n}')

q('ret06', 'ret', '¿Qué sale por consola?',
  ['0', '2', '1', '-1'], 0,
  '<code>test(5)</code> entra en el <code>if</code> y devuelve 1 (el <code>return -1</code> ya no se ejecuta). <code>test(-2)</code> no entra y devuelve -1. 1 + (-1) = 0.',
  code='int test(int n) {\n  if (n > 0) {\n    return 1;\n  }\n  return -1;\n}\n\nvoid setup() {\n  println(test(5) + test(-2));\n}',
  run='int test(int n) {\n  if (n > 0) {\n    return 1;\n  }\n  return -1;\n}\nvoid setup() {\n  println(test(5) + test(-2));\n  exit();\n}')

q('ret07', 'ret', '¿Qué sale por consola?',
  ['9', '16', '3', 'Error: una función no puede devolver un array'], 0,
  'Una función puede devolver un array: aquí crea {0, 1, 4, 9} y lo devuelve. <code>c[3]</code> es el cuarto elemento: 3 × 3 = 9.',
  code='int[] cuadrados(int n) {\n  int[] l = new int[n];\n  for (int i = 0; i < n; i++) {\n    l[i] = i * i;\n  }\n  return l;\n}\n\nvoid setup() {\n  int[] c = cuadrados(4);\n  println(c[3]);\n}',
  run='int[] cuadrados(int n) {\n  int[] l = new int[n];\n  for (int i = 0; i < n; i++) {\n    l[i] = i * i;\n  }\n  return l;\n}\nvoid setup() {\n  int[] c = cuadrados(4);\n  println(c[3]);\n  exit();\n}')

q('ret08', 'ret', '¿Se pueden tener estas dos funciones a la vez en el mismo sketch?',
  ['No: tienen los mismos parámetros y solo cambia el tipo de retorno', 'Sí, porque devuelven tipos distintos',
   'Sí, Processing usa la última', 'Solo si una es void'], 0,
  'Para la sobrecarga cuenta la lista de parámetros (cuántos y de qué tipo). Si solo cambia el tipo de retorno, Processing no sabría cuál llamar: error de función duplicada.',
  code='int calcula(int a) {\n  return a * 2;\n}\n\nfloat calcula(int a) {\n  return a * 2.5;\n}')

q('ret09', 'ret', '¿Qué sale por consola?',
  ['1.0', '1.5', '1', '2.0'], 0,
  'Trampa clásica: <code>s</code> y <code>v.length</code> son <code>int</code>, así que <code>3 / 2</code> da 1 <b>antes</b> de convertirse en float. Se arregla con <code>float s = 0;</code> o <code>return (float) s / v.length;</code>.',
  code='float media(int[] v) {\n  int s = 0;\n  for (int i = 0; i < v.length; i++) {\n    s += v[i];\n  }\n  return s / v.length;\n}\n\nvoid setup() {\n  int[] v = {1, 2};\n  println(media(v));\n}',
  run='float media(int[] v) {\n  int s = 0;\n  for (int i = 0; i < v.length; i++) {\n    s += v[i];\n  }\n  return s / v.length;\n}\nvoid setup() {\n  int[] v = {1, 2};\n  println(media(v));\n  exit();\n}')

q('ret10', 'ret', '¿Qué sale por consola?',
  ['30.0\n8.0', '30.0\n2.0', '10.0\n8.0', 'Error: hay dos funciones volumen'], 0,
  'Sobrecarga con retorno (problema 10 del Tema 6 PLUS): <code>volumen(2.0, 3, 5)</code> usa la de 3 parámetros (2 × 3 × 5) y <code>volumen(2.0)</code> la de uno, el cubo de lado 2.',
  code='float volumen(float a, float b, float c) {\n  return a * b * c;\n}\nfloat volumen(float lado) {\n  return lado * lado * lado;\n}\n\nvoid setup() {\n  println(volumen(2.0, 3, 5));\n  println(volumen(2.0));\n}',
  run='float volumen(float a, float b, float c) {\n  return a * b * c;\n}\nfloat volumen(float lado) {\n  return lado * lado * lado;\n}\nvoid setup() {\n  println(volumen(2.0, 3, 5));\n  println(volumen(2.0));\n  exit();\n}')

q('ret11', 'ret', '¿Qué devuelve <code>dimeSiAprueba(5, 6, 3)</code>?',
  ['false: la nota final es 4.45', 'true: el examen final es 6', 'true: la media es 4.67', 'false: la media es menor que 3.6'], 0,
  'Las dos primeras condiciones se cumplen (6 ≥ 5 y media 4.67 > 3.6), pero la final es 0.35·5 + 0.25·6 + 0.4·3 = 4.45, que no supera 5. Con <code>&&</code> basta una falsa. Es el problema 9 del Tema 6.',
  code='boolean dimeSiAprueba(float nC, float nEF, float npF) {\n  float media = (nC + nEF + npF) / 3;\n  float notaFinal = 0.35 * nC + 0.25 * nEF + 0.4 * npF;\n  return nEF >= 5 && media > 3.6 && notaFinal > 5;\n}')

q('ret12', 'ret', 'En el código hay una variable <code>esPrimo</code> y una función <code>esPrimo()</code>. ¿Es posible?',
  ['Sí: Processing las distingue porque la función lleva paréntesis', 'No, da error de nombre duplicado',
   'Sí, pero la variable borra la función', 'Solo si la función es void'], 0,
  'Es la respuesta del problema 12 del Tema 6 PLUS: <code>esPrimo = esPrimo(numeros[i]);</code> funciona. Aun así, usar nombres distintos hace el código más fácil de leer.',
  code='boolean esPrimo = false;\nfor (int i = 0; i < numeros.length; i++) {\n  esPrimo = esPrimo(numeros[i]);\n}')

# ------------------------------------------------------------------ ESTADOS Y EVENTOS
q('est01', 'est', '¿Qué es un «estado» en un programa de Processing?',
  ['El valor de una variable que dice en qué modo o pantalla está el programa; draw() dibuja según ese valor',
   'Cada vez que se ejecuta draw()', 'Una función especial de Processing', 'El color de fondo de la ventana'], 0,
  'Normalmente es un <code>int estado</code>: 0 = pantalla 1, 1 = pantalla 2… <code>draw()</code> mira el valor con <code>if</code> / <code>else if</code> (o <code>switch</code>) y un evento lo cambia: eso es una <b>transición</b>.')

q('est02', 'est', '¿Quién llama a la función <code>mousePressed()</code>?',
  ['Processing, sola, una vez cada vez que se pulsa un botón del ratón', 'Hay que llamarla desde draw()',
   'setup(), al empezar', 'Se ejecuta en cada frame mientras el botón está pulsado'], 0,
  'Es una función del sistema, como <code>setup()</code> y <code>draw()</code>: tú escribes qué hace y Processing la ejecuta cuando ocurre el evento. Lo mismo con <code>mouseClicked()</code> y <code>keyPressed()</code>.')

q('est03', 'est', '¿Qué diferencia hay entre la variable <code>mousePressed</code> y la función <code>mousePressed()</code>?',
  ['La variable vale true mientras el botón está pulsado (se consulta en draw); la función se ejecuta una sola vez por pulsación',
   'Son lo mismo', 'La función devuelve true o false', 'La variable solo existe dentro de setup()'], 0,
  'Para un cambio de estado por clic, mejor la <b>función</b>: con la variable, un clic dura varios frames y el estado cambiaría varias veces.')

q('est04', 'est', 'Empieza con <code>state = 0</code>. ¿Cuánto vale después de 3 clics?',
  ['1', '0', '3', '2'], 0,
  'Cada clic alterna 0 ↔ 1: 0 → 1 → 0 → 1. Es el <code>mousePressed()</code> del problema 13 del Tema 6.',
  code='void mousePressed() {\n  if (state == 0) {\n    state = 1;\n  } else {\n    state = 0;\n  }\n}')

q('est05', 'est', 'Quieres cambiar al dibujo B al pulsar la tecla b, tanto en minúscula como en mayúscula. ¿Qué condición va en <code>keyPressed()</code>?',
  ["if (key == 'b' || key == 'B')", 'if (key == "b" || key == "B")', "if (key = 'b' || key = 'B')", "if (key == 'b' && key == 'B')"], 0,
  '<code>key</code> es un <code>char</code>: se compara con comillas simples y con <code>==</code>. Va <code>||</code> porque basta con una de las dos teclas; con <code>&&</code> nunca se cumpliría.')

q('est06', 'est', 'Un rectángulo se dibuja con <code>rect(x, y, w, h)</code> (esquina superior izquierda). ¿Qué condición detecta un clic dentro?',
  ['mouseX > x && mouseX < x + w && mouseY > y && mouseY < y + h', 'mouseX > x || mouseY > y',
   'mouseX == x && mouseY == y', 'dist(mouseX, mouseY, x, y) < w'], 0,
  'El ratón tiene que estar a la vez entre los dos lados verticales y entre los dos horizontales: cuatro comparaciones unidas con <code>&&</code>. Es la condición de <code>mouseClicked()</code> del problema 13 del Tema 6 PLUS.')

q('est07', 'est', 'Un círculo tiene el centro en <code>(cx, cy)</code> y diámetro <code>d</code>. ¿Cuándo está el ratón dentro?',
  ['dist(mouseX, mouseY, cx, cy) < d / 2', 'dist(mouseX, mouseY, cx, cy) < d', 'mouseX < cx + d', 'mouseX == cx && mouseY == cy'], 0,
  '<code>dist()</code> da la distancia entre dos puntos. Está dentro si esa distancia es menor que el <b>radio</b>, la mitad del diámetro.')

q('est08', 'est', '¿Por qué los programas con estados empiezan <code>draw()</code> con <code>background()</code>?',
  ['Para borrar en cada frame lo que se dibujó antes y que no se mezclen los estados', 'Porque draw() no funciona sin él',
   'Para cambiar de estado', 'Para que el programa vaya más rápido'], 0,
  'Sin <code>background()</code> el dibujo del estado anterior se quedaría debajo del nuevo.')

q('est09', 'est', 'Tienes los estados 0 y 1 y quieres añadir el 2. ¿Qué hace falta?',
  ['Una rama nueva en draw() que dibuje el estado 2 y un evento que ponga estado = 2', 'Solo una variable nueva estado2',
   'Una función draw2()', 'Cambiar el tipo de estado a float'], 0,
  'Cada estado necesita qué se dibuja (<code>else if (estado == 2) { pantalla3(); }</code>) y cómo se llega a él y cómo se sale. Es el último apartado del problema 13 del Tema 6 PLUS.')

q('est10', 'est', '¿Qué sale por consola?',
  ['uno\ndos', 'uno', 'uno\ndos\notro', 'otro'], 0,
  'En un <code>switch</code>, sin <code>break</code> se sigue ejecutando el caso siguiente. Entra en el <code>case 1</code>, sigue en el <code>case 2</code> y para en su <code>break</code>.',
  code='int estado = 1;\n\nvoid setup() {\n  switch (estado) {\n    case 1:\n      println("uno");\n    case 2:\n      println("dos");\n      break;\n    default:\n      println("otro");\n  }\n}',
  run='int estado = 1;\nvoid setup() {\n  switch (estado) {\n    case 1:\n      println("uno");\n    case 2:\n      println("dos");\n      break;\n    default:\n      println("otro");\n  }\n  exit();\n}')

q('est11', 'est', '¿Qué devuelve <code>millis()</code>?',
  ['Los milisegundos que han pasado desde que empezó el programa', 'La hora actual', 'Los frames dibujados', 'Los segundos que lleva pulsado el ratón'], 0,
  'Sirve para transiciones por tiempo: guardas <code>int inicio = millis();</code> al entrar en un estado y cambias cuando <code>millis() - inicio > 3000</code> (3 s).')

# ------------------------------------------------------------------ FICHEROS
q('fic01', 'fic', '¿En qué orden se lee un fichero con un canal (M8)?',
  ['createReader → readLine en un bucle → split y conversión de cada línea → close, todo dentro de try/catch',
   'readLine → createReader → close → split', 'split → createReader → readLine', 'close → readLine → createReader'], 0,
  'Los 4 pasos de M8: abrir el fichero y crear el canal, ir obteniendo las líneas, transformarlas en datos y gestionar las excepciones con <code>try</code> / <code>catch</code>.')

q('fic02', 'fic', '¿Qué devuelve <code>reader.readLine()</code> cuando ya no quedan líneas?',
  ['null', 'Una cadena vacía ""', '0', 'Un error siempre'], 0,
  'Por eso el bucle es <code>while (line != null)</code>. Si te olvidas el <code>line = reader.readLine();</code> del final del bucle, este no acaba nunca.')

q('fic03', 'fic', 'Después de <code>String[] pieces = split("Anna\\t23", TAB);</code>, ¿qué es <code>pieces[1]</code>?',
  ['El texto "23" (un String)', 'El número 23 (un int)', '"Anna"', 'Un error: TAB no existe'], 0,
  '<code>split()</code> siempre da un array de <code>String</code>. Para usarlo como número hay que convertirlo: <code>int edad = int(pieces[1]);</code>.')

q('fic04', 'fic', '¿Por qué se usa <code>try</code> / <code>catch (IOException e)</code> al leer con BufferedReader?',
  ['Porque leer puede fallar por causas externas (el fichero no está, nombre mal escrito) y Java obliga a gestionarlo',
   'Para que el programa vaya más rápido', 'Para leer la primera línea', 'Para convertir texto en números'], 0,
  '<code>readLine()</code> y <code>close()</code> pueden lanzar una <code>IOException</code>. Sin el <code>try</code> / <code>catch</code>, Processing no compila. Es el problema 16 del Tema 6.')

q('fic05', 'fic', '¿Dónde tiene que estar el fichero para que <code>createReader("positions.txt")</code> lo encuentre?',
  ['En la carpeta data del sketch (o en la propia carpeta del sketch)', 'En el escritorio', 'En la carpeta de Processing', 'En cualquier sitio del ordenador'], 0,
  'Es lo que responde el Tema 6 PLUS: «Carpeta Data o en la misma carpeta del programa». Con Sketch → Añadir archivo, Processing crea la carpeta <code>data</code> y lo copia ahí.')

q('fic06', 'fic', '¿Qué diferencia hay entre <code>loadStrings()</code> y <code>BufferedReader</code>?',
  ['loadStrings carga todo el fichero de golpe en un String[]; BufferedReader lo lee línea a línea', 'Son exactamente iguales',
   'loadStrings solo lee números', 'BufferedReader no necesita el nombre del fichero'], 0,
  'Con <code>loadStrings</code> es más corto (no hace falta try/catch) y vale para ficheros pequeños. <code>BufferedReader</code> lee de una línea en una, por ejemplo una por frame en <code>draw()</code> (problema 17 del Tema 6).')

q('fic07', 'fic', 'La línea de <code>notes.csv</code> es <code>Pere,6,7,8,6,6</code>. ¿Cuánto vale <code>p.length</code> tras <code>String[] p = split(linea, \',\');</code>?',
  ['6', '5', '1', '14'], 0,
  'Hay 5 comas, así que salen 6 trozos: el nombre y las 5 notas. El de <code>notes.csv</code> va separado por comas; el de <code>positions.txt</code>, por tabuladores (<code>TAB</code>).')

q('fic08', 'fic', '¿Qué sale por consola?',
  ['Pere: 6.6', 'Pere: 6', 'Pere: 33', 'Pere: 6.0'], 0,
  'Convierte cada trozo con <code>float()</code> y suma 6 + 7 + 8 + 6 + 6 = 33. Como <code>suma</code> es float, 33 / 5 = 6.6.',
  code='String linea = "Pere,6,7,8,6,6";\nString[] p = split(linea, \',\');\nfloat suma = 0;\nfor (int i = 1; i < p.length; i++) {\n  suma += float(p[i]);\n}\nprintln(p[0] + ": " + suma / (p.length - 1));',
  run='String linea = "Pere,6,7,8,6,6";\nString[] p = split(linea, \',\');\nfloat suma = 0;\nfor (int i = 1; i < p.length; i++) {\n  suma += float(p[i]);\n}\nprintln(p[0] + ": " + suma / (p.length - 1));\nexit();')

q('fic09', 'fic', 'En el problema 17, ¿para qué sirve <code>noLoop()</code> dentro del <code>if (line == null)</code>?',
  ['Para parar draw() cuando el fichero se ha acabado', 'Para leer la siguiente línea', 'Para cerrar la ventana', 'Para volver a empezar el fichero'], 0,
  'Ese programa lee una línea por frame. Cuando <code>readLine()</code> da <code>null</code> ya no hay más puntos y <code>noLoop()</code> detiene el bucle de <code>draw()</code>.')

q('fic10', 'fic', '¿Por qué no compila <code>int y = pieces[1];</code>?',
  ['Porque pieces[1] es un String y hay que convertirlo con int(pieces[1])', 'Porque falta el try/catch',
   'Porque los arrays empiezan en 1', 'Porque y debería ser float'], 0,
  'Un <code>String</code> no se puede guardar en un <code>int</code> sin conversión: <code>int y = int(pieces[1]);</code> (o <code>float()</code> para decimales).')

q('fic11', 'fic', '<code>notes.csv</code> empieza con la línea <code>Noms:,Nota P1,Nota P2,...</code>. ¿Qué hay que hacer con ella?',
  ['Saltarla: es la cabecera y no son datos (con loadStrings, empezar el bucle en 1)', 'Convertirla con int()',
   'Borrar el fichero', 'Nada, se lee igual que las demás'], 0,
  'Si la conviertes, <code>float("Nota P1")</code> da NaN. Con <code>BufferedReader</code>, haz un <code>readLine()</code> antes del bucle para descartarla.')

q('fic12', 'fic', 'Escribes un fichero con <code>PrintWriter output = createWriter("salida.txt");</code> y <code>output.println(...)</code>. ¿Qué falta para que quede guardado?',
  ['output.flush() y output.close()', 'output.readLine()', 'loadStrings("salida.txt")', 'Nada, se guarda solo'], 0,
  '<code>flush()</code> vacía lo pendiente al disco y <code>close()</code> cierra el fichero. M8 nombra la escritura en el índice, pero no tiene diapositivas: es la forma de la referencia de Processing.')

q('fic13', 'fic', 'En el problema 15 del Tema 6 PLUS, ¿qué hace <code>color c = foto.get(i, j);</code>?',
  ['Guarda en c el color del píxel (i, j) de la imagen', 'Dibuja la imagen en (i, j)', 'Cambia el color del píxel', 'Carga la imagen'], 0,
  'Recorriendo todos los píxeles con dos <code>for</code> y comparando <code>c</code> con <code>RED</code>, <code>GREEN</code> y <code>BLUE</code> se cuentan los píxeles de cada color.')

# ------------------------------------------------------------------ OBJETOS
q('poo01', 'poo', '¿Qué diferencia hay entre una clase y un objeto?',
  ['La clase es el molde (el tipo de datos); el objeto es cada ejemplar creado con new', 'Son lo mismo',
   'El objeto es el molde y la clase el ejemplar', 'Una clase solo puede tener un objeto'], 0,
  '<code>class Car</code> describe qué datos y acciones tiene un coche. <code>myCar1</code>, <code>myCar2</code> y <code>myCar3</code> son tres objetos de esa clase, cada uno con sus valores.')

q('poo02', 'poo', '¿Qué característica tiene un constructor?',
  ['Se llama igual que la clase, no tiene tipo de retorno y se ejecuta al hacer new', 'Siempre es void',
   'Solo puede haber uno por clase', 'Se llama desde draw() en cada frame'], 0,
  '<code>Car() { ... }</code> inicializa los datos del objeto nuevo. Puede haber varios con parámetros distintos (sobrecarga), como en el Tema 7 PLUS.')

q('poo03', 'poo', 'Solo se ha escrito <code>Car myCar1;</code> y en <code>draw()</code> se hace <code>myCar1.drive();</code>. ¿Qué pasa?',
  ['NullPointerException: la variable existe pero el objeto no se ha creado con new', 'El coche se mueve',
   'Se crea un coche automáticamente', 'Error de compilación porque falta size()'], 0,
  'Declarar no es crear. Falta <code>myCar1 = new Car();</code> en <code>setup()</code>.')

q('poo04', 'poo', 'Con <code>myCar1 = new Car(color(255, 0, 0), 0, 100, 2);</code> y este constructor, ¿cuánto vale <code>xspeed</code>?',
  ['2', '100', '0', '255'], 0,
  'Los argumentos se asignan por orden: color, posición x, posición y y velocidad x. El cuarto, 2, es la velocidad.',
  code='Car(color tempC, float tempXpos, float tempYpos, float tempXspeed) {\n  c = tempC;\n  xpos = tempXpos;\n  ypos = tempYpos;\n  xspeed = tempXspeed;\n}')

q('poo05', 'poo', '¿Qué sale por consola?',
  ['7 1', '8 0', '1 1', '7 7'], 0,
  'Cada objeto guarda sus propios datos. <code>a</code> empieza en 5 y suma dos veces (7); <code>b</code> empieza en 0 y suma una vez (1).',
  code='class Contador {\n  int n;\n  Contador(int inicio) {\n    n = inicio;\n  }\n  void sumar() {\n    n = n + 1;\n  }\n}\n\nvoid setup() {\n  Contador a = new Contador(5);\n  Contador b = new Contador(0);\n  a.sumar();\n  a.sumar();\n  b.sumar();\n  println(a.n + " " + b.n);\n}',
  run='class Contador {\n  int n;\n  Contador(int inicio) {\n    n = inicio;\n  }\n  void sumar() {\n    n = n + 1;\n  }\n}\nvoid setup() {\n  Contador a = new Contador(5);\n  Contador b = new Contador(0);\n  a.sumar();\n  a.sumar();\n  b.sumar();\n  println(a.n + " " + b.n);\n  exit();\n}')

q('poo06', 'poo', '¿Qué falla en este código?',
  ['Falta crear cada coche con new dentro de un for: las casillas están vacías (null)', 'Un array no puede guardar objetos',
   'Falta el tamaño del array', 'drive() tendría que llevar parámetros'], 0,
  '<code>new Car[3]</code> crea el array con 3 casillas vacías, no los coches. Antes de usarlas: <code>for (int i = 0; i < cars.length; i++) { cars[i] = new Car(); }</code>.',
  code='Car[] cars = new Car[3];\n\nvoid draw() {\n  cars[0].drive();\n  cars[0].display();\n}')

q('poo07', 'poo', '¿Qué sale por consola?',
  ['12.0', '7.0', '12', '0.0'], 0,
  'El constructor guarda 3 y 4 en <code>w</code> y <code>h</code>. El método <code>area()</code> devuelve el producto como <code>float</code>.',
  code='class Rectangulo {\n  float w, h;\n  Rectangulo(float w_, float h_) {\n    w = w_;\n    h = h_;\n  }\n  float area() {\n    return w * h;\n  }\n}\n\nvoid setup() {\n  Rectangulo r = new Rectangulo(3, 4);\n  println(r.area());\n}',
  run='class Rectangulo {\n  float w, h;\n  Rectangulo(float w_, float h_) {\n    w = w_;\n    h = h_;\n  }\n  float area() {\n    return w * h;\n  }\n}\nvoid setup() {\n  Rectangulo r = new Rectangulo(3, 4);\n  println(r.area());\n  exit();\n}')

q('poo08', 'poo', '¿Para qué sirven los getters y setters (<code>getSpeed()</code>, <code>setSpeed(v)</code>)?',
  ['Para leer y cambiar los datos del objeto desde fuera de forma controlada (por ejemplo, rechazar una velocidad negativa)',
   'Para crear objetos', 'Para dibujar el objeto', 'Son obligatorios en cada clase'], 0,
  'Un setter puede validar: <code>if (v >= 0) { xspeed = v; }</code>. Así nadie deja el objeto en un estado imposible. Es lo que pide el problema 5 del Tema 7: acceder a los datos mediante funciones.')

q('poo09', 'poo', 'La clase tiene dos constructores. ¿Cuál usa <code>new Car(0, 150, 1)</code>?',
  ['El de 3 parámetros, que pone un color aleatorio', 'El de 4 parámetros, con color 0', 'Da error: hay dos constructores', 'Ninguno'], 0,
  'Igual que con funciones: Processing elige el constructor por el número y tipo de argumentos. Es el <code>myCar4</code> del Tema 7 PLUS.',
  code='Car(color tempC, float tempXpos, float tempYpos, float tempXspeed) { ... }\n\nCar(float tempXpos, float tempYpos, float tempXspeed) {\n  c = color(random(255), random(255), random(255));\n  xpos = tempXpos;\n  ypos = tempYpos;\n  xspeed = tempXspeed;\n}')

q('poo10', 'poo', '¿Qué significa que una variable de una clase sea <code>static</code>?',
  ['Que todos los objetos de la clase comparten la misma variable', 'Que no se puede cambiar nunca',
   'Que solo existe dentro del constructor', 'Que es privada'], 0,
  'Es la respuesta del Tema 7 PLUS: si un objeto la cambia, cambia para todos. Que no se pueda cambiar es <code>final</code>.')

q('poo11', 'poo', '¿Qué significa <code>private</code> delante de una variable o un método?',
  ['Que solo se puede usar desde dentro de la propia clase', 'Que es compartida por todos los objetos', 'Que es una constante', 'Que es más rápida'], 0,
  'Sirve para proteger los datos internos: desde fuera solo se accede con los métodos públicos (getters y setters).')

q('poo12', 'poo', 'En la clase Walker, ¿qué hace <code>myX = constrain(myX, 0, width);</code>?',
  ['Mantiene myX entre 0 y width, para que no salga de la ventana', 'Pone myX a 0', 'Suma width a myX', 'Mueve el walker hacia el centro'], 0,
  '<code>constrain(valor, mín, máx)</code> recorta: por debajo de 0 da 0 y por encima de <code>width</code> da <code>width</code>.')

q('poo13', 'poo', 'En la clase perseguidor, <code>myX += distanceX / vx;</code> con <code>vx = 10</code>. ¿Cómo se mueve la bola?',
  ['Cada frame avanza una décima parte de lo que le falta hasta el ratón: va frenando al acercarse', 'Avanza 10 píxeles por frame',
   'Salta directamente al ratón', 'Se aleja del ratón'], 0,
  'Es la «tortuga de Zenón» del ejercicio 7: avanza un trozo fijo de la distancia que queda, así que siempre va en línea recta y cada vez más despacio.')

q('poo14', 'poo', '¿Qué es un método?',
  ['Una función que está dentro de una clase y trabaja con los datos de ese objeto', 'Una variable de la clase', 'Otro nombre del constructor', 'Una clase dentro de otra'], 0,
  '<code>drive()</code> y <code>display()</code> son métodos de <code>Car</code>. Se llaman con un punto, sobre un objeto concreto: <code>myCar1.drive();</code>.')

q('poo15', 'poo', 'Tienes <code>Car[] myCars</code> con 30 coches creados. ¿Qué va en <code>draw()</code> para moverlos y dibujarlos?',
  ['for (int i = 0; i < myCars.length; i++) { myCars[i].drive(); myCars[i].display(); }', 'myCars.drive(); myCars.display();',
   'Car.drive(); Car.display();', 'for (int i = 0; i < 30; i++) { drive(i); display(i); }'], 0,
  'Los métodos se llaman sobre cada objeto, no sobre el array ni sobre la clase. Recorrerlo con <code>myCars.length</code> evita errores si cambias el número de coches.')

# ------------------------------------------------------------------ BÚSQUEDA
q('bus01', 'bus', '¿Qué sale por consola?',
  ['-20', '30', '-5', '0'], 0,
  'Empieza con el primer valor y lo sustituye cada vez que encuentra uno menor. Es el <code>buscaValorMinimo</code> del problema 5 del Tema 6.',
  code='int[] listado1 = {30, -5, 21, -2, 30, 22, 1, 4, -20};\n\nvoid buscaValorMinimo(int[] v) {\n  int minimo = v[0];\n  for (int i = 1; i < v.length; i++) {\n    if (v[i] < minimo) {\n      minimo = v[i];\n    }\n  }\n  println(minimo);\n}',
  run='int[] listado1 = {30, -5, 21, -2, 30, 22, 1, 4, -20};\nvoid buscaValorMinimo(int[] v) {\n  int minimo = v[0];\n  for (int i = 1; i < v.length; i++) {\n    if (v[i] < minimo) {\n      minimo = v[i];\n    }\n  }\n  println(minimo);\n}\nvoid setup() {\n  buscaValorMinimo(listado1);\n  exit();\n}')

q('bus02', 'bus', 'Para buscar el mínimo, ¿por qué no conviene empezar con <code>int minimo = 0;</code>?',
  ['Si todos los valores son positivos, ninguno es menor que 0 y el resultado sería 0, que no está en el array',
   'Porque 0 no es un int', 'Porque el bucle no empezaría', 'No pasa nada, es lo correcto'], 0,
  'Hay que empezar con un valor del propio array (<code>v[0]</code>) o con uno enorme, como en la búsqueda de la comida más cercana del Proyecto 2.')

q('bus03', 'bus', 'Las distancias del agente a 6 comidas son {230, 85, 140, 60, 300, 95}. ¿Qué comida es la más cercana?',
  ['La 3 (distancia 60)', 'La 1 (distancia 85)', 'La 0 (distancia 230)', 'La 5 (distancia 95)'], 0,
  'Se recorren una vez guardando la menor distancia vista y su posición (índice). La menor es 60, en la posición 3. Es la pregunta 17 de la presentación del taller 1 del Proyecto 2.')

q('bus04', 'bus', '¿Qué sale por consola?',
  ['3', '16', '4', '-1'], 0,
  'Guarda la <b>posición</b> donde encuentra el 16, no el valor. Los arrays empiezan en 0, así que el 16 está en la posición 3. Si no lo encontrara, quedaría -1.',
  code='int[] v = {4, 8, 15, 16, 23, 42};\nint pos = -1;\nfor (int i = 0; i < v.length; i++) {\n  if (v[i] == 16) {\n    pos = i;\n  }\n}\nprintln(pos);',
  run='int[] v = {4, 8, 15, 16, 23, 42};\nint pos = -1;\nfor (int i = 0; i < v.length; i++) {\n  if (v[i] == 16) {\n    pos = i;\n  }\n}\nprintln(pos);\nexit();')

q('bus05', 'bus', '¿Qué sale por consola?',
  ['3', '4', '2', '5'], 0,
  'Cuenta las notas mayores o iguales que 5: 5, 7 y 9. El 4.9 no llega.',
  code='float[] notas = {5, 3.5, 7, 4.9, 9};\nint aprobados = 0;\nfor (int i = 0; i < notas.length; i++) {\n  if (notas[i] >= 5) {\n    aprobados++;\n  }\n}\nprintln(aprobados);',
  run='float[] notas = {5, 3.5, 7, 4.9, 9};\nint aprobados = 0;\nfor (int i = 0; i < notas.length; i++) {\n  if (notas[i] >= 5) {\n    aprobados++;\n  }\n}\nprintln(aprobados);\nexit();')

q('bus06', 'bus', 'En una búsqueda del máximo, ¿qué hay que guardar además del valor si después necesitas saber de qué elemento es?',
  ['Su posición (el índice i) en otra variable', 'Nada más', 'La longitud del array', 'El valor anterior'], 0,
  'Dos variables: <code>maximo</code> y <code>posMax</code>. Cuando <code>v[i] > maximo</code>, actualizas las dos. Con la posición, luego sabes el nombre del alumno o qué comida es.')

# ------------------------------------------------------------------ TEST DEL BLOQUE 1 (dossier del taller de repaso, parte D)
# Sale en el final y en la recuperación, no en el parcial.
def d(id, pregunta, code, o, e, run=True):
    r = None
    if run:
        r = 'void setup() {\n' + '\n'.join('  ' + l for l in code.split('\n')) + '\n  exit();\n}'
    q(id, 'b1', pregunta, o, 0, e, code=code, run=r)

d('d01', '¿Qué escribe?', 'int a = 10;\na += 3;\na = a % 4;\nprintln(a);', ['1', '3', '13', '3,25'],
  '<code>a += 3</code> deja 13, y <code>%</code> es el resto de la división: 13 entre 4 da 3 y sobra 1.')
d('d02', '¿Qué escribe?', 'int x = 4;\nx *= 3;\nx++;\nprintln(x);', ['13', '7', '12', '16'],
  '<code>x *= 3</code> es <code>x = x * 3</code>: 12. Después <code>x++</code> suma 1: 13.')
d('d03', '¿Qué escribe?', 'float b = 5 / 2;\nprintln(b);', ['2.0', '2.5', '3.0', 'Da error'],
  '<code>5 / 2</code> son dos enteros: la división es entera y da 2. Después se guarda en un float, que se escribe 2.0. Para tener 2.5 haría falta <code>5.0 / 2</code>.')
d('d04', '¿Qué escribe?', 'for (int i = 0; i < 7; i += 2) {\n  print(i + " ");\n}', ['0 2 4 6', '0 2 4 6 8', '2 4 6', '0 1 2 3 4 5 6'],
  'Empieza en 0 y suma 2 cada vez: 0, 2, 4, 6. El 8 ya no cumple <code>i < 7</code>.')
d('d05', '¿Qué escribe?', 'int n = 1;\nwhile (n < 20) {\n  n = n * 3;\n}\nprintln(n);', ['27', '9', '20', 'No acaba nunca'],
  'n pasa por 3, 9 y 27. Con 27 ya no se cumple <code>n < 20</code> y sale del bucle.')
d('d06', '¿Qué escribe?', 'int[] v = {2, 4, 6, 8};\nprintln(v[1] + v[3]);', ['12', '6', '10', 'Da error'],
  'Los índices empiezan en 0: <code>v[1]</code> es 4 y <code>v[3]</code> es 8. 4 + 8 = 12.')
d('d07', '¿Qué pasa?', 'int[] v = {2, 4, 6, 8};\nprintln(v[4]);', ['Da error', 'Escribe 8', 'Escribe 0', 'Escribe null'],
  'El array tiene 4 casillas, de la 0 a la 3. <code>v[4]</code> no existe: ArrayIndexOutOfBoundsException.', run=False)
d('d08', '¿Qué vale r?', 'boolean r = (5 > 3) && !(2 == 2);\nprintln(r);', ['false', 'true', 'Da error', 'Depende'],
  '<code>5 > 3</code> es true y <code>!(2 == 2)</code> es !true, es decir, false. true && false da false.')
d('d09', '¿Qué escribe?', 'int x = 15;\nif (x > 10) { println("A"); }\nelse if (x > 5) { println("B"); }\nelse { println("C"); }', ['A', 'B', 'A y B', 'C'],
  'Se cumple la primera condición y escribe A. En un if / else if solo se ejecuta el primer bloque que se cumple, aunque 15 también sea mayor que 5.')
d('d10', 'Un número entero al azar del 1 al 100. ¿Qué línea lo hace?', None,
  ['int r = (int) random(1, 101);', 'int r = random(1, 100);', 'int r = int(random(100));', 'float r = random(1, 100);'],
  '<code>random(1, 101)</code> da un float de 1 a 100,999…; al pasarlo a int se queda de 1 a 100. <code>random()</code> devuelve float y no se puede guardar en un int sin convertirlo; <code>int(random(100))</code> va de 0 a 99, y la última no es entera.', run=False)
d('d11', '¿Dónde se dibuja el cuadrado?', 'rect(0, height - 50, 50, 50);', ['Abajo a la izquierda', 'Arriba a la izquierda', 'Arriba a la derecha', 'Abajo a la derecha'],
  'x = 0 es el borde izquierdo y y = height − 50 deja el cuadrado de 50 pegado al borde de abajo: la y crece hacia abajo.', run=False)
d('d12', '¿Qué hace noLoop()?', 'void setup() {\n  size(400, 400);\n  noLoop();\n}', ['draw() se ejecuta una sola vez', 'draw() no se ejecuta nunca', 'El programa se cierra', 'setup() se repite'],
  'Con <code>noLoop()</code>, <code>draw()</code> se ejecuta una vez y se para. Con <code>loop()</code> vuelve a repetirse.', run=False)
d('d13', 'La clase se llama Heli. ¿Cómo se declara una variable para guardar un Heli?', None, ['Heli h;', 'h Heli;', 'Heli h();', 'new Heli h;'],
  'Como cualquier variable: primero el tipo (la clase) y después el nombre. El objeto se crea después con <code>h = new Heli(...);</code>', run=False)
