# Quita las fotos del glosario y añade términos (definiciones propias, fuentes de la bibliografía)
import re
NEW = {
 'A': [('Benchmarking', 'Comparación sistemática de un producto o un proceso con los mejores de su categoría para detectar buenas prácticas y oportunidades de mejora.', 'Ulrich y Eppinger 2016'),
       ('Brainstorming', 'Técnica de grupo para generar muchas ideas en poco tiempo: aplaza la crítica y anima a combinar y mejorar las ideas de los demás.', 'Osborn 1953')],
 'B': [('Empatía', 'Capacidad de entender lo que otra persona vive, piensa y siente. En el Design Thinking es el modo con el que el equipo empieza a conocer a las personas usuarias.', 'Hasso Plattner Institute of Design 2010'),
       ('Ideación', 'Modo del proceso en el que el equipo genera muchas propuestas para responder a un reto antes de elegir las más prometedoras.', 'Hasso Plattner Institute of Design 2010'),
       ('Boceto (sketch)', 'Dibujo rápido, provisional y barato que sirve para explorar y comparar ideas en las primeras fases, no para describir una solución cerrada.', 'Buxton 2007'),
       ('Feedback', 'Respuesta de las personas usuarias o de otros equipos ante una propuesta, que el equipo recoge para mejorarla en la siguiente versión.', 'IDEO.org 2015'),
       ('Diagrama de afinidad', 'Agrupación de notas de investigación según su parecido para que aparezcan patrones y temas comunes.', 'Hanington y Martin 2012'),
       ('Storytelling', 'Uso de la estructura de un relato para comunicar una idea y conectar con quien la recibe.', 'Lupton 2017')],
 'C': [('Usuario', 'Persona que interactúa con un sistema, un producto o un servicio.', 'ISO 2018'),
       ('Persona (arquetipo de usuario)', 'Personaje ficticio construido con datos de investigación que representa a un grupo de usuarios y ayuda al equipo a tomar decisiones.', 'Cooper 1999'),
       ('Experiencia de usuario', 'Percepciones y respuestas de una persona que resultan del uso, o del uso previsto, de un sistema, un producto o un servicio.', 'ISO 2019'),
       ('Punto de contacto (touchpoint)', 'Cada momento en que una persona entra en contacto con un servicio: un objeto, un espacio, una interfaz o una conversación.', 'Stickdorn y Schneider 2011')],
 'D': [('Especificaciones', 'Descripción precisa y medible de lo que el producto tiene que hacer, expresada con métricas y valores objetivo.', 'Ulrich y Eppinger 2016'),
       ('Modularidad', 'Arquitectura de producto en la que cada bloque cumple una o pocas funciones y se une a los demás por interfaces bien definidas, lo que facilita cambiarlo o reutilizarlo.', 'Ulrich y Eppinger 2016'),
       ('Selección de materiales', 'Proceso de elegir el material que mejor cumple los requisitos técnicos, económicos y estéticos de un producto, comparando sus propiedades.', 'Ashby y Johnson 2014'),
       ('Test de usabilidad', 'Prueba en la que personas representativas realizan tareas reales con un producto mientras el equipo observa dónde tienen problemas.', 'Rubin y Chisnell 2008'),
       ('Storyboard', 'Secuencia de viñetas que muestra cómo se usa un producto en su contexto a lo largo del tiempo.', 'van der Lelie 2006')],
}
BIB_AFTER = 'Part 11: Usability</i>. Ginebra: ISO.</p>'
BIB_NEW = '<p>ISO (International Organization for Standardization). 2019. <i>ISO 9241-210:2019. Ergonomics of Human-System Interaction — Part 210: Human-Centred Design for Interactive Systems</i>. Ginebra: ISO.</p>'
for f in ['index.html', 'a4.html']:
    s = open(f).read()
    # 1) quitar bloques de fotos y su CSS
    while '<div class="grow">' in s:
        a = s.index('<div class="grow">'); depth = 0; i = a
        while True:
            o = s.find('<div', i); c = s.find('</div>', i)
            if o != -1 and o < c: depth += 1; i = o + 4
            else:
                depth -= 1; i = c + 6
                if depth == 0: break
        s = s[:a] + s[i:]
    s = re.sub(r'\.grow\{[^\n]*\n', '', s)
    # 2) términos nuevos antes de la reflexión breve de cada categoría
    for cat, terms in NEW.items():
        i = s.index(f'<h3 class="kicker">{cat}. ')
        j = s.index('<p class="refl">', i)
        add = ''.join(f'<p class="term"><b>{t}.</b> {d} <span class="ref">({r})</span></p>' for t, d, r in terms)
        add = ''.join(f'<p class="term"><b>{t}.</b> {d} <span class="ref">({r})</span></p>' for t, d, r in terms if f'<b>{t}.</b>' not in s[i:j])
        s = s[:j] + add + s[j:]
    if 'ISO 9241-210' not in s:
        s = s.replace(BIB_AFTER, BIB_AFTER + BIB_NEW, 1)
    open(f, 'w').write(s)
