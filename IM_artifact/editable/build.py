# Construye im_a4_editable.html a partir de a4.html + editable/app.js
import re, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = (root/'a4.html').read_text()
app = (root/'editable/app.js').read_text()
head_css = re.search(r'<head>.*?<style>(.*?)</style></head>', src, re.S).group(1)
body = src.split('<body class="draft a4">',1)[1]
body = re.sub(r'^<style>.*?</style>\s*<nav class="tb">.*?</nav>', '', body, flags=re.S)
tpl = body.split('<script>',1)[0].strip()
bar_css = '''
#bar{position:sticky;top:0;z-index:9;background:#7A1F2B;color:#fff;font:15px/1.3 Arial,sans-serif;padding:8px max(16px,env(safe-area-inset-right)) 8px max(16px,env(safe-area-inset-left))}
#bar .in{display:flex;gap:8px 12px;align-items:center;justify-content:center;flex-wrap:wrap;max-width:1100px;margin:0 auto}
#bar .tt{font-weight:700;margin-right:auto}
#bar #msg{font-size:14px;opacity:.9;flex:1 1 220px;text-align:center}
#bar button{font:600 15px Arial,sans-serif;min-height:40px;padding:8px 16px;border-radius:4px;border:1px solid rgba(255,255,255,.6);background:transparent;color:#fff;cursor:pointer}
#bar button#b-save{background:#fff;color:#7A1F2B;border-color:#fff}
#bar button:disabled{opacity:.45;cursor:default}
#bar button:focus-visible{outline:3px solid #F4A6A0;outline-offset:2px}
#bar [hidden]{display:none}
#doc{padding-bottom:10mm}
#doc.editing [data-k]{cursor:text;border-radius:1mm}
#doc.editing [data-k]:hover{outline:1px dashed rgba(200,16,46,.55);outline-offset:.6mm}
#doc.editing [data-k]:focus{outline:2px solid #C8102E;outline-offset:.6mm}
#doc.editing [data-i]{cursor:pointer}
#doc.editing [data-i]:hover{outline:3px solid #C8102E;outline-offset:-3px}
@media print{#bar{display:none}#doc{padding:0}}
'''
bar = ('<div class="in"><span class="tt">Informe de Metodologías · A4</span><span id="msg" role="status" aria-live="polite"></span>'
       '<button id="b-edit" type="button" aria-pressed="false" hidden>Editar</button>'
       '<button id="b-undo" type="button" hidden>Descartar</button>'
       '<button id="b-save" type="button" hidden>Guardar</button>'
       '<input type="file" accept="image/*" id="pick" hidden></div>')
search = ('Informe de metodologías del diseño de Joan Martí Muñoz (ELISAVA, GEDI) en A4 vertical, editable: '
          'portada, índice, teoría, glosario, 22 fichas de métodos con fotos y bibliografía. Los textos y las fotos se cambian en la misma página y se guardan como nueva versión.')
out = ('<title>Informe de metodologías A4</title>\n'
       f'<meta name="claude:search" content="{search}">\n'
       f'<style id="css">{head_css}{bar_css}</style>\n'
       f'<div id="bar">{bar}</div>\n<div id="doc"></div>\n'
       f'<template id="tpl">{tpl}</template>\n'
       f'<script id="app">{app}</script>\n')
(root/'im_a4_editable.html').write_text(out)
refs = sorted(set(re.findall(r"""(?:src="|url\(['"]?)((?:fotos|img)/[^"')]+)""", tpl)))
(root/'state.json').write_text('{"t":{},"img":{}}')
refs.append('state.json')
json.dump({r: r for r in refs}, open(root/'editable/files.json','w'), indent=0)
print(len(out), len(refs))
