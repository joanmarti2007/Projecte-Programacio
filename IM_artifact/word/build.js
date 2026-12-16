// Uso: node build.js im.json a4|a3 salida.docx [paginas.json]
const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, WidthType, ShadingType,
  AlignmentType, BorderStyle, PageOrientation, HeadingLevel, Footer, PageNumber, TabStopType,
  LevelFormat, HeightRule, VerticalAlign, ColumnBreak, PageBreak, SectionType,
} = require('docx');

const [, , jsonPath, mode, out, pagesPath] = process.argv;
const D = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
const PAGES = pagesPath && fs.existsSync(pagesPath) ? JSON.parse(fs.readFileSync(pagesPath, 'utf8')) : {};
const A3 = mode === 'a3';

const C = { blue: 'F4A6A0', teal: 'E0694F', pink: 'C8102E', slate: '7A1F2B', ink: '111111', soft: 'F8EEEB', gray: '6B5E5C', slot: 'EFE6E4' };
const FONT = 'Arial', TITLE = 'Arial Black';
const MARGIN = 1134;                                  // 2 cm
const PAGE = A3 ? { w: 23811, h: 16838 } : { w: 11906, h: 16838 };
const BODY = PAGE.w - 2 * MARGIN;
const GAP = 850;
const COLW = A3 ? (BODY - GAP) / 2 : BODY;           // ancho de una columna de texto
const BODY_PT = A3 ? 24 : 22;                         // medios puntos
const px = dxa => Math.round(dxa / 15);               // 96 px por pulgada

// ---------- texto ----------
function tr(r, extra = {}) {
  if (r.br) return new TextRun({ break: 1 });
  return new TextRun({ text: r.t, bold: r.b || extra.bold, italics: r.i || extra.italics, font: FONT,
    size: r.ref ? (extra.size || BODY_PT) - 2 : extra.size, color: r.ref ? '777777' : extra.color });
}
const P = (runs, opt = {}, rx = {}) => new Paragraph({ children: runs.map(r => tr(r, rx)), spacing: { after: 140, line: 300 }, ...opt });
const T = (text, rx = {}, opt = {}) => new Paragraph({ children: [new TextRun({ text, font: FONT, ...rx })], ...opt });
const colBreak = () => new Paragraph({ children: [new ColumnBreak()] });

// ---------- imágenes ----------
function imgPara(im, maxW, maxH, opt = {}) {
  const r = Math.min(maxW / im.w, maxH / im.h);
  const type = im.path.toLowerCase().endsWith('.png') ? 'png' : 'jpg';
  return new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 60 }, ...opt,
    children: [new ImageRun({ type, data: fs.readFileSync(im.path), transformation: { width: Math.round(im.w * r), height: Math.round(im.h * r) } })] });
}
const capPara = runs => P(runs, { spacing: { after: 200, line: 240 } }, { size: 16, color: C.gray });
function slot(label, w, h) {
  return new Table({ width: { size: w, type: WidthType.DXA }, columnWidths: [w], rows: [new TableRow({
    height: { value: h, rule: HeightRule.EXACT }, children: [new TableCell({ width: { size: w, type: WidthType.DXA },
      verticalAlign: VerticalAlign.CENTER, shading: { fill: C.slot, type: ShadingType.CLEAR, color: 'auto' },
      borders: Object.fromEntries(['top', 'bottom', 'left', 'right'].map(k => [k, { style: BorderStyle.DASHED, size: 4, color: 'C9B3AF' }])),
      children: [T('Foto pendiente · ' + label, { size: 16, color: '999999' }, { alignment: AlignmentType.CENTER })] })] })] });
}
function fig(b, maxW, maxH) {
  const out = [];
  if (b.path) out.push(imgPara(b, px(maxW), px(maxH)));
  else out.push(slot(b.empty.replace('fotos/', ''), maxW, Math.min(maxH, A3 ? 2600 : 2000)), new Paragraph({ spacing: { after: 40 }, children: [] }));
  if (b.cap && b.cap.length) out.push(capPara(b.cap));
  return out;
}

// ---------- encabezados ----------
function secHeading(s, first) {
  const fill = C[s.color], fg = s.dark ? 'FFFFFF' : C.ink;
  return new Paragraph({ heading: HeadingLevel.HEADING_1, keepNext: true,
    shading: { fill, type: ShadingType.CLEAR, color: 'auto' }, spacing: { before: 0, after: 360 },
    border: { top: { style: BorderStyle.SINGLE, size: 48, color: fill, space: 8 }, bottom: { style: BorderStyle.SINGLE, size: 48, color: fill, space: 8 } },
    indent: { left: 120, right: 120 },
    children: [new TextRun({ text: s.num + '  ', font: TITLE, size: A3 ? 64 : 52, color: s.dark ? 'FFFFFF' : C.slate }),
               new TextRun({ text: s.title, font: TITLE, size: A3 ? 48 : 36, color: fg })] });
}
const kicker = text => T(text.toUpperCase(), { font: TITLE, size: 22, color: C.slate }, { spacing: { before: 200, after: 120 }, keepNext: true });

// ---------- tabla comparativa ----------
function cmpTable(b, width) {
  const first = Math.round(width * 0.2), rest = Math.floor((width - first) / 4);
  const widths = [first, rest, rest, rest, width - first - 3 * rest];
  const cell = (text, i, head) => new TableCell({ width: { size: widths[i], type: WidthType.DXA },
    margins: { top: 60, bottom: 60, left: 80, right: 80 },
    borders: { top: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, left: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, right: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' },
      bottom: { style: BorderStyle.SINGLE, size: head ? 12 : 4, color: head ? C.ink : 'BBBBBB' } },
    children: [T(head ? text.toUpperCase() : text, { size: head ? 15 : 18, bold: head || i === 0, color: !head && i === 0 ? C.slate : C.ink, font: head ? TITLE : FONT })] });
  return new Table({ width: { size: width, type: WidthType.DXA }, columnWidths: widths,
    rows: [new TableRow({ tableHeader: true, children: b.head.map((t, i) => cell(t, i, true)) }),
           ...b.rows.map(r => new TableRow({ cantSplit: true, children: r.map((t, i) => cell(t, i, false)) }))] });
}

// ---------- lista de fichas ----------
function flist(b, width) {
  const w = [800, Math.round((width - 800) * 0.55)]; w.push(width - w[0] - w[1]);
  const nb = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
  return new Table({ width: { size: width, type: WidthType.DXA }, columnWidths: w, rows: b.items.map(([n, name, st]) =>
    new TableRow({ cantSplit: true, children: [[n, { font: TITLE, color: C.slate }], [name, {}], [st, { size: 17, color: C.gray }]].map(([t, rx], i) =>
      new TableCell({ width: { size: w[i], type: WidthType.DXA }, margins: { top: A3 ? 30 : 60, bottom: A3 ? 30 : 60, left: 60, right: 60 },
        borders: { top: nb, left: nb, right: nb, bottom: { style: BorderStyle.SINGLE, size: 4, color: 'D8CCCA' } },
        children: [T(t, { size: 21, ...rx })] })) })) });
}

// ---------- bloques de las secciones ----------
function secBlocks(s) {
  const out = [], bib = s.id === 'sec06';
  for (const b of s.blocks) {
    switch (b.type) {
      case 'p':
        out.push(bib ? P(b.runs, { indent: { left: 360, hanging: 360 }, spacing: { after: 100, line: 260 } }, { size: A3 ? 19 : 18 })
                     : P(b.runs, { alignment: AlignmentType.LEFT }));
        break;
      case 'lead': out.push(P(b.runs, { spacing: { after: 300, line: 320 } }, { size: BODY_PT + 4 })); break;
      case 'h3': out.push(kicker(b.text)); break;
      case 'term': out.push(P(b.runs, { spacing: { after: 120, line: 290 } })); break;
      case 'refl': out.push(P(b.runs, { spacing: { before: 120, after: 260, line: 290 }, indent: { left: 200 },
        shading: { fill: 'FBEFED', type: ShadingType.CLEAR, color: 'auto' },
        border: { left: { style: BorderStyle.SINGLE, size: 18, color: C.pink, space: 8 } } }, { italics: true })); break;
      case 'fig': out.push(...fig(b, COLW, A3 ? 6200 : 5200)); break;
      case 'table': out.push(cmpTable(b, COLW)); break;
      case 'cap': out.push(capPara(b.runs)); break;
      case 'flist': out.push(flist(b, COLW)); break;
      case 'ia': {
        const sh = { fill: C.soft, type: ShadingType.CLEAR, color: 'auto' };
        out.push(T(b.title.toUpperCase(), { font: TITLE, size: 18, color: C.slate }, { shading: sh, spacing: { before: 300, after: 0 }, keepNext: true,
          border: { top: { style: BorderStyle.SINGLE, size: 24, color: C.soft, space: 6 } } }),
          P(b.runs, { shading: sh, spacing: { after: 200, line: 270 }, border: { bottom: { style: BorderStyle.SINGLE, size: 24, color: C.soft, space: 6 } } }, { size: 18 }));
        break;
      }
    }
  }
  return out;
}

// ---------- ficha ----------
function stageBar(stages, width) {
  const w = Math.floor(width / 6), ws = [w, w, w, w, w, width - 5 * w];
  return new Table({ width: { size: width, type: WidthType.DXA }, columnWidths: ws, rows: [new TableRow({ children: stages.map(([name, on], i) =>
    new TableCell({ width: { size: ws[i], type: WidthType.DXA }, margins: { top: 50, bottom: 50, left: 40, right: 40 },
      shading: { fill: on ? C.ink : 'FFFFFF', type: ShadingType.CLEAR, color: 'auto' },
      borders: Object.fromEntries(['top', 'bottom', 'left', 'right'].map(k => [k, { style: BorderStyle.SINGLE, size: 6, color: C.ink }])),
      children: [T(name, { size: 14, bold: on, color: on ? 'FFFFFF' : '555555' }, { alignment: AlignmentType.CENTER })] })) })] });
}
function ficha(f) {
  const out = [];
  out.push(new Paragraph({ heading: HeadingLevel.HEADING_2, keepNext: true, spacing: { before: 0, after: 120 },
    children: [new TextRun({ text: f.num + '  ', font: TITLE, size: A3 ? 56 : 44, color: C.blue }), new TextRun({ text: f.name, font: FONT, bold: true, size: A3 ? 56 : 44 })] }));
  out.push(P(f.def, { spacing: { after: 200, line: 300 }, border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: C.ink, space: 8 } } }, { size: A3 ? 30 : 26 }));
  for (const part of f.parts) {
    out.push(T(part.h, { bold: true, underline: {}, size: BODY_PT + 2 }, { spacing: { before: 200, after: 60 }, keepNext: true }));
    out.push(P(part.runs, { spacing: { after: 120, line: 300 } }, { size: BODY_PT + 2 }));
  }
  out.push(T('Etapa del proceso', { bold: true, size: BODY_PT }, { spacing: { before: 280, after: 100 }, keepNext: true,
    border: { top: { style: BorderStyle.SINGLE, size: 8, color: C.ink, space: 8 } } }));
  out.push(stageBar(f.stages, COLW));
  out.push(T('Recursos de información', { size: 19 }, { spacing: { before: 200, after: 60 }, keepNext: true }));
  for (const r of f.res) out.push(new Paragraph({ numbering: { reference: 'res', level: 0 }, spacing: { after: 30 }, children: r.map(x => tr(x, { size: 17 })) }));
  if (A3) out.push(colBreak());
  else out.push(new Paragraph({ spacing: { after: 200 }, children: [] }));
  const n = f.figs.length;
  const maxH = A3 ? (n === 1 ? 10500 : n === 2 ? 5600 : 3400) : (n === 1 ? 6500 : 4300);
  for (const b of f.figs) out.push(...fig(b, A3 ? COLW : Math.round(BODY * 0.85), maxH));
  return out;
}

// ---------- portada e índice ----------
function cover() {
  const c = D.cover, out = [];
  out.push(imgPara(c.logo, px(3500), 200, { alignment: AlignmentType.LEFT, spacing: { after: A3 ? 2400 : 600 } }));
  out.push(T(c.kick.toUpperCase(), { bold: true, size: 19, color: C.pink, characterSpacing: 40 }, { spacing: { after: 200 } }));
  c.title.forEach((t, i) => out.push(T(t, { font: TITLE, size: A3 ? 88 : 60 }, { spacing: { after: 0, line: A3 ? 960 : 680, lineRule: 'exact' } })));
  out.push(new Paragraph({ spacing: { before: 300, after: 300 }, border: { bottom: { style: BorderStyle.SINGLE, size: 48, color: C.pink, space: 1 } }, indent: { right: A3 ? COLW - 2600 : BODY - 2600 }, children: [] }));
  c.sub.forEach(t => out.push(T(t, { size: 24, color: '444444' }, { spacing: { after: 40 } })));
  if (A3) out.push(new Paragraph({ spacing: { before: 3600 }, children: [] }));
  else out.push(imgPara(c.img, px(BODY), px(5200), { spacing: { before: 300, after: 40 } }), T(c.credit, { size: 14, color: '777777' }, { alignment: AlignmentType.RIGHT, spacing: { after: 200 } }));
  c.meta.forEach(t => out.push(T(t, { size: 22 }, { spacing: { after: 30 } })));
  if (A3) out.push(colBreak(), imgPara(c.img, px(COLW), px(PAGE.h - 2 * MARGIN - 2200)), T(c.credit, { size: 14, color: '777777' }, { alignment: AlignmentType.RIGHT }));
  return out;
}
function index() {
  const ix = D.index, out = [];
  const quote = [T(ix.quote, { italics: true, size: 30, font: 'Georgia' }, { alignment: AlignmentType.RIGHT, spacing: { before: A3 ? 7000 : 600, after: 120, line: 400 } }),
                 T(ix.cite, { bold: true, size: 19 }, { alignment: AlignmentType.RIGHT, spacing: { after: 600 } })];
  const W = COLW, sh = { fill: C.blue, type: ShadingType.CLEAR, color: 'auto' };
  const list = [T('ÍNDICE', { font: TITLE, size: A3 ? 100 : 80 }, { spacing: { before: A3 ? 600 : 1200, after: 500 } })];
  for (const [n, name, ref] of ix.items) list.push(new Paragraph({ spacing: { after: 0, before: 0, line: 360 },
    tabStops: [{ type: TabStopType.LEFT, position: 900 }, { type: TabStopType.RIGHT, position: W - 200 }],
    border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: '9E6A66', space: 10 } },
    children: [new TextRun({ text: n, font: TITLE, size: 30, color: C.slate }), new TextRun({ text: '\t' + name, font: FONT, size: 26 }),
               new TextRun({ text: '\t' + (PAGES[ref] || ''), font: FONT, size: 26 })] }));
  if (A3) return [...quote, colBreak(), ...list];
  return [...quote, ...list];
}

// ---------- montaje ----------
const footer = new Footer({ children: [new Paragraph({ tabStops: [{ type: TabStopType.RIGHT, position: BODY }],
  children: [new TextRun({ text: 'Joan Martí Muñoz · Grupo 4 · Metodologías del Diseño · ELISAVA 2026-2027', font: FONT, size: 15, color: '888888' }),
             new TextRun({ children: ['\t', PageNumber.CURRENT], font: FONT, size: 15, color: '888888' })] })] });
const emptyFooter = new Footer({ children: [new Paragraph({ children: [] })] });
const pageProps = { page: { size: A3 ? { width: PAGE.h, height: PAGE.w, orientation: PageOrientation.LANDSCAPE } : { width: PAGE.w, height: PAGE.h },
  margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN, footer: 500 } } };
const cols = A3 ? { column: { count: 2, space: GAP, equalWidth: true } } : {};

const units = [];
for (const [kind, i] of D.order) {
  if (kind === 'sec') { const s = D.sections[i]; units.push([secHeading(s), ...secBlocks(s)]); }
  else units.push(ficha(D.fichas[i]));
}
const sections = [
  { properties: { ...pageProps, ...cols, titlePage: true }, footers: { default: footer, first: emptyFooter }, children: cover() },
  { properties: { ...pageProps, ...cols, type: SectionType.NEXT_PAGE }, footers: { default: footer }, children: index() },
  ...units.map(children => ({ properties: { ...pageProps, ...cols, type: SectionType.NEXT_PAGE }, footers: { default: footer }, children })),
];
// el primer encabezado de sección ya abre página nueva con el salto de sección
const doc = new Document({
  creator: 'Joan Martí Muñoz', title: 'Informe de Metodologías del Diseño', language: 'es-ES',
  styles: { default: { document: { run: { font: FONT, size: BODY_PT }, paragraph: { spacing: { after: 140 } } } },
    paragraphStyles: [
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: TITLE, size: 40, color: C.ink }, paragraph: { spacing: { before: 0, after: 360 }, keepNext: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: FONT, size: 44, bold: true }, paragraph: { spacing: { before: 0, after: 120 }, keepNext: true, outlineLevel: 1 } },
    ] },
  numbering: { config: [{ reference: 'res', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 300, hanging: 220 } } } }] }] },
  sections,
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(out, b); console.log('ok', out, b.length); });
