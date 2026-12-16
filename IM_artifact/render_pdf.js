const { chromium } = require('playwright'); const path=require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2400, height: 1600 } });
  for (const [src,out] of [['index.html','IM_A3.pdf'],['a4.html','IM_A4.pdf']]) {
    await p.goto('file://'+path.resolve(src),{waitUntil:'networkidle'}); await p.waitForTimeout(800); await p.evaluate(()=>document.querySelectorAll('.page').forEach(e=>e.style.zoom=''));
    const over = await p.evaluate(()=>[...document.querySelectorAll('.main,.full,.fb,.fl')].filter(e=>e.scrollHeight>e.clientHeight+2).map(e=>{const s=e.closest('section');return [...document.querySelectorAll('section')].indexOf(s)+1+':'+e.className;}));
    console.log(src,'overflow:',over.join(' '));
    await p.pdf({path:out,preferCSSPageSize:true,printBackground:true}); }
  await b.close(); })();
