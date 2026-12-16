{
const $ = s => document.querySelector(s);
const SEL = 'p,h1,h2,h3,h4,h5,li,td,th,blockquote,figcaption,.cover-im,.cover-meta';
const OK = new Set(['B','I','EM','STRONG','BR','MARK','SUP','SUB','CITE','SPAN']);
const esc = t => t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const clean = n => [...n.childNodes].map(c => {
  if (c.nodeType === 3) return esc(c.nodeValue);
  if (c.nodeType !== 1) return '';
  const t = c.tagName;
  if (t === 'BR') return '<br>';
  if (t === 'DIV' || t === 'P') return '<br>' + clean(c);
  if (!OK.has(t)) return clean(c);
  const tag = t.toLowerCase(), cls = t === 'SPAN' && c.classList.contains('ref') ? ' class="ref"' : '';
  return `<${tag}${cls}>${clean(c)}</${tag}>`;
}).join('');
let state = {t:{}, img:{}}, saved = '{"t":{},"img":{}}', loaded = false;
const orig = {};
let editing = false, dirty = false, art = null, assets = null, busy = false, canWrite = true;
const doc = $('#doc'), msg = $('#msg'), bEdit = $('#b-edit'), bSave = $('#b-save'), bUndo = $('#b-undo'), pick = $('#pick');

function render() {
  doc.replaceChildren($('#tpl').content.cloneNode(true));
  doc.querySelectorAll('[data-ref]').forEach(el => { const t = doc.querySelector('#' + CSS.escape(el.dataset.ref)); if (t) el.textContent = t.closest('.page').querySelector('.pnum')?.textContent || ''; });
  const els = [...doc.querySelectorAll(SEL)].filter(e => !e.parentElement.closest(SEL) && !e.querySelector('[data-ref]'));
  els.forEach((e, k) => { e.dataset.k = k; orig[k] = clean(e); if (state.t[k] != null) e.innerHTML = state.t[k]; });
  [...doc.querySelectorAll('.page img, .slot.empty')].forEach((e, k) => {
    e.dataset.i = k;
    const r = state.img[k]; if (!r) return;
    let im = e;
    if (e.tagName !== 'IMG') { im = document.createElement('img'); im.style.cssText = e.style.cssText; im.dataset.i = k; e.replaceWith(im); }
    im.src = r.url; im.style.objectFit = 'cover';
  });
  setEdit(editing); fit();
}
function fit() {
  const p = doc.querySelector('.page'); if (!p) return;
  p.style.zoom = 1; const z = Math.min(1, innerWidth / (p.offsetWidth + 30));
  doc.querySelectorAll('.page').forEach(e => e.style.zoom = z);
}
function setEdit(on) {
  editing = on;
  doc.classList.toggle('editing', on);
  doc.querySelectorAll('[data-k]').forEach(e => on ? e.setAttribute('contenteditable', 'true') : e.removeAttribute('contenteditable'));
  bEdit.textContent = on ? 'Terminar de editar' : 'Editar';
  bEdit.setAttribute('aria-pressed', on);
  btns();
  if (on && !dirty) say(assets ? 'Haz clic en un texto para cambiarlo, o en una foto o un hueco para subir otra.' : 'Haz clic en un texto para cambiarlo.');
}
function btns() { bSave.hidden = bUndo.hidden = !editing && !dirty; bSave.disabled = bUndo.disabled = !dirty || busy; }
const say = t => { msg.textContent = t; };
function collect() {
  doc.querySelectorAll('[data-k]').forEach(e => { const k = e.dataset.k, h = clean(e); if (h === orig[k]) delete state.t[k]; else state.t[k] = h; });
}
async function save() {
  if (!art || busy) return;
  collect(); busy = true; btns(); say('Guardando…');
  const json = JSON.stringify(state);
  try { await art.publish({'state.json': {content: json, contentType: 'application/json'}}); saved = json; dirty = false; say('Guardado. Las demás personas verán esta versión.'); }
  catch (e) {
    const c = e && e.code;
    if (c === 'conflict') say('Otra persona ha guardado antes. La página se recarga con su versión.');
    else if (['not_granted','not_writer','not_declared','consent_required','capability_disabled','capability_removed'].includes(c)) { readOnly(); say('Esta vista es de solo lectura: aquí no se puede guardar.'); }
    else say('No se ha podido guardar. Vuelve a probar en un momento.');
  }
  busy = false; btns();
}
doc.addEventListener('input', () => { if (!dirty) { dirty = true; say('Cambios sin guardar.'); btns(); } });
doc.addEventListener('paste', e => {
  if (!editing) return; e.preventDefault();
  document.execCommand('insertText', false, e.clipboardData.getData('text/plain'));
});
let target = null;
doc.addEventListener('click', e => {
  if (!editing || !assets) return;
  const t = e.target.closest('[data-i]'); if (!t) return;
  target = t.dataset.i; pick.value = ''; pick.click();
});
pick.addEventListener('change', async () => {
  const f = pick.files[0]; if (!f || target == null) return;
  say('Subiendo la foto…');
  try {
    const r = await assets.upload(f);
    collect(); state.img[target] = {id: r.id, url: r.url}; dirty = true; render(); say('Foto cambiada. Guarda para conservarla.');
  } catch (e) { say(e && e.code === 'unsupported_type' ? e.message : 'No se ha podido subir la foto.'); }
});
bEdit.addEventListener('click', () => setEdit(!editing));
bSave.addEventListener('click', save);
bUndo.addEventListener('click', () => {
  state = JSON.parse(saved);
  dirty = false; render(); say('Cambios descartados.');
});
addEventListener('resize', fit);
addEventListener('beforeunload', e => { if (dirty) e.preventDefault(); });
function readOnly() { canWrite = false; setEdit(false); dirty = false; bEdit.hidden = true; btns(); }
function ready() { if (loaded && art && canWrite) { bEdit.hidden = false; } }
render();
fetch('state.json', {cache: 'no-store'}).then(r => r.ok ? r.json() : Promise.reject(r.status)).then(j => {
  state = Object.assign({t:{}, img:{}}, j); saved = JSON.stringify(state); loaded = true; render(); ready();
}).catch(() => say('No se han podido cargar los cambios guardados; se muestra la versión base.'));
(async () => {
  try { art = await window.claude?.use?.('artifact') ?? null; } catch (e) {}
  try { assets = await window.claude?.use?.('assets') ?? null; } catch (e) {}
  ready();
})();
}
