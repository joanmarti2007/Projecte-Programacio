# -*- coding: utf-8 -*-
"""Genera el agente del temario: agente-temario.html (fragmento para pegar antes de </body>)
y demo.html (página de prueba).

Uso:
  python3 build.py --fp RUTA/campus/curso/Bloque2/estudio --metod RUTA/metodologias-diseno-gedi.html \
                   [--fases RUTA/simulador-fases/index.html] [--out CARPETA]

Las fuentes viven en ramas sin fusionar del repo:
  --fp     rama claude/sweet-bohr-wkn9rl (apuntes.py de Programación Parcial 2)
  --metod  rama claude/gracious-galileo-cqr40f (artifacts/metodologias-diseno-gedi.html)
  --fases  rama claude/simulador-fases
"""
import argparse, html, json, os, re, sys

from temario_manual import ASIGNATURAS

MAX_CHUNK = 2200


def to_text(h):
    h = re.sub(r'(?is)<(script|style|svg|button|nav)[^>]*>.*?</\1>', ' ', h)
    h = re.sub(r'(?is)<pre[^>]*>(.*?)</pre>', lambda m: '\n```\n' + re.sub(r'<[^>]+>', '', m.group(1)) + '\n```\n', h)
    h = re.sub(r'(?i)<li[^>]*>', '\n- ', h)
    h = re.sub(r'(?i)<(td|th)[^>]*>', ' | ', h)
    h = re.sub(r'(?i)</?(p|div|h\d|tr|ul|ol|table|section|article|figure|figcaption|br|details|summary)[^>]*>', '\n', h)
    t = html.unescape(re.sub(r'<[^>]+>', '', h))
    t = re.sub(r'[ \t ]+', ' ', t)
    t = re.sub(r' *\n *', '\n', t)
    return re.sub(r'\n{3,}', '\n\n', t).strip()


def split(title, text):
    """Trocea un apartado largo por párrafos para que la búsqueda devuelva trozos manejables."""
    out, cur = [], ''
    for p in re.split(r'\n(?=\S)', text):
        if cur and len(cur) + len(p) > MAX_CHUNK:
            out.append(cur.strip()); cur = ''
        cur += '\n' + p
    if cur.strip():
        out.append(cur.strip())
    return [{'t': title + (f' ({i + 1}/{len(out)})' if len(out) > 1 else ''), 'x': x} for i, x in enumerate(out)]


def programacion(path):
    sys.path.insert(0, path)
    cwd = os.getcwd(); os.chdir(path)
    try:
        import apuntes
    finally:
        os.chdir(cwd)
    ch = []
    for _id, _t, tit, h in apuntes.APUNTES:
        ch += split('Apuntes · ' + tit, to_text(h))
    return ch


def metodologias(path):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', '', s)
    ch = []
    # «Qué entra en el parcial» y cada apartado de los apuntes (<section id="ap-...">)
    m = re.search(r'(?is)<section class="view" id="v-temario">(.*?)</section>', s)
    if m:
        ch += split('Qué entra en el parcial', to_text(m.group(1)))
    for m in re.finditer(r'(?is)<section id="(ap-[\w-]+)">(.*?)</section>', s):
        body = m.group(2)
        h = re.search(r'(?is)<h2[^>]*>(.*?)</h2>', body)
        tit = to_text(h.group(1)) if h else m.group(1)
        # apartados con <h3>: un trozo por subapartado
        parts = re.split(r'(?i)(?=<h3[^>]*>)', body)
        intro = to_text(parts[0])
        if intro:
            ch += split(tit, intro)
        for p in parts[1:]:
            h3 = re.search(r'(?is)<h3[^>]*>(.*?)</h3>', p)
            sub = re.sub(r'\s+(Texto leído|Libro.*)$', '', to_text(h3.group(1)).replace('\n', ' '))
            ch += split(tit + ' · ' + sub, to_text(p))
    return ch


def materia(path):
    if not path:
        return []
    t = to_text(open(path, encoding='utf-8').read())
    return [{'t': 'Simulador de diagramas de fases', 'x': t[:MAX_CHUNK]}]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fp', required=True)
    ap.add_argument('--metod', required=True)
    ap.add_argument('--fases')
    ap.add_argument('--out', default='.')
    a = ap.parse_args()
    extra = {'programacion': programacion(a.fp), 'metodologias': metodologias(a.metod), 'materia': materia(a.fases)}
    kb = [dict(id=s['id'], n=s['nombre'], f=s['fuente'], r=s['resumen'], c=extra.get(s['id'], [])) for s in ASIGNATURAS]
    here = os.path.dirname(os.path.abspath(__file__))
    js = open(os.path.join(here, 'agente.js'), encoding='utf-8').read()
    css = open(os.path.join(here, 'agente.css'), encoding='utf-8').read()
    data = json.dumps(kb, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    frag = ('<!-- Agente del temario (GEDI.ST). Generado por agente/build.py: no editar a mano. -->\n'
            f'<style id="at-style">\n{css}</style>\n<script>\nwindow.AGENTE_KB = {data};\n</script>\n<script>\n{js}</script>\n')
    open(os.path.join(a.out, 'agente-temario.html'), 'w', encoding='utf-8').write(frag)
    demo = open(os.path.join(here, 'demo_base.html'), encoding='utf-8').read().replace('<!--AGENTE-->', frag)
    open(os.path.join(a.out, 'demo.html'), 'w', encoding='utf-8').write(demo)
    for s in kb:
        print(f"{s['id']:13} {len(s['c']):3} trozos {sum(len(c['x']) for c in s['c']):7} caracteres")
    print('fragmento', len(frag), 'bytes')


if __name__ == '__main__':
    main()
