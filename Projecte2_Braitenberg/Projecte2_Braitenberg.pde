// ===================================================================
// PROYECTO 2 · Braitenberg y algoritmos genéticos
// Fundamentos de Programación · 1.º GEDI · Elisava 2026-27
//
// PROCEDENCIA DEL CÓDIGO
// Este código se ha escrito con la ayuda de Claude (asistente de IA de
// Anthropic): propuso la estructura y el código, y lo hemos revisado,
// probado y adaptado al enunciado.
//
// Visto en clase:
//  - Variables, condicionales, bucles for, funciones con y sin retorno (M1–M7)
//  - Clases, constructor, métodos, new y arrays de objetos (M9, Tema 7)
//  - Buscar el mínimo de una lista guardando su posición (esquemas de búsqueda)
//  - Estados con una variable, como en el Proyecto 1
//  - PVector, add, sub, mult, normalize, limit y la fórmula de steering de
//    Craig Reynolds (presentación «Taller 1: vectores»)
//
// NO visto en clase (referencia de Processing):
//  - ArrayList: add, get, size, remove (el enunciado da la pista de usarla)
//  - pushMatrix, translate, rotate, popMatrix y heading(): girar el triángulo
//    hacia donde va el agente (el enunciado anuncia «rotaciones»)
//  - final: variables que no cambian (lo explica el enunciado, Parte 5)
//  - PVector.dist(): distancia entre dos PVector
//
// Pestañas: Projecte2_Braitenberg (esta), Agente, Comida, Veneno
//
// Teclas: G gráfica · R rangos y ADN · D medias · M menú · clic: añadir comida
// ===================================================================


// ===== Parte 5: parámetros del ecosistema =====
// Todos los números del juego están aquí arriba, en MAYÚSCULAS.
// Para cambiar cómo se comporta el ecosistema, solo hay que tocar esto.

// Población
final int NUM_AGENTES = 20;        // agentes al empezar
final int MAX_AGENTES = 60;        // tope: así la pantalla no se llena
final int MIN_AGENTES = 2;         // si quedan menos, llega uno nuevo con ADN aleatorio

// Comida y veneno
final int NUM_COMIDA = 100;        // al empezar
final int NUM_VENENO = 20;
final int MAX_COMIDA = 150;        // tope al regenerarse
final int MAX_VENENO = 40;
final float PROB_COMIDA = 0.1;     // probabilidad de que aparezca comida en cada fotograma
final float PROB_VENENO = 0.015;   // mucho menor: si no, el veneno llena el mapa

// Tamaños (en píxeles)
final float TAM_AGENTE = 14;
final float TAM_COMIDA = 8;
final float TAM_VENENO = 8;

// Salud: 1 es el 100 % y 0 es la muerte
final float HAMBRE = 0.0025;       // salud que pierde en cada fotograma (envejece)
final float SALUD_COMIDA = 0.2;    // salud que gana al comer
final float SALUD_VENENO = -0.8;   // salud que pierde con el veneno (con -0.5 a veces no aprende a huir)

// Movimiento
final float MAX_FUERZA = 0.25;     // lo rápido que puede girar
final float MARGEN = 40;           // a menos de esta distancia del borde, vuelve hacia el centro
final float FUERZA_BORDE = 6;      // más fuerte que cualquier gen, para que no se escape

// ADN y evolución (Partes 8 y 9)
final float PROB_HIJO = 0.002;     // probabilidad de tener un hijo en cada fotograma
final float MUT_VELOCIDAD = 0.2;   // tamaño de las mutaciones al nacer
final float MUT_FUERZA = 0.2;
final float MUT_RANGO = 10;

// Gráfica (Parte 6)
final int CADA = 60;               // fotogramas entre dos puntos de la gráfica


// ===== El mundo =====
// ArrayList: como un array, pero puede crecer y encoger (add y remove)
ArrayList<Agente> agentes = new ArrayList<Agente>();
ArrayList<Comida> comidas = new ArrayList<Comida>();
ArrayList<Veneno> venenos = new ArrayList<Veneno>();

// Historia de la población para la gráfica (Parte 6)
ArrayList<Float> historiaComida = new ArrayList<Float>();   // media del gen fuerzaComida
ArrayList<Float> historiaVeneno = new ArrayList<Float>();   // media del gen fuerzaVeneno
ArrayList<Float> historiaAgentes = new ArrayList<Float>();  // número de agentes

// Medias del ADN de la población (las calcula calcularMedias)
float mediaVelocidad, mediaFComida, mediaFVeneno, mediaRComida, mediaRVeneno;

// ===== Estados (Parte 6), como en el Proyecto 1 =====
final int MENU = 0;
final int MUNDO = 1;
final int GRAFICA = 2;
int estado = MENU;

boolean partidaEmpezada = false;   // para saber si se puede «continuar»
boolean verRangos = false;         // tecla R
boolean verMedias = false;         // tecla D
int tiempo = 0;                    // fotogramas que lleva la partida

// Botones del menú
final float BOTON_X = 350;
final float BOTON_Y1 = 330;        // «Nueva partida»
final float BOTON_Y2 = 410;        // «Continuar»
final float BOTON_W = 300;
final float BOTON_H = 56;


void setup() {
  size(1000, 700);
}

void draw() {
  if (estado == MENU) {
    dibujarMenu();
  } else {
    actualizarMundo();             // el mundo sigue vivo también mientras miras la gráfica
    if (estado == MUNDO) {
      dibujarMundo();
    } else {
      dibujarGrafica();
    }
  }
}


// ===== Empezar una partida =====
void nuevaPartida() {
  agentes.clear();
  comidas.clear();
  venenos.clear();
  historiaComida.clear();
  historiaVeneno.clear();
  historiaAgentes.clear();
  tiempo = 0;

  // Parte 7: una población de agentes en posiciones aleatorias
  for (int i = 0; i < NUM_AGENTES; i++) {
    agentes.add(agenteAleatorio());
  }
  // Parte 2: 100 comidas · Parte 3: 20 venenos
  for (int i = 0; i < NUM_COMIDA; i++) {
    comidas.add(new Comida(random(MARGEN, width - MARGEN), random(MARGEN, height - MARGEN)));
  }
  for (int i = 0; i < NUM_VENENO; i++) {
    venenos.add(new Veneno(random(MARGEN, width - MARGEN), random(MARGEN, height - MARGEN)));
  }

  partidaEmpezada = true;
  estado = MUNDO;
}

// Parte 8, punto 8: un agente con el ADN aleatorio, dentro de unos rangos
Agente agenteAleatorio() {
  return new Agente(random(MARGEN, width - MARGEN), random(MARGEN, height - MARGEN),
                    random(1, 5),       // velocidad máxima
                    random(-5, 5),      // fuerza de atracción a la comida
                    random(-5, 5),      // fuerza de atracción al veneno
                    random(10, 200),    // rango de detección de la comida
                    random(10, 200));   // rango de detección del veneno
}


// ===== Un fotograma de simulación =====
void actualizarMundo() {
  // Parte 4: el ecosistema se regenera
  regenerarComida();
  regenerarVeneno();

  // Recorremos la lista hacia atrás porque puede que borremos agentes:
  // al borrar el i, los de detrás se mueven y no nos saltamos ninguno.
  for (int i = agentes.size() - 1; i >= 0; i--) {
    Agente a = agentes.get(i);
    a.evitarBordes();              // Parte 2, punto 7
    a.percibir();                  // Partes 2 y 3: ir a la comida, huir del veneno
    a.actualizar();                // mover y envejecer
    a.comer();                     // Partes 2 y 3: lo que toca, se lo come
    a.reproducir();                // Parte 9: a veces tiene un hijo
    if (a.muerto) {                // Parte 8, punto 7
      comidas.add(new Comida(a.posicion.x, a.posicion.y));   // al morir se convierte en comida
      agentes.remove(i);
    }
  }

  // Para que la población no se extinga del todo
  if (agentes.size() < MIN_AGENTES) {
    agentes.add(agenteAleatorio());
  }

  tiempo++;
  if (tiempo % CADA == 0) {        // Parte 6: cada 60 fotogramas, un punto de la gráfica
    guardarHistoria();
  }
}

// Parte 4: probabilidad = preguntar si random(1) es menor que un valor
void regenerarComida() {
  if (random(1) < PROB_COMIDA && comidas.size() < MAX_COMIDA) {
    comidas.add(new Comida(random(MARGEN, width - MARGEN), random(MARGEN, height - MARGEN)));
  }
}

void regenerarVeneno() {
  if (random(1) < PROB_VENENO && venenos.size() < MAX_VENENO) {
    venenos.add(new Veneno(random(MARGEN, width - MARGEN), random(MARGEN, height - MARGEN)));
  }
}


// ===== Medias del ADN (Parte 6 y extra) =====
void calcularMedias() {
  mediaVelocidad = 0;
  mediaFComida = 0;
  mediaFVeneno = 0;
  mediaRComida = 0;
  mediaRVeneno = 0;
  int n = agentes.size();
  if (n == 0) {
    return;
  }
  for (int i = 0; i < n; i++) {
    Agente a = agentes.get(i);
    mediaVelocidad += a.maxVelocidad;
    mediaFComida += a.fuerzaComida;
    mediaFVeneno += a.fuerzaVeneno;
    mediaRComida += a.rangoComida;
    mediaRVeneno += a.rangoVeneno;
  }
  mediaVelocidad /= n;
  mediaFComida /= n;
  mediaFVeneno /= n;
  mediaRComida /= n;
  mediaRVeneno /= n;
}

void guardarHistoria() {
  calcularMedias();
  historiaComida.add(mediaFComida);
  historiaVeneno.add(mediaFVeneno);
  historiaAgentes.add(float(agentes.size()));
}


// ===== Dibujar el mundo =====
void dibujarMundo() {
  background(24, 26, 31);

  for (int i = 0; i < comidas.size(); i++) {
    comidas.get(i).dibujar();
  }
  for (int i = 0; i < venenos.size(); i++) {
    venenos.get(i).dibujar();
  }
  for (int i = 0; i < agentes.size(); i++) {
    agentes.get(i).dibujar();
  }

  // Información de arriba y teclas de abajo
  fill(255);
  textSize(14);
  textAlign(LEFT, TOP);
  text("Agentes: " + agentes.size() + "   Comida: " + comidas.size() + "   Veneno: " + venenos.size()
       + "   Tiempo: " + tiempo / 60 + " s", 12, 10);
  fill(170);
  textAlign(LEFT, BOTTOM);
  text("G gráfica · R rangos y ADN · D medias · M menú · clic: añadir comida", 12, height - 10);

  if (verMedias) {
    dibujarMedias();
  }
}

// Extra: la media de los parámetros de toda la población (tecla D)
void dibujarMedias() {
  calcularMedias();
  float x = width - 270;
  float y = 36;
  noStroke();
  fill(0, 180);
  rect(x, y, 258, 150, 8);
  fill(255);
  textSize(14);
  textAlign(LEFT, TOP);
  text("Media de la población", x + 12, y + 10);
  fill(210);
  text("Velocidad máxima:  " + nf(mediaVelocidad, 0, 2), x + 12, y + 36);
  text("Fuerza comida:     " + nf(mediaFComida, 0, 2), x + 12, y + 58);
  text("Fuerza veneno:     " + nf(mediaFVeneno, 0, 2), x + 12, y + 80);
  text("Rango comida:      " + round(mediaRComida), x + 12, y + 102);
  text("Rango veneno:      " + round(mediaRVeneno), x + 12, y + 124);
}


// ===== Parte 6: menú =====
void dibujarMenu() {
  background(24, 26, 31);
  textAlign(CENTER, CENTER);
  fill(255);
  textSize(40);
  text("Braitenberg y algoritmos genéticos", width / 2, 190);
  fill(170);
  textSize(16);
  text("Los agentes aprenden solos a comer (verde) y a esquivar el veneno (rojo)", width / 2, 245);

  dibujarBoton("Nueva partida (N)", BOTON_Y1, true);
  dibujarBoton("Continuar (C)", BOTON_Y2, partidaEmpezada);
}

void dibujarBoton(String texto, float y, boolean activo) {
  noStroke();
  if (!activo) {
    fill(60);                                   // apagado: no se puede pulsar
  } else if (dentro(BOTON_X, y, BOTON_W, BOTON_H)) {
    fill(80, 190, 110);                         // el ratón está encima
  } else {
    fill(50, 150, 85);
  }
  rect(BOTON_X, y, BOTON_W, BOTON_H, 10);
  fill(255);
  textSize(20);
  textAlign(CENTER, CENTER);
  text(texto, BOTON_X + BOTON_W / 2, y + BOTON_H / 2);
}

// ¿Está el ratón dentro del rectángulo? (como en los problemas del Tema 6)
boolean dentro(float x, float y, float w, float h) {
  return mouseX > x && mouseX < x + w && mouseY > y && mouseY < y + h;
}


// ===== Parte 6: gráfica de evolución =====
final float G_IZQ = 80;
final float G_DER = 900;
final float G_ARRIBA = 70;
final float G_ABAJO = 600;

void dibujarGrafica() {
  background(255);
  textSize(14);

  // Ejes
  stroke(0);
  strokeWeight(1);
  line(G_IZQ, G_ARRIBA, G_IZQ, G_ABAJO);
  line(G_IZQ, G_ABAJO, G_DER, G_ABAJO);
  line(G_DER, G_ARRIBA, G_DER, G_ABAJO);

  // Eje izquierdo: fuerzas de -5 a 5. La línea del 0 separa atraer de huir.
  float y0 = map(0, -5, 5, G_ABAJO, G_ARRIBA);
  stroke(210);
  line(G_IZQ, y0, G_DER, y0);
  fill(0);
  textAlign(RIGHT, CENTER);
  text("5", G_IZQ - 8, G_ARRIBA);
  text("0", G_IZQ - 8, y0);
  text("-5", G_IZQ - 8, G_ABAJO);
  // Eje derecho: número de agentes
  textAlign(LEFT, CENTER);
  text(MAX_AGENTES, G_DER + 8, G_ARRIBA);
  text("0", G_DER + 8, G_ABAJO);

  textAlign(CENTER, TOP);
  text("Tiempo (un punto cada " + CADA + " fotogramas)", (G_IZQ + G_DER) / 2, G_ABAJO + 12);
  textSize(20);
  textAlign(LEFT, BOTTOM);
  text("Evolución de la población", G_IZQ, G_ARRIBA - 24);

  if (historiaComida.size() < 2) {
    textSize(16);
    textAlign(CENTER, CENTER);
    text("Todavía no hay datos: espera unos segundos", (G_IZQ + G_DER) / 2, (G_ARRIBA + G_ABAJO) / 2);
  } else {
    dibujarLinea(historiaComida, -5, 5, color(0, 160, 60));
    dibujarLinea(historiaVeneno, -5, 5, color(220, 40, 40));
    dibujarLinea(historiaAgentes, 0, MAX_AGENTES, color(60, 90, 220));
  }

  // Leyenda
  textSize(14);
  dibujarLeyenda("Fuerza hacia la comida (media)", color(0, 160, 60), 0);
  dibujarLeyenda("Fuerza hacia el veneno (media)", color(220, 40, 40), 1);
  dibujarLeyenda("Número de agentes (eje derecho)", color(60, 90, 220), 2);
  fill(120);
  textAlign(RIGHT, BOTTOM);
  text("G volver al mundo · M menú", width - 12, height - 10);
}

// Una línea de la gráfica: un segmento entre cada par de valores seguidos.
// map convierte cada valor en una posición de la pantalla.
void dibujarLinea(ArrayList<Float> datos, float minimo, float maximo, color c) {
  stroke(c);
  strokeWeight(2);
  int n = datos.size();
  for (int i = 0; i < n - 1; i++) {
    float x1 = map(i, 0, n - 1, G_IZQ, G_DER);
    float y1 = map(datos.get(i), minimo, maximo, G_ABAJO, G_ARRIBA);
    float x2 = map(i + 1, 0, n - 1, G_IZQ, G_DER);
    float y2 = map(datos.get(i + 1), minimo, maximo, G_ABAJO, G_ARRIBA);
    line(x1, y1, x2, y2);
  }
  strokeWeight(1);
}

void dibujarLeyenda(String texto, color c, int fila) {
  float y = G_ABAJO + 44 + fila * 20;
  stroke(c);
  strokeWeight(3);
  line(G_IZQ, y, G_IZQ + 30, y);
  strokeWeight(1);
  fill(0);
  textAlign(LEFT, CENTER);
  text(texto, G_IZQ + 40, y);
}


// ===== Ratón y teclado =====
void mousePressed() {
  if (estado == MENU) {
    if (dentro(BOTON_X, BOTON_Y1, BOTON_W, BOTON_H)) {
      nuevaPartida();
    } else if (partidaEmpezada && dentro(BOTON_X, BOTON_Y2, BOTON_W, BOTON_H)) {
      estado = MUNDO;
    }
  } else if (estado == MUNDO) {
    comidas.add(new Comida(mouseX, mouseY));    // interactividad: dejar comida con el ratón
  }
}

void keyPressed() {
  if (estado == MENU) {
    if (key == 'n' || key == 'N') {
      nuevaPartida();
    } else if ((key == 'c' || key == 'C') && partidaEmpezada) {
      estado = MUNDO;
    }
  } else {
    if (key == 'g' || key == 'G') {
      if (estado == MUNDO) {
        estado = GRAFICA;
      } else {
        estado = MUNDO;
      }
    } else if (key == 'r' || key == 'R') {
      verRangos = !verRangos;
    } else if (key == 'd' || key == 'D') {
      verMedias = !verMedias;
    } else if (key == 'm' || key == 'M') {
      estado = MENU;
    }
  }
}
