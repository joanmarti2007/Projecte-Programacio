import json, re, sys, os
from bs4 import BeautifulSoup, NavigableString, Tag
from PIL import Image
SRC = sys.argv[1]; OUT = sys.argv[2]
base = os.path.dirname(os.path.abspath(SRC))
soup = BeautifulSoup(open(SRC, encoding='utf-8').read(), 'html.parser')

def runs(el, b=False, i=False, small=False):
    out = []
    for c in el.children:
        if isinstance(c, NavigableString):
            t = re.sub(r'\s+', ' ', str(c))
            if t: out.append({'t': t, 'b': b, 'i': i, 'ref': small})
        elif isinstance(c, Tag):
            if c.name == 'br': out.append({'br': True})
            elif c.name in ('b', 'strong'): out += runs(c, True, i, small)
            elif c.name in ('i', 'em'): out += runs(c, b, True, small)
            elif c.name == 'span' and 'ref' in (c.get('class') or []): out += runs(c, b, i, True)
            elif c.name == 'cite': out.append({'br': True}); out += runs(c, True, False, small)
            else: out += runs(c, b, i, small)
    # trim
    if out and 't' in out[0]: out[0]['t'] = out[0]['t'].lstrip()
    if out and 't' in out[-1]: out[-1]['t'] = out[-1]['t'].rstrip()
    return out

def img(src):
    p = os.path.join(base, src)
    w, h = Image.open(p).size
    return {'path': p, 'w': w, 'h': h}

def figure(f):
    im = f.find('img'); cap = f.find(['figcaption', 'p'])
    d = {'type': 'fig', 'cap': runs(cap) if cap else []}
    if im: d.update(img(im['src']))
    else:
        s = f.find('span'); d['empty'] = s.get_text() if s else ''
    return d

def blocks(container):
    out = []
    for el in container.children:
        if not isinstance(el, Tag): continue
        cls = el.get('class') or []
        if el.name == 'p':
            if 'term' in cls: out.append({'type': 'term', 'runs': runs(el)})
            elif 'refl' in cls: out.append({'type': 'refl', 'runs': runs(el)})
            elif 'lead' in cls: out.append({'type': 'lead', 'runs': runs(el)})
            elif 'cap' in cls: out.append({'type': 'cap', 'runs': runs(el)})
            else: out.append({'type': 'p', 'runs': runs(el)})
        elif el.name == 'h3': out.append({'type': 'h3', 'text': el.get_text(strip=True)})
        elif el.name == 'figure': out.append(figure(el))
        elif el.name == 'table':
            head = [th.get_text(strip=True) for th in el.find('thead').find_all('th')]
            rows = [[c.get_text(' ', strip=True) for c in tr.find_all(['th', 'td'])] for tr in el.find('tbody').find_all('tr')]
            out.append({'type': 'table', 'head': head, 'rows': rows})
        elif el.name == 'ol' and 'flist' in cls:
            items = []
            for li in el.find_all('li'):
                n = li.find('b').get_text(strip=True); st = li.find('span').get_text(strip=True)
                name = ''.join(x for x in li.children if isinstance(x, NavigableString)).strip()
                items.append([n, name, st])
            out.append({'type': 'flist', 'items': items})
        elif 'ia' in cls:
            out.append({'type': 'ia', 'title': el.find('h3').get_text(strip=True), 'runs': runs(el.find('p'))})
        elif 'bib' in cls or el.get('id') == 'sec06':
            out += [{'type': 'bib', 'runs': runs(p)} for p in el.find_all('p')]
        else:
            out += blocks(el)
    return out

doc = {'sections': [], 'fichas': []}
pages = soup.select('section.page')
# cover
cv = pages[0]
doc['cover'] = {
  'kick': cv.select_one('.cover-kick').get_text(strip=True),
  'title': [t.strip() for t in cv.select_one('.cover-t').get_text('\n').split('\n') if t.strip()],
  'sub': [t.strip() for t in cv.select_one('.cover-sub').get_text('\n').split('\n') if t.strip()],
  'meta': [t.strip() for t in cv.select_one('.cover-meta').get_text('\n').split('\n') if t.strip()],
  'credit': cv.select_one('.cover-credit').get_text(strip=True),
  'img': img('fotos/portada.jpg'), 'logo': img('img/_logo_elisava.png')}
ix = pages[1]
bq = ix.find('blockquote')
doc['index'] = {'quote': bq.contents[0].strip() if isinstance(bq.contents[0], NavigableString) else bq.get_text(),
  'cite': bq.find('cite').get_text(strip=True),
  'items': [[li.find('b').get_text(strip=True), li.find('span').get_text(strip=True), li.find('i')['data-ref']] for li in ix.select('.idx li')]}
order = []
for pg in pages[2:]:
    cls = pg.get('class') or []
    if 'ficha' in cls:
        fl = pg.select_one('.fl'); fb = fl.select_one('.fb')
        parts = []; cur = None
        for el in fb.children:
            if not isinstance(el, Tag): continue
            if el.name == 'h4': cur = {'h': el.get_text(strip=True), 'runs': []}; parts.append(cur)
            elif el.name == 'p' and cur is not None: cur['runs'] += runs(el)
        f = {'num': pg.select_one('.fnum').get_text(strip=True), 'name': fl.select_one('.fn').get_text(strip=True),
             'def': runs(fl.select_one('.fd')), 'parts': parts,
             'stages': [[s.get_text(strip=True), 'on' in (s.get('class') or [])] for s in fl.select('.bar .st')],
             'res': [runs(li) for li in fl.select('.fstage ul li')],
             'figs': [figure(f) for f in pg.select('.fr figure')]}
        doc['fichas'].append(f); order.append(('ficha', len(doc['fichas']) - 1))
        continue
    aside = pg.select_one('aside.side')
    content = pg.select_one('.main, .full')
    if aside:
        sec = {'num': aside.select_one('.bignum').get_text(strip=True), 'title': aside.select_one('.vtitle').get_text(strip=True),
               'id': content.get('id'), 'blocks': [],
               'color': re.search(r'var\(--(\w+)\)', aside.get('style','')).group(1), 'dark': 'dark' in (aside.get('class') or [])}
        doc['sections'].append(sec); order.append(('sec', len(doc['sections']) - 1))
    doc['sections'][-1]['blocks'] += blocks(content)
doc['order'] = order
json.dump(doc, open(OUT, 'w'), ensure_ascii=False, indent=1)
print(len(doc['sections']), len(doc['fichas']), [s['title'] for s in doc['sections']], [len(s['blocks']) for s in doc['sections']])
