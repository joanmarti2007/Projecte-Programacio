// node scripts/pdf.js <html> <pdf> [ancho alto]   -> PDF con Chromium
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [html, pdf, w, h] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.resolve(html)); await p.waitForTimeout(800);
  await p.pdf(w ? { path: pdf, width: w, height: h, printBackground: true }
                : { path: pdf, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await b.close(); console.log('PDF:', pdf);
})();
