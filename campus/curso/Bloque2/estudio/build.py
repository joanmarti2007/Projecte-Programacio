import sys, json
sys.path.insert(0, '.')
import simulacros as s, apuntes as a, preguntas as p, taller as tl
S1E3 = "Joan: 3.6\nPere: 6.6\nAnna: 7.6\nJofre: 2.6\nArnau: 8.2\nCarles: 3.4\nJoana: 5.4\nAina: 5.8\nJúlia: 9.2\nTeresa: 2.2\nMejor media: Júlia (9.2)"
sims = []
for S in [tl.TALLER] + s.SIMS:
    ej = []
    for e in S['ej']:
        pr = e.get('prueba')
        sal = (pr or {}).get('salida') or (S1E3 if e['id'] == 's1e3' else None)
        assert sal or (pr is None and S['id'] == 'tr'), e['id']
        ej.append(dict(id=e['id'], titulo=e['titulo'], puntos=e['puntos'], enunciado=e['enunciado'], codigo=e.get('codigo'),
                       datos=[list(d) for d in (e.get('datos') or [])], solucion=e['solucion'], salida=sal,
                       criterios=[list(c) for c in e['criterios']], **{k: e[k] for k in ('n', 'pista', 'antes') if e.get(k)}))
    sims.append(dict(id=S['id'], titulo=S['titulo'], ej=ej, **{k: S[k] for k in ('min', 'resumen', 'intro') if S.get(k)}))
qs = [{k: q[k] for k in ('id', 't', 'q', 'code', 'o', 'a', 'e')} for q in p.Q]
DATA = dict(demos=a.DEMOS, demoFiles=a.DEMO_FILES, form=a.F, questions=qs, sims=sims, heroExcerpt=a.HERO)
js = json.dumps(DATA, ensure_ascii=False).replace('<', '\\u003c')
toc = ''.join(f'<a href="#{i}" data-sec="{i}" class="t-{t}"><i></i>{tit.split(":")[0]}</a>' for i, t, tit, _ in a.APUNTES)
body = ''.join(h for *_, h in a.APUNTES)
t = open('plantilla.html', encoding='utf-8').read()
out = t.replace('__TOC__', toc).replace('__APUNTES__', body).replace('__DATA__', js)
open('../programacion_parcial2.html', 'w', encoding='utf-8').write(out)
print(len(out), len(qs), len(a.F), len(a.APUNTES))
# Versión web independiente (sin Claude): documento completo para GitHub Pages o para abrir el fichero.
web = out.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
open('../web/index.html', 'w', encoding='utf-8').write('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n</head>\n<body>\n' + web + '\n</body>\n</html>\n')
