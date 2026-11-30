// Autor: Joan Martí
// Clase Agente – Proyecto 2, Parte 1
// Código escrito con la ayuda de Claude (IA).

class Agente {
  // ---------- Datos ----------
  PVector posicion;
  PVector velocidad;
  PVector aceleracion;
  float maxVelocidad;   // limita el vector velocidad
  float maxFuerza;      // limita el vector giro (steering)
  float tam;

  // ---------- Constructor ----------
  Agente(float x, float y) {
    posicion    = new PVector(x, y);
    velocidad   = PVector.random2D();   // empieza moviéndose en una dirección aleatoria
    aceleracion = new PVector(0, 0);
    maxVelocidad = AGENT_MAX_SPEED;
    maxFuerza    = AGENT_MAX_FORCE;
    tam          = AGENT_SIZE;
  }

  // ---------- Funciones ----------

  // Suma una fuerza a la aceleración de este fotograma.
  void aplicarFuerza(PVector fuerza) {
    aceleracion.add(fuerza);
  }

  // Vector "deseado": de la posición al target, con módulo = velocidad máxima.
  PVector direccionDeseada(PVector target) {
    PVector deseado = PVector.sub(target, posicion);
    deseado.setMag(maxVelocidad);
    return deseado;
  }

  // Reynolds: giro = deseado - velocidad, limitado a la fuerza máxima.
  // Cuando el Agente ya está encarado al target, deseado ≈ velocidad y el giro tiende a 0.
  PVector calcularGiro(PVector target) {
    PVector giro = PVector.sub(direccionDeseada(target), velocidad);
    giro.limit(maxFuerza);
    return giro;
  }

  // Hace que el Agente quiera ir hacia el target.
  void perseguir(PVector target) {
    aplicarFuerza(calcularGiro(target));
  }

  // Integra el movimiento: aceleración → velocidad → posición.
  void mover() {
    velocidad.add(aceleracion);
    velocidad.limit(maxVelocidad);
    posicion.add(velocidad);
    aceleracion.mult(0);  // la aceleración se recalcula en cada fotograma
  }

  void dibujar() {
    noStroke();
    fill(80, 220, 120);
    circle(posicion.x, posicion.y, tam);
  }

  // Para entender la Figura 2 del enunciado:
  // blanco = velocidad, azul = dirección deseada, rojo = giro (aumentado para que se vea).
  void dibujarVectores(PVector target) {
    float escala = 10;
    PVector deseado = direccionDeseada(target);
    PVector giro = PVector.sub(deseado, velocidad);
    giro.limit(maxFuerza);

    flecha(posicion, PVector.mult(velocidad, escala), color(255));
    flecha(posicion, PVector.mult(deseado, escala), color(80, 160, 255));
    flecha(PVector.add(posicion, PVector.mult(velocidad, escala)),
           PVector.mult(giro, escala * 20), color(255, 80, 80));
  }

  void flecha(PVector origen, PVector v, color c) {
    stroke(c);
    strokeWeight(2);
    PVector fin = PVector.add(origen, v);
    line(origen.x, origen.y, fin.x, fin.y);
    pushMatrix();
    translate(fin.x, fin.y);
    rotate(v.heading());
    line(0, 0, -6, -4);
    line(0, 0, -6, 4);
    popMatrix();
    strokeWeight(1);
  }
}
