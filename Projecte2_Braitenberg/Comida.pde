// ===================================================================
// Clase Comida (Parte 2): está quieta hasta que un agente se la come
// ===================================================================

class Comida {
  PVector posicion;      // x e y en un solo PVector

  Comida(float x, float y) {
    posicion = new PVector(x, y);
  }

  // Un círculo verde
  void dibujar() {
    noStroke();
    fill(70, 200, 90);
    circle(posicion.x, posicion.y, TAM_COMIDA);
  }
}
