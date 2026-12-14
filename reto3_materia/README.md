# Reto 3 · Materia — Identificación de micro y mesoplásticos

Entrega: **martes 15/12/2026, 23:59** (aula.elisava.net, curso Materia Taller 4).
Entregables: memoria A4 en PDF (máx. 15 págs.), póster A2 vertical en PDF y de 2 a 6 imágenes JPG/PNG.

```
campus/    material descargado del aula virtual (no se sube al repo)
datos/     grupo.json, muestreo.csv, densidad.csv  ← rellenar
fotos/     fotos con regla, playa, muestrario; mapa.png = captura de Google Maps con los puntos
scripts/   analisis_particulas.py (pasos del tutorial ImageJ), generar.py (memoria + póster)
salida/    resultados
```

1. Análisis de partículas de cada foto con regla:
   `python3 scripts/analisis_particulas.py fotos/X.jpg --ruler X1,X2,MM --roi X,Y,W,H --out salida/imagej`
2. `python3 scripts/generar.py` → `salida/memoria.pdf` y `salida/poster.pdf`
