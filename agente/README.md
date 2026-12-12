# Agente del temario

Chat con Claude que responde sobre las cinco asignaturas de GEDI 1.º usando los apuntes de las páginas de estudio. Se pega en el hub (o en cualquier página) como un fragmento antes de `</body>`.

- `agente.js`, `agente.css`: el chat (botón flotante + panel). Usa `window.claude.use('sample')` del runtime de artifacts de claude.ai, así que no necesita API key; el artifact tiene que declarar la capacidad `sample`.
- `temario_manual.py`: resumen del temario de cada asignatura (siempre va en las instrucciones).
- `build.py`: trocea los apuntes de Programación y Metodologías, los junta con el resumen y genera `agente-temario.html` (fragmento) y `demo.html`.
- Búsqueda: BM25 sencillo en el navegador sobre los trozos de apuntes; a cada pregunta se mandan los 5 trozos más parecidos, y la respuesta muestra qué apuntes ha consultado.

API para el hub:

```js
AgenteTemario.setAsignatura('algebra' | 'expresion' | 'programacion' | 'materia' | 'metodologias' | null)
AgenteTemario.open({label, text})   // text opcional: lo que el estudiante tiene en pantalla
AgenteTemario.close()
```

Generar (las fuentes están en ramas sin fusionar):

```sh
git archive origin/claude/sweet-bohr-wkn9rl campus/curso/Bloque2 | tar -x -C /tmp/fp
git show origin/claude/gracious-galileo-cqr40f:artifacts/metodologias-diseno-gedi.html > /tmp/metod.html
git show origin/claude/simulador-fases:simulador-fases/index.html > /tmp/fases.html
python3 agente/build.py --fp /tmp/fp/campus/curso/Bloque2/estudio --metod /tmp/metod.html --fases /tmp/fases.html --out agente/dist
```
