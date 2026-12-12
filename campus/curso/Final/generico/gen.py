# -*- coding: utf-8 -*-
# Uso: python3 gen.py <modulo_asignatura> <salida.html>. El módulo define DATA (ver algebra.py).
import sys, json, re, importlib, os
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
D = importlib.import_module(sys.argv[1]).DATA
plant = open(os.path.join(here, '..', 'estudio', 'plantilla.html'), encoding='utf-8').read()
style = re.search(r'<style>.*?</style>', plant, re.S).group(0)
tpl = open(os.path.join(here, 'tpl.html'), encoding='utf-8').read()
for k in ('formulas', 'problemas', 'preguntas', 'simulacros', 'plan', 'dates', 'resumen'):
    D.setdefault(k, [])
vars_ = ''.join(f"--t-{t['id']}:{t['c']};" for t in D['temas'])
cls = ''.join(f".t-{t['id']}{{--tc:var(--t-{t['id']})}}" for t in D['temas'])
ids = [q['id'] for q in D['preguntas']]; assert len(ids) == len(set(ids))
for x in D['formulas']: x['html'] = x['html'].replace('\\qquad', '\\]\\[')
for q in D['preguntas']: assert 0 <= q['a'] < len(q['o']), q['id']
for s in D['simulacros']:
    tot = sum(e['puntos'] for e in s['ej']); assert abs(tot - 10) < 1e-9, (s['id'], tot)
    for e in s['ej']: assert abs(sum(c[1] for c in e['criterios']) - e['puntos']) < 1e-9, (s['id'], e['titulo'])
js = json.dumps(D, ensure_ascii=False).replace('<', '\\u003c')
out = (tpl.replace('__TITLE__', D['asig']['title']).replace('__SEARCH__', D['asig']['search']).replace('__STYLE__', style)
       .replace('__TOPIC_VARS__', vars_).replace('__TOPIC_CLASSES__', cls).replace('__DATA__', js))
open(sys.argv[2], 'w', encoding='utf-8').write(out)
print(sys.argv[2], len(out), 'preguntas', len(D['preguntas']), 'problemas', len(D['problemas']), 'sims', len(D['simulacros']))
