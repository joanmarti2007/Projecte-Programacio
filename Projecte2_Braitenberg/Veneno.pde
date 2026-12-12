// ===================================================================
// Clase Veneno (Parte 3): como la Comida, pero quita salud
// ===================================================================

class Veneno {
  PVector posicion;      // x e y en un solo PVector

  Veneno(float x, float y) {
    posicion = new PVector(x, y);
  }

  // Un círculo rojo
  void dibujar() {
    noStroke();
    fill(230, 60, 60);
    circle(posicion.x, posicion.y, TAM_VENENO);
  }
}
