// Uso: node render.js <html> <salida.pdf> a3|a4 [json con números de página del índice]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [src, out, mode, idxJson] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(src), { waitUntil: 'networkidle' });
  if (mode === 'a4') {
    await p.addScriptTag({ content: fs.readFileSync(path.join(__dirname, 'a4.js'), 'utf8') });
    if (idxJson) {
      const m = JSON.parse(idxJson);
      await p.evaluate(m => document.querySelectorAll('[data-ref]').forEach(el => {
        el.textContent = m[el.dataset.ref] ?? ''; }), m);
    }
    await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  } else {
    await p.pdf({ path: out, width: '420mm', height: '297mm', printBackground: true, preferCSSPageSize: true });
  }
  await b.close();
})();
