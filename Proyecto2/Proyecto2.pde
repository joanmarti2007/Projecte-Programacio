// Autor: Joan Martí
// Proyecto 2 – Fundamentos de Programación 2026-27 (1.º GEDI)
// Braitenberg & Algoritmos Genéticos
//
// PARTE 1 – El primer Agente
// Un Agente (círculo) persigue el ratón con un movimiento suave y un ligero
// retraso, usando la "Reynolds's Steering Formula":
//   deseado     = (target - posición) normalizado * velocidad máxima
//   giro        = deseado - velocidad   (limitado a la fuerza máxima)
//   aceleración += giro
//   velocidad   += aceleración (limitada a la velocidad máxima)
//   posición    += velocidad
//
// Código escrito con la ayuda de Claude (IA), a partir del enunciado del
// proyecto y de los ejemplos de Steering Behaviors de Craig Reynolds.

// ---------- Parámetros (en MAYÚSCULAS, Parte 5) ----------
float AGENT_SIZE      = 16;    // diámetro del Agente
float AGENT_MAX_SPEED = 4;     // velocidad máxima (píxeles por fotograma)
float AGENT_MAX_FORCE = 0.15;  // fuerza máxima de giro: cuanto más baja, más suave y más curva

boolean MOSTRAR_VECTORES = true;  // tecla 'v': ver los vectores velocidad y deseado

Agente agente;

void setup() {
  size(800, 600);
  agente = new Agente(width / 2, height / 2);
}

void draw() {
  background(30);

  PVector target = new PVector(mouseX, mouseY);

  agente.perseguir(target);  // calcula la aceleración hacia el target
  agente.mover();            // aplica aceleración → velocidad → posición
  agente.dibujar();

  // Target: una pequeña cruz donde está el ratón
  stroke(255, 200, 0);
  line(mouseX - 6, mouseY, mouseX + 6, mouseY);
  line(mouseX, mouseY - 6, mouseX, mouseY + 6);

  if (MOSTRAR_VECTORES) {
    agente.dibujarVectores(target);
  }
}

void keyPressed() {
  if (key == 'v' || key == 'V') {
    MOSTRAR_VECTORES = !MOSTRAR_VECTORES;
  }
}
