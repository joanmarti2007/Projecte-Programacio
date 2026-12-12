// ===================================================================
// Clase Agente: el vehículo de Braitenberg (Partes 1, 2, 3, 8 y 9)
// ===================================================================

class Agente {

  // ----- Movimiento con vectores (Parte 1) -----
  PVector posicion;      // dónde está
  PVector velocidad;     // cuánto se mueve en cada fotograma
  PVector aceleracion;   // cuánto cambia la velocidad en cada fotograma
  float maxFuerza;       // lo rápido que puede girar

  // ----- ADN (Parte 8): cada agente tiene el suyo -----
  float maxVelocidad;    // a. velocidad máxima
  float fuerzaComida;    // b. atracción a la comida (positiva: va hacia ella)
  float fuerzaVeneno;    // c. atracción al veneno (negativa: huye de él)
  float rangoComida;     // d. distancia a la que ve la comida
  float rangoVeneno;     // e. distancia a la que ve el veneno

  // ----- Salud (Parte 2) y muerte (Parte 8) -----
  float salud = 1;       // 1 = 100 % (verde), 0 = 0 % (rojo)
  boolean muerto = false;


  // Constructor: recibe el ADN y le suma una pequeña mutación (Parte 8, punto 6).
  // constrain mantiene cada gen dentro de su rango.
  Agente(float x, float y, float vel, float fC, float fV, float rC, float rV) {
    posicion = new PVector(x, y);
    velocidad = new PVector(random(-1, 1), random(-1, 1));
    aceleracion = new PVector(0, 0);
    maxFuerza = MAX_FUERZA;

    maxVelocidad = constrain(vel + random(-MUT_VELOCIDAD, MUT_VELOCIDAD), 1, 5);
    fuerzaComida = constrain(fC + random(-MUT_FUERZA, MUT_FUERZA), -5, 5);
    fuerzaVeneno = constrain(fV + random(-MUT_FUERZA, MUT_FUERZA), -5, 5);
    rangoComida = constrain(rC + random(-MUT_RANGO, MUT_RANGO), 10, 200);
    rangoVeneno = constrain(rV + random(-MUT_RANGO, MUT_RANGO), 10, 200);
  }


  // ----- Parte 1: la fórmula de steering de Reynolds -----
  // Devuelve la fuerza de giro para ir hacia el objetivo.
  PVector buscar(PVector objetivo) {
    PVector deseada = PVector.sub(objetivo, posicion);   // flecha del agente al objetivo
    deseada.normalize();                                 // longitud 1
    deseada.mult(maxVelocidad);                          // longitud maxVelocidad
    PVector giro = PVector.sub(deseada, velocidad);      // deseada − velocidad
    giro.limit(maxFuerza);                               // no puede girar de golpe
    return giro;
  }

  // Las fuerzas se van sumando a la aceleración
  void aplicarFuerza(PVector fuerza) {
    aceleracion.add(fuerza);
  }

  // Mover: la aceleración cambia la velocidad y la velocidad cambia la posición.
  // También envejece (Parte 2, punto 5) y comprueba si ha muerto (Parte 8, punto 7).
  void actualizar() {
    velocidad.add(aceleracion);
    velocidad.limit(maxVelocidad);
    posicion.add(velocidad);
    aceleracion.mult(0);           // se vuelve a calcular en el siguiente fotograma

    salud = salud - HAMBRE;
    if (salud > 1) {
      salud = 1;
    }
    if (salud <= 0) {
      muerto = true;
    }
  }


  // ----- Partes 2 y 3: percibir la comida y el veneno -----
  void percibir() {
    // Comida: va hacia la más cercana que vea, con la fuerza de su ADN
    int iC = comidaMasCercana();
    if (iC != -1) {
      PVector fuerza = buscar(comidas.get(iC).posicion);
      fuerza.mult(fuerzaComida);
      aplicarFuerza(fuerza);
    }
    // Veneno: lo mismo. Si fuerzaVeneno es negativa, la flecha se da la vuelta y huye.
    // Las dos fuerzas se suman en la aceleración: la dirección final depende de ambas.
    int iV = venenoMasCercano();
    if (iV != -1) {
      PVector fuerza = buscar(venenos.get(iV).posicion);
      fuerza.mult(fuerzaVeneno);
      aplicarFuerza(fuerza);
    }
  }

  // Esquema de búsqueda del mínimo (como en clase), guardando la posición.
  // Solo cuenta lo que está dentro del rango: si no ve nada, devuelve -1.
  int comidaMasCercana() {
    int mejor = -1;
    float menor = rangoComida;
    for (int i = 0; i < comidas.size(); i++) {
      float d = PVector.dist(posicion, comidas.get(i).posicion);
      if (d < menor) {
        menor = d;
        mejor = i;
      }
    }
    return mejor;
  }

  int venenoMasCercano() {
    int mejor = -1;
    float menor = rangoVeneno;
    for (int i = 0; i < venenos.size(); i++) {
      float d = PVector.dist(posicion, venenos.get(i).posicion);
      if (d < menor) {
        menor = d;
        mejor = i;
      }
    }
    return mejor;
  }

  // Lo que toca, se lo come, lo vea o no (Parte 2, punto 4 y Parte 3, punto 4).
  // Hacia atrás porque borramos de la lista.
  void comer() {
    for (int i = comidas.size() - 1; i >= 0; i--) {
      if (PVector.dist(posicion, comidas.get(i).posicion) < (TAM_AGENTE + TAM_COMIDA) / 2) {
        comidas.remove(i);
        salud = salud + SALUD_COMIDA;
      }
    }
    for (int i = venenos.size() - 1; i >= 0; i--) {
      if (PVector.dist(posicion, venenos.get(i).posicion) < (TAM_AGENTE + TAM_VENENO) / 2) {
        venenos.remove(i);
        salud = salud + SALUD_VENENO;     // SALUD_VENENO es negativo: resta
      }
    }
  }


  // ----- Parte 2, punto 7: si se acerca al borde, vuelve hacia el centro -----
  void evitarBordes() {
    if (posicion.x < MARGEN || posicion.x > width - MARGEN ||
        posicion.y < MARGEN || posicion.y > height - MARGEN) {
      PVector centro = new PVector(width / 2, height / 2);
      PVector fuerza = buscar(centro);
      fuerza.mult(FUERZA_BORDE);
      aplicarFuerza(fuerza);
    }
  }


  // ----- Parte 9: descendencia -----
  // Con una probabilidad baja, crea un hijo con su mismo ADN.
  // El constructor le aplica las mutaciones al nacer.
  void reproducir() {
    if (random(1) < PROB_HIJO && agentes.size() < MAX_AGENTES) {
      agentes.add(new Agente(posicion.x, posicion.y, maxVelocidad,
                             fuerzaComida, fuerzaVeneno, rangoComida, rangoVeneno));
    }
  }


  // ----- Dibujar -----
  void dibujar() {
    // Con la tecla R: rangos de percepción (verde comida, rojo veneno)
    if (verRangos) {
      noFill();
      strokeWeight(1);
      stroke(0, 200, 0, 90);
      circle(posicion.x, posicion.y, rangoComida * 2);
      stroke(255, 60, 60, 90);
      circle(posicion.x, posicion.y, rangoVeneno * 2);
    }

    // Girar el dibujo hacia donde va: heading() es el ángulo de la velocidad
    pushMatrix();
    translate(posicion.x, posicion.y);
    rotate(velocidad.heading());

    // Con la tecla R: el ADN como dos líneas. Hacia delante, atrae; hacia atrás, repele.
    if (verRangos) {
      strokeWeight(2);
      stroke(0, 220, 0);
      line(0, -3, fuerzaComida * 10, -3);
      stroke(255, 60, 60);
      line(0, 3, fuerzaVeneno * 10, 3);
    }

    // Parte 2, punto 5: el color dice la salud (rojo = 0 %, verde = 100 %)
    fill(255 * (1 - salud), 255 * salud, 0);
    stroke(255);
    strokeWeight(1);
    triangle(TAM_AGENTE, 0, -TAM_AGENTE / 2, TAM_AGENTE / 2, -TAM_AGENTE / 2, -TAM_AGENTE / 2);
    popMatrix();
  }
}
