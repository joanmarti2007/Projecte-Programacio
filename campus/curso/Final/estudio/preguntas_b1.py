# -*- coding: utf-8 -*-
# Preguntas del Bloque 1 para el examen final. Las de «¿qué sale?» llevan run=True:
# el código se ejecuta tal cual en modo estático (más exit()) y se compara con la opción correcta.
Q1 = []
def q(id, t, pregunta, o, a, e, code=None, run=False):
    Q1.append(dict(id=id, t=t, q=pregunta, code=code, o=o, a=a, e=e, run=(code + '\nexit();') if run else None))

S = '¿Qué sale por consola?'
# ------------------------------------------------------------------ VARIABLES
q('var01', 'var', S, ['3\n3.0', '3.5\n3.5', '3\n3.5', '3.5\n3.0'], 0,
  '<code>7 / 2</code> son dos <code>int</code>: división entera, 3. En <code>f</code> se hace primero la misma división entera (3) y después se guarda en un float: 3.0.',
  code='int a = 7, b = 2;\nprintln(a / b);\nfloat f = a / b;\nprintln(f);', run=True)
q('var02', 'var', S, ['a12\n3a', 'a3\n3a', 'a12\n12a', 'a3\n12a'], 0,
  'Se evalúa de izquierda a derecha. <code>"a" + 1</code> ya es texto, así que el 2 se pega detrás. En el segundo, <code>1 + 2</code> son números (3) y después se pega la "a".',
  code='println("a" + 1 + 2);\nprintln(1 + 2 + "a");', run=True)
q('var03', 'var', '¿Cuál de estas líneas no compila?', ['int x = 3.5;', 'float y = 3;', 'char c = \'z\';', 'String s = "3.5";'], 0,
  'Un <code>float</code> no cabe en un <code>int</code> sin pedirlo: <code>int x = int(3.5);</code>. Al revés (un int en un float) sí se hace solo.')
q('var04', 'var', S, ['36\n37', '37\n37', '36\n36', '37\n36'], 0,
  '<code>int()</code> corta los decimales; <code>round()</code> redondea al entero más cercano.',
  code='float t = 36.9;\nprintln(int(t));\nprintln(round(t));', run=True)
q('var05', 'var', S, ['1\n2', '0\n2', '1\n0', '2\n1'], 0,
  '<code>%</code> es el resto de la división entera: 7 = 3·2 + 1, y 17 = 3·5 + 2.',
  code='println(7 % 2);\nprintln(17 % 5);', run=True)
q('var06', 'var', 'Hay que guardar si un mandala se graba en positivo o en negativo (Tema 1). ¿Qué tipo usarías?', ['boolean', 'char', 'int', 'String'], 0,
  'Solo hay dos posibilidades, así que basta un <code>boolean</code> (por ejemplo <code>boolean positivo = true;</code>). El tipo de coloración (C, G o H) sí sería un <code>char</code>.')
q('var07', 'var', S, ['15', '10', '16', '11'], 0,
  '<code>x += 5</code> suma 5 (15). <code>x++</code> suma 1 y <code>x--</code> resta 1: se compensan.',
  code='int x = 10;\nx += 5;\nx++;\nx--;\nprintln(x);', run=True)
q('var08', 'var', S, ['66', 'B', 'A1', 'Error'], 0,
  'Un <code>char</code> más un <code>int</code> da un <code>int</code>: el código del carácter. \'A\' es 65, así que sale 66.',
  code="char c = 'A';\nprintln(c + 1);", run=True)

# ------------------------------------------------------------------ DIBUJO
q('dib01', 'dib', 'En un lienzo de 400 × 300, ¿dónde está el punto (0, 300)?', ['Abajo a la izquierda', 'Arriba a la izquierda', 'Abajo a la derecha', 'Fuera del lienzo por arriba'], 0,
  'El origen está arriba a la izquierda y la y crece hacia abajo, así que y = 300 es el borde de abajo.')
q('dib02', 'dib', '<code>rect(100, 50, 40, 20);</code> ¿Qué son 100 y 50?', ['La esquina superior izquierda', 'El centro', 'La esquina inferior derecha', 'El ancho y el alto'], 0,
  'Por defecto <code>rect</code> se coloca por la esquina superior izquierda (<code>rectMode(CORNER)</code>). <code>ellipse</code>, en cambio, por el centro.')
q('dib03', 'dib', '¿De qué color sale el círculo?', ['Rojo', 'Azul', 'Blanco', 'No se ve'], 0,
  'El estilo vale para lo que se dibuja <b>después</b>. El <code>fill</code> azul llega tarde: solo afectaría a otra forma posterior.',
  code='fill(255, 0, 0);\nellipse(50, 50, 40, 40);\nfill(0, 0, 255);')
q('dib04', 'dib', '¿Qué dibuja <code>ellipse(200, 150, 100, 50)</code>?', ['Una elipse centrada en (200, 150), 100 de ancho y 50 de alto', 'Un círculo de radio 100', 'Una elipse con la esquina en (200, 150)', 'Una elipse de 200 × 150'], 0,
  'Los dos primeros números son el centro; los otros dos, el ancho y el alto (diámetros, no radios).')
q('dib05', 'dib', 'Un sketch con <code>draw()</code> dibuja un círculo en <code>(mouseX, mouseY)</code> y deja rastro. ¿Por qué?', ['Falta background() al principio de draw()', 'Falta noStroke()', 'Falta size() en draw()', 'draw() solo se ejecuta una vez'], 0,
  'Cada fotograma se pinta encima del anterior. Si <code>draw()</code> empieza con <code>background()</code>, se borra todo cada vez.')
q('dib06', 'dib', '¿Qué hace <code>stroke(0); noFill();</code> antes de <code>rect(...)</code>?', ['Un rectángulo con borde negro y sin relleno', 'Un rectángulo negro relleno', 'Nada: el rectángulo no se ve', 'Un rectángulo blanco sin borde'], 0,
  '<code>stroke(0)</code> pone el borde negro y <code>noFill()</code> quita el relleno: queda solo el contorno.')

# ------------------------------------------------------------------ CONDICIONALES
q('cond01', 'cond', S, ['45Más grande que 35', 'Más grande que 35', '45Más grande que 60', '4535 o menos'], 0,
  '<code>print</code> no salta de línea, así que el 45 queda pegado. 45 > 35 es cierto y la cadena se para ahí: la rama de 60 nunca se alcanza.',
  code='int x = 45;\nprint(x);\nif (x > 35) {\n  println("Más grande que 35");\n} else if (x > 60) {\n  println("Más grande que 60");\n} else {\n  println("35 o menos");\n}', run=True)
q('cond02', 'cond', 'Con <code>int x = 7/2;</code>, ¿qué vale <code>(4 &gt; x) &amp;&amp; (x &gt; 3)</code>?', ['false', 'true', 'Error', '3.5'], 0,
  '<code>7/2</code> entre enteros es 3. <code>4 &gt; 3</code> es cierto pero <code>3 &gt; 3</code> es falso, y con <code>&amp;&amp;</code> basta una falsa.')
q('cond03', 'cond', S, ['true\nfalse\ntrue', 'true\ntrue\ntrue', 'false\nfalse\ntrue', 'true\nfalse\nfalse'], 0,
  '<code>&amp;&amp;</code> pide las dos; <code>||</code>, al menos una; <code>!</code> da la vuelta.',
  code='boolean a = true, b = false;\nprintln(a || b);\nprintln(a && b);\nprintln(!b);', run=True)
q('cond04', 'cond', S, ['12.0\n15.0', '12.0\n12.0', '9.0\n15.0', '12\n15'], 0,
  'Con \'M\' entra en su case y el <code>break</code> lo saca. Con \'X\' no hay case, así que va a <code>default</code>. precio es float: sale con decimal.',
  code="float precio(char t) {\n  float p;\n  switch (t) {\n    case 'S':\n      p = 9;\n      break;\n    case 'M':\n      p = 12;\n      break;\n    default:\n      p = 15;\n  }\n  return p;\n}\nvoid setup() {\n  println(precio('M'));\n  println(precio('X'));\n  exit();\n}")
Q1[-1]['run'] = Q1[-1]['code'].replace('  exit();\n}', '  exit();\n}', 1)
q('cond05', 'cond', S, ['dos\ntres', 'dos', 'dos\ntres\notro', 'tres'], 0,
  'Al <code>case 2</code> le falta el <code>break</code>: después de "dos" sigue ejecutando el siguiente case hasta encontrar un <code>break</code>.',
  code='int n = 2;\nswitch (n) {\n  case 1:\n    println("uno");\n    break;\n  case 2:\n    println("dos");\n  case 3:\n    println("tres");\n    break;\n  default:\n    println("otro");\n}', run=True)
q('cond06', 'cond', 'La máquina se para si A está encendido y B y C apagados (Tema 3). ¿Qué expresión es?', ['A && !B && !C', 'A || !B || !C', 'A && (B || C)', '!(A && B && C)'], 0,
  '«y» es <code>&amp;&amp;</code> y «apagado» es <code>!</code>. Las tres condiciones tienen que cumplirse a la vez.')
q('cond07', 'cond', '¿Cómo se comprueba que x está entre 3 y 8 (sin incluirlos)?', ['x > 3 && x < 8', '3 < x < 8', 'x > 3 || x < 8', 'x > 3 & < 8'], 0,
  'Hay que escribir las dos comparaciones enteras y unirlas con <code>&amp;&amp;</code>. Con <code>||</code> sería cierto para cualquier número.')
q('cond08', 'cond', '¿Cómo se compara si el String <code>nombre</code> es "Ana"?', ['nombre.equals("Ana")', 'nombre == "Ana"', 'nombre = "Ana"', 'equals(nombre, "Ana")'], 0,
  'Un String es un objeto: <code>==</code> compara si es el mismo objeto, no si tiene el mismo texto. Se usa <code>.equals()</code>.')

# ------------------------------------------------------------------ ARRAYS Y BUCLES
q('arr01', 'arr', S, ['8\n5', '7\n4', '8\n4', '7\n5'], 0,
  '<code>length</code> es el número de elementos (8). La posición 2 es el tercero: 5.',
  code='int[] notas = {8, 4, 5, 5, 3, 1, 9, 9};\nprintln(notas.length);\nprintln(notas[2]);', run=True)
q('arr02', 'arr', '<code>int[] v = new int[5];</code> ¿Qué pasa con <code>v[5] = 1;</code>?', ['ArrayIndexOutOfBoundsException', 'Se añade una sexta casilla', 'Se guarda en la última', 'Nada'], 0,
  'Las posiciones van de 0 a 4. La 5 no existe: el programa se para con ese error.')
q('arr03', 'arr', S, ['0 2 4 6 8', '0 1 2 3 4', '2 4 6 8 10', '0 2 4 6 8 10'], 0,
  'Empieza en 0, suma 2 cada vuelta y para cuando i ya no es menor que 10: 0, 2, 4, 6, 8.',
  code='for (int i = 0; i < 10; i += 2) {\n  print(i + " ");\n}', run=True)
q('arr04', 'arr', S, ['30', '0', '10', '60'], 0,
  'Acumula 0 + 1 + … + 4 = 10 y lo multiplica por 3 al final: 30. (Ojo: la multiplicación está fuera del bucle.)',
  code='int s = 0;\nfor (int i = 0; i < 5; i++) {\n  s += i;\n}\ns = s * 3;\nprintln(s);', run=True)
q('arr05', 'arr', 'Para buscar el máximo de <code>v</code>, ¿con qué valor se inicializa <code>max</code>?', ['v[0]', '0', '-1', 'v.length'], 0,
  'Con el primer elemento. Si empezaras en 0 y todos fueran negativos, el resultado sería 0, que ni siquiera está en el array.')
q('arr06', 'arr', S, ['243 5', '81 4', '243 6', '729 6'], 0,
  'n pasa por 3, 9, 27, 81 y 243 (5 vueltas). Con 243 la condición <code>n &lt; 100</code> ya es falsa.',
  code='int n = 1, k = 0;\nwhile (n < 100) {\n  n = n * 3;\n  k++;\n}\nprintln(n + " " + k);', run=True)
q('arr07', 'arr', S, ['1 4 9 16', '0 1 4 9', '1 2 3 4', '16 9 4 1'], 0,
  'Cada casilla i guarda (i+1)². Después se escriben en orden.',
  code='int[] c = new int[4];\nfor (int i = 0; i < c.length; i++) {\n  c[i] = (i + 1) * (i + 1);\n}\nfor (int i = 0; i < c.length; i++) {\n  print(c[i] + " ");\n}', run=True)
q('arr08', 'arr', '¿Cuál declara bien un array de 10 float?', ['float[] v = new float[10];', 'float v = new float[10];', 'float[10] v;', 'float[] v = float[10];'], 0,
  'El tipo lleva corchetes (<code>float[]</code>) y el tamaño va con <code>new</code>.')
q('arr09', 'arr', S, ['5.5', '5.0', '5', '44'], 0,
  'La suma es 44. <code>float(suma)</code> la convierte antes de dividir, así que no hay división entera: 44 / 8 = 5.5.',
  code='int[] n = {8, 4, 5, 5, 3, 1, 9, 9};\nint suma = 0;\nfor (int i = 0; i < n.length; i++) {\n  suma += n[i];\n}\nprintln(float(suma) / n.length);', run=True)
q('arr10', 'arr', S, ['3', '2', '4', '9'], 0,
  'Cuenta los elementos mayores o iguales que 5: 8, 5 y 9.',
  code='int[] n = {8, 4, 5, 3, 9};\nint c = 0;\nfor (int i = 0; i < n.length; i++) {\n  if (n[i] >= 5) {\n    c++;\n  }\n}\nprintln(c);', run=True)

# ------------------------------------------------------------------ MATRICES
q('mat01', 'mat', S, ['16***\n*9**\n**4*\n***1', '1***\n*4**\n**9*\n***16', '16941', '****\n****\n****\n****'], 0,
  'El primer bucle guarda los cuadrados al revés: nums = {16, 9, 4, 1}. En la cuadrícula, solo la diagonal (i == j) escribe el número.',
  code='int max = 4, i, j;\nint[] nums = new int[max];\nfor (i = 1; i <= max; i++) {\n  nums[max - i] = i * i;\n}\nfor (j = 0; j < max; j++) {\n  for (i = 0; i < max; i++) {\n    if (i == j) { print(nums[i]); }\n    else { print("*"); }\n  }\n  println();\n}', run=True)
q('mat02', 'mat', 'Un for de 6 vueltas dentro de otro de 4 vueltas. ¿Cuántas veces se ejecuta el cuerpo de dentro?', ['24', '10', '6', '4'], 0,
  'Por cada vuelta de fuera, el de dentro da todas las suyas: 4 × 6 = 24.')
q('mat03', 'mat', S, ['2\n3\n12', '3\n2\n12', '2\n3\n-30', '6\n3\n12'], 0,
  '<code>m.length</code> es el número de filas (2) y <code>m[0].length</code> el de columnas (3). <code>m[1][2]</code>: fila 1, columna 2.',
  code='int[][] m = {{45, 31, 18}, {22, -30, 12}};\nprintln(m.length);\nprintln(m[0].length);\nprintln(m[1][2]);', run=True)
q('mat04', 'mat', '¿Cuál es la forma <b>incorrecta</b> de declarar una matriz de enteros (Tema 5)?', ['int arrayEnters = {{45, 31}, {22, -30}};', 'int[][] a = {{45, 31}, {22, -30}};', 'int[][] a; a = new int[6][6];', 'int[][] a = new int[6][6];'], 0,
  'Le faltan los corchetes: <code>int arrayEnters</code> es un solo entero y no puede guardar una matriz.')
q('mat05', 'mat', 'A es <code>new int[12][13]</code>. ¿Cómo se declara su transpuesta B?', ['new int[13][12]', 'new int[12][13]', 'new int[13][13]', 'new int[25]'], 0,
  'La transpuesta cambia filas por columnas: las 13 columnas de A son las 13 filas de B.')
q('mat06', 'mat', S, ['0 1 2 \n1 2 3 \n', '0 1 2\n0 1 2', '0 0 0 \n1 1 1 \n', '0 1 \n1 2 \n2 3 \n'], 0,
  'Dos filas (f = 0, 1) de tres columnas; cada casilla escribe f + c. El <code>println()</code> va después del bucle de dentro: un salto por fila.',
  code='for (int f = 0; f < 2; f++) {\n  for (int c = 0; c < 3; c++) {\n    print((f + c) + " ");\n  }\n  println();\n}', run=True)
Q1[-1]['o'][0] = '0 1 2\n1 2 3'
q('mat07', 'mat', 'En el ejemplo del Tema 5 (700 × 300, <code>desp_i = width/10</code>, <code>desp_j = height/10</code>), ¿cuántos círculos se dibujan?', ['100', '70', '30', '1000'], 0,
  'El bucle de i va de 0 a 700 de 70 en 70 (10 vueltas) y el de j de 0 a 300 de 30 en 30 (10 vueltas): 10 × 10 = 100.')
