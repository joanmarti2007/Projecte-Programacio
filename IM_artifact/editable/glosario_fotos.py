# Añade fotos al pie de cada categoría del glosario (A3: index.html, A4: a4.html)
import re
from PIL import Image
CSS = ('.grow{display:flex;gap:5mm;margin-top:5mm;align-items:flex-start}'
       '.grow figure{margin:0;flex:0 0 auto}.grow img{display:block;width:100%}.grow .cap{margin-top:1.5mm}\n')
FIG = {  # categoría -> lista de (foto, pie)
 'A': [('f06-3', '<b>Método:</b> diario de usuario de Paula dibujado en el wallmap del proyecto Brief: en casa, en clase y en el patio, con y sin audífonos. Dibujo propio.')],
 'B': [('f11-2', '<b>Divergencia y convergencia:</b> las 23 ideas del brainstorming del proyecto Brief, agrupadas después en siete temas, 28 de octubre de 2026. Elaboración propia del equipo.')],
 'C': [('f02-3', '<b>Diseño inclusivo:</b> Paula, persona usuaria del proyecto Brief. Fotografía con su consentimiento.'),
       ('f02-4', 'Sus dos audífonos miniRITE en el estuche.')],
 'D': [('f13-1', '<b>Prototipo:</b> LOLA, Sesión Dinámica 02, 7 de octubre de 2026. Fotografía propia.'),
       ('f16-1', '<b>Validación:</b> roleplay con el prototipo de LOLA, Sesión Dinámica 02. Fotografía propia.')],
}
H = {'index.html': {'A': 24, 'B': 58, 'C': 32, 'D': 52}, 'a4.html': {'A': 33, 'B': 92, 'C': 62, 'D': 66}}
asp = {}
for v in FIG.values():
    for n, _ in v:
        w, h = Image.open(f'fotos/{n}.jpg').size; asp[n] = w / h
for f, hh in H.items():
    s = open(f).read()
    if '.grow{' not in s:
        s = s.replace('</style></head>', CSS + '</style></head>', 1)
    s = re.sub(r'<div class="grow".*?</div>', '', s, flags=re.S)
    for cat, figs in FIG.items():
        h = hh[cat]
        out = f'<div class="grow">'
        for n, cap in figs:
            w = round(h * asp[n], 1)
            out += f'<figure style="width:{w}mm"><img src="fotos/{n}.jpg" style="height:{h}mm"><p class="cap">{cap}</p></figure>'
        out += '</div>'
        i = s.index(f'<h3 class="kicker">{cat}. ')
        j = s.index('<p class="refl">', i); k = s.index('</p>', j) + 4
        s = s[:k] + out + s[k:]
    open(f, 'w').write(s)
