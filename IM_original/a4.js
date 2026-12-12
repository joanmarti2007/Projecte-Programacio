// Convierte el IM (A3 apaisado, pliegos de dos A4) en una versión A4 vertical.
// - Portada: solo la mitad izquierda.
// - Índice y fichas: cada pliego se parte en dos páginas A4 (izquierda y derecha).
// - Secciones de texto (introducción, teoría, glosario, conclusiones, bibliografía):
//   se convierten en texto corrido con una cabecera de color y paginación automática.
(() => {
  const css = `
  @page { size: 210mm 297mm; margin: 0; }
  @page flow { size: 210mm 297mm; margin: 20mm 20mm 22mm; }
  html, body { background: #fff !important; }
  .page { margin: 0 !important; box-shadow: none !important; }
  .page.half { width: 210mm !important; height: 297mm; overflow: hidden; background: #fff; }
  .page.half > .spread { position: absolute; top: 0; width: 420mm; height: 297mm; }
  .page.half.r > .spread { left: -210mm; } .page.half.l > .spread { left: 0; }
  .ficha::after { display: none !important; }
  .pnum { display: none !important; }
  .page.flow { page: flow; width: auto !important; height: auto !important; overflow: visible !important;
    background: none !important; break-after: auto !important; page-break-after: auto !important; }
  .page.flow.start { break-before: page; }
  .page.flow + .page.flow:not(.start) { margin-top: 8mm !important; }
  .page.flow .main, .page.flow .full { position: static !important; overflow: visible !important;
    font-size: 10.6pt !important; line-height: 1.5 !important; }
  .page.flow .cols2, .page.flow .bib { column-count: 1 !important; }
  .page.flow .bib { column-count: 2 !important; column-gap: 8mm !important; font-size: 8.6pt !important; }
  .page.flow .intro { font-size: 11.5pt !important; }
  .page.flow .grid-t1, .page.flow .grid-t2, .page.flow .grid-t3, .page.flow .grid-t4, .page.flow .gl { display: block !important; }
  .page.flow .gl .gcat { margin-bottom: 6mm; }
  .page.flow .gl, .page.flow .grid-t2 .cols1, .page.flow .grid-t3 .cols1, .page.flow .grid-t4 .cols1 { font-size: 10.6pt !important; }
  .page.flow figure { width: 80%; margin: 5mm auto 6mm; break-inside: avoid; }
  .page.flow figure.fig-cover img { width: 60%; }
  .page.flow .grid-t4 table.cmp { font-size: 9.4pt !important; margin-bottom: 3mm; }
  .page.flow .grid-t4 > div { margin-bottom: 6mm; }
  .page.flow .lead { font-size: 11.5pt !important; }
  .page.flow .flist { column-count: 2 !important; font-size: 10.5pt !important; }
  .page.flow .kicker { font-size: 11pt; break-after: avoid; }
  .page.flow p, .page.flow .term { orphans: 3; widows: 3; }
  .a4head { position: relative; background: var(--c); height: 42mm; margin: 0 0 9mm; padding: 0 8mm;
    display: flex; align-items: flex-end; overflow: hidden; }
  .a4head .n { position: absolute; right: 6mm; bottom: -8mm; font: 900 100pt/1 var(--title); color: rgba(0,0,0,.10); }
  .a4head h1 { font: 900 26pt/1.05 var(--title); padding-bottom: 7mm; position: relative; }
  .a4head.dark h1 { color: #fff; } .a4head.dark .n { color: rgba(255,255,255,.14); }
  .mk { font-size: 1px; color: #fff; position: absolute; left: 0; top: 0; }
  `;
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  const split = (p, sides) => {
    const out = sides.map(side => {
      const s = document.createElement('section');
      s.className = p.className + ' half ' + side;
      const w = document.createElement('div'); w.className = 'spread';
      p.childNodes.forEach(n => w.appendChild(n.cloneNode(true)));
      s.appendChild(w); return s;
    });
    out.forEach(s => p.parentNode.insertBefore(s, p)); p.remove();
  };

  [...document.querySelectorAll('section.page')].forEach(p => {
    if (p.classList.contains('cover')) return split(p, ['l']);
    if (p.classList.contains('index') || p.classList.contains('ficha')) return split(p, ['l', 'r']);
    p.classList.add('flow');
    const side = p.querySelector('aside.side');
    if (side) {
      p.classList.add('start');
      const h = document.createElement('div');
      h.className = 'a4head' + (side.classList.contains('dark') ? ' dark' : '');
      h.style.cssText = side.getAttribute('style') || '';
      const num = side.querySelector('.bignum')?.textContent || '';
      h.innerHTML = `<span class="mk">@@SEC${num}@@</span><div class="n">${num}</div><h1>${side.querySelector('.vtitle')?.textContent || ''}</h1>`;
      side.replaceWith(h);
    }
  });
})();
