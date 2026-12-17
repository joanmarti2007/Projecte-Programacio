# Añade material propio (que no aparece en las fichas) al pie de cada categoría del glosario
import re
from PIL import Image
CSS = ('.grow{display:flex;gap:5mm;margin-top:5mm;align-items:flex-start}'
       '.grow figure{margin:0;flex:0 0 auto}.grow img{display:block;width:100%}.grow .cap{margin-top:1.5mm}'
       '.spec{display:flex;gap:3mm}.spec>div{flex:1;border-top:1.2mm solid var(--c);background:var(--soft);padding:2.5mm 3mm;display:flex;flex-direction:column;justify-content:flex-start;gap:2mm}'
       '.spec b{display:block;font:900 1em/1.1 var(--title);text-transform:uppercase;letter-spacing:.02em}.spec span{display:block;line-height:1.25;font-size:1.15em}\n')
FIG = {
 'A': [('gl-a.jpg', '<b>Método:</b> el mismo procedimiento, repetido y fotografiado cada día. Muestra M07 (vapores de amoníaco y sal) los días 1, 2 y 3. Reto 1 de Materia, octubre de 2026. Fotografía propia del equipo.')],
 'B': [('gl-b.png', '<b>Insight:</b> el diámetro de Feret de cada partícula, medido con ImageJ, mostró que 5 de los 13 fragmentos que habíamos separado como microplásticos pasaban de 5 mm. Reto 3 de Materia, diciembre de 2026. Elaboración propia del equipo.')],
 'C': 'SPEC',
 'D': [('gl-d1.jpg', '<b>Validación:</b> comprobar con un ensayo en lugar de suponer. Mesoplásticos en NaCl a 1,2 g/cm³: solo se hunde ME2. Reto 3 de Materia, diciembre de 2026. Fotografía propia del equipo.'),
       ('gl-d2.jpg', 'Microplásticos en la misma solución: solo se hunde MI5. Fotografía propia del equipo.')],
}
SPEC_CAP = ('<b>Desajuste:</b> espectro de personas aplicado al oído, adaptado de Holmes (2018). Lo que se diseña para quien no oye '
            'sirve también a quien tiene una limitación temporal o de contexto. Elaboración propia.')
SPEC = [('Permanente', 'Una persona sorda', 'var(--pink)'), ('Temporal', 'Una infección de oído', 'var(--teal)'),
        ('Situacional', 'Un camarero en un bar ruidoso', 'var(--blue)')]
H = {'index.html': {'A': 22, 'B': 58, 'C': 22, 'D': 50, 'fs': 9.5}, 'a4.html': {'A': 33, 'B': 92, 'C': 30, 'D': 64, 'fs': 11.5}}
asp = {}
for v in FIG.values():
    if v == 'SPEC': continue
    for n, _ in v:
        w, h = Image.open(f'fotos/{n}').size; asp[n] = w / h
for f, hh in H.items():
    s = open(f).read()
    s = re.sub(r'\.grow\{.*?\n', '', s, count=1)
    s = s.replace('</style></head>', CSS + '</style></head>', 1)
    s = re.sub(r'<div class="grow">.*?</div></div>(?=</div>)', '</div>', s, flags=re.S) if False else s
    # quitar bloques anteriores
    while '<div class="grow">' in s:
        a = s.index('<div class="grow">'); depth = 0; i = a
        while True:
            o = s.find('<div', i); c = s.find('</div>', i)
            if o != -1 and o < c: depth += 1; i = o + 4
            else:
                depth -= 1; i = c + 6
                if depth == 0: break
        s = s[:a] + s[i:]
    for cat, figs in FIG.items():
        h = hh[cat]
        if figs == 'SPEC':
            cells = ''.join(f'<div style="--c:{c}"><b>{t}</b><span>{x}</span></div>' for t, x, c in SPEC)
            out = (f'<div class="grow"><figure style="width:100%"><div class="spec" style="height:{h}mm;font-size:{hh["fs"]}pt">{cells}</div>'
                   f'<p class="cap">{SPEC_CAP}</p></figure></div>')
        else:
            out = '<div class="grow">'
            for n, cap in figs:
                w = round(h * asp[n], 1)
                out += f'<figure style="width:{w}mm"><img src="fotos/{n}" style="height:{h}mm"><p class="cap">{cap}</p></figure>'
            out += '</div>'
        i = s.index(f'<h3 class="kicker">{cat}. ')
        j = s.index('<p class="refl">', i); k = s.index('</p>', j) + 4
        s = s[:k] + out + s[k:]
    open(f, 'w').write(s)
