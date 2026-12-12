/* Agente del temario (GEDI.ST): chat con Claude sobre las cinco asignaturas.
   Necesita window.AGENTE_KB (lo inyecta build.py) y el runtime de artifacts de claude.ai (window.claude.use('sample')).
   API para el hub: AgenteTemario.setAsignatura(id|null), AgenteTemario.open({label, text}?), AgenteTemario.close() */
(() => {
  const KB = window.AGENTE_KB || [];
  const KEY = 'gedist-agente-chat';
  const BY = Object.fromEntries(KB.map(s => [s.id, s]));
  const st = {sample: null, off: false, busy: false, ctl: null, scope: null, pin: null, turns: []};
  try { const t = JSON.parse(localStorage.getItem(KEY) || '[]'); if (Array.isArray(t)) st.turns = t.filter(x => x && (x.q || x.text)); } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(st.turns.filter(t => t.role === 'user' || t.text).slice(-30))); } catch (e) {} };
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));

  /* ---------- búsqueda en los apuntes (BM25 sencillo, sin dependencias) ---------- */
  const STOP = new Set('que los las del por con una uno unos unas para como mas pero sus esta este esto estos estas son entre cuando muy sin sobre tambien hay ser era han fue desde todo todos nos ese esa eso cual cuales donde porque puedo puedes hace hacer tengo tiene tienen dame ponme explica explicame explicamelo quiero sabes podrias sobre cosa algo'.split(' '));
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const toks = s => (norm(s).match(/[a-z0-9ñ]+/g) || []).filter(w => (w.length > 2 || /\d/.test(w)) && !STOP.has(w)).map(w => w.length > 5 ? w.slice(0, 5) : w);
  const DOCS = [];
  KB.forEach(s => (s.c || []).forEach((c, i) => {
    const tf = new Map(); const tk = toks(c.t + ' ' + c.t + ' ' + c.x);
    tk.forEach(w => tf.set(w, (tf.get(w) || 0) + 1));
    DOCS.push({id: s.id + ':' + i, sub: s.id, t: c.t, x: c.x, tf, len: tk.length});
  }));
  const DF = new Map(); DOCS.forEach(d => d.tf.forEach((_, w) => DF.set(w, (DF.get(w) || 0) + 1)));
  const AVG = DOCS.reduce((a, d) => a + d.len, 0) / Math.max(1, DOCS.length);
  function search(q, scope, maxChars) {
    const qt = [...new Set(toks(q))]; if (!qt.length) return [];
    const N = DOCS.length;
    const res = DOCS.filter(d => !scope || d.sub === scope).map(d => {
      let sc = 0;
      for (const w of qt) { const f = d.tf.get(w); if (!f) continue; const df = DF.get(w); sc += Math.log(1 + (N - df + .5) / (df + .5)) * f * 2.2 / (f + 1.2 * (.25 + .75 * d.len / AVG)); }
      return {d, sc};
    }).filter(r => r.sc > 1).sort((a, b) => b.sc - a.sc);
    // en «Todas», solo las asignaturas cuyo mejor trozo se acerca al mejor de todos
    const best = {}; res.forEach(r => { best[r.d.sub] = Math.max(best[r.d.sub] || 0, r.sc); });
    const out = []; let n = 0;
    for (const r of res) { if (out.length >= 5 || r.sc < res[0].sc * .5 || best[r.d.sub] < res[0].sc * .75 || n + r.d.x.length > maxChars) continue; out.push(r.d); n += r.d.x.length; }
    return out;
  }

  /* ---------- instrucciones y mensajes ---------- */
  const fecha = () => new Date().toLocaleDateString('es-ES', {weekday: 'long', day: 'numeric', month: 'long', year: 'numeric'});
  const RULES = () => 'Eres el tutor de un estudiante de 1.º del Grado en Ingeniería de Diseño Industrial (GEDI) de Elisava, curso 2026-27, primer semestre. Hoy es ' + fecha() + '. ' +
    'Le ayudas a estudiar sus cinco asignaturas. Este es el temario de cada una, tal como está en su web de estudio:\n\n' +
    KB.map(s => '## ' + s.n + ' (fuente: ' + s.f + ')\n' + s.r).join('\n\n') +
    '\n\nCómo responder:\n- En el idioma en que te escriba (normalmente español), claro y breve, para alguien de primero. Ve al grano y usa ejemplos.\n' +
    '- Apóyate primero en sus apuntes: con cada pregunta te paso, entre <apuntes> y </apuntes>, los fragmentos de sus apuntes que más se parecen a la pregunta. Si la respuesta sale de ahí, dilo («según tus apuntes de …»). Si los apuntes no lo cubren, puedes explicar con conocimiento general, pero avisa en una frase de que no viene de sus apuntes.\n' +
    '- No inventes datos de las asignaturas (fechas de examen, notas, lo que ha dicho el profesorado, lo que entra exactamente): si no están aquí, dile que lo confirme en el campus o en clase.\n' +
    '- Matemáticas en texto plano con símbolos Unicode (x², √, ≠, ∫, λ, ·), sin LaTeX. Matrices como tabla o en líneas [a b; c d].\n' +
    '- Código de Programación en Processing 4 (modo Java), en bloques ```processing. Recuerda que la división entre int es entera y que println de un float escribe al menos un decimal.\n' +
    '- Si te pide preguntas de práctica, pónselas de una en una o en lista numerada y no des las soluciones hasta que responda, salvo que las pida.\n' +
    '- Si la pregunta no tiene que ver con el curso, contéstala brevemente igualmente.';
  function ctxFor(q) {
    const prevQ = [...st.turns].reverse().find(t => t.role === 'user');
    const scope = st.scope;
    let hits = search(q, scope, 9000);
    if (hits.length < 2 && prevQ) hits = search(q + ' ' + prevQ.q, scope, 9000);
    if (!hits.length && scope) hits = search(q, null, 6000);
    const where = scope && BY[scope] ? 'Está en la sección de ' + BY[scope].n + ' de su web de estudio.' : 'Está en la portada de su web de estudio (todas las asignaturas).';
    return {scope, where, pin: st.pin, src: hits.map(d => ({id: d.id, sub: d.sub, t: d.t, x: d.x}))};
  }
  function buildInput() {
    const G = [];
    for (const t of st.turns) {
      if (t.role === 'assistant' && !t.text) continue;
      const last = G[G.length - 1];
      if (last && last.role === t.role) last.items.push(t); else G.push({role: t.role, items: [t]});
    }
    while (G.length > 13) G.shift();
    if (G[0] && G[0].role !== 'user') G.shift();
    const sent = new Set();
    return G.map((g, i) => {
      if (g.role === 'assistant') return {role: 'assistant', content: g.items.map(t => t.text).join('\n\n')};
      const content = g.items.map(t => {
        const c = t.ctx || {src: []};
        let s = c.where ? c.where + '\n' : '';
        if (c.pin && c.pin.text) s += '<pantalla: ' + c.pin.label + '>\n' + c.pin.text.slice(0, 12000) + '\n</pantalla>\n';
        const nuevos = (c.src || []).filter(d => !sent.has(d.id));
        nuevos.forEach(d => sent.add(d.id));
        s += nuevos.length ? '<apuntes>\n' + nuevos.map(d => '### ' + (BY[d.sub] ? BY[d.sub].n : d.sub) + ' · ' + d.t + '\n' + d.x).join('\n\n') + '\n</apuntes>\n'
          : (c.src && c.src.length ? '(Los fragmentos de apuntes relevantes ya van en mensajes anteriores.)\n' : '(No he encontrado fragmentos de sus apuntes para esta pregunta.)\n');
        return s + '\nPregunta del estudiante: ' + t.q;
      }).join('\n\n');
      return {role: 'user', content: i === 0 ? RULES() + '\n\n' + content : content};
    });
  }

  /* ---------- envío ---------- */
  const ERR = {
    not_granted: 'Has elegido no usar Claude en esta página. Si cambias de idea, recarga la página.',
    rate_limited: 'Demasiadas preguntas seguidas o has llegado a tu límite de uso de Claude. Espera un poco y vuelve a enviarla.',
    session_expired: 'Tu sesión de claude.ai ha caducado: vuelve a iniciar sesión.',
    prompt_too_large: 'La conversación es demasiado larga. Pulsa «Nueva» y vuelve a preguntar.',
    refused: 'Claude no ha respondido a esto. Prueba a preguntarlo de otra forma.',
    empty_completion: 'No ha llegado ninguna respuesta. Prueba a preguntarlo de otra forma.'
  };
  const OFF = ['not_granted', 'sampling_disabled', 'not_declared', 'capability_disabled', 'capability_removed'];
  async function send(q, ctx) {
    q = (q || '').trim();
    if (!q || !st.sample || st.busy || st.off) return;
    st.turns.push({role: 'user', q, ctx: ctx || ctxFor(q)});
    const bot = {role: 'assistant', text: ''};
    st.turns.push(bot);
    st.busy = true; st.ctl = new AbortController(); ui(); renderLog();
    try {
      const r = await st.sample(buildInput(), {cache: false, signal: st.ctl.signal, onText: ({text}) => { bot.text = text; renderLast(); }});
      bot.text = r.text;
      if (r.truncated) bot.note = 'La respuesta se ha cortado: pide algo más concreto.';
    } catch (e) {
      const code = e && e.code;
      bot.text = (e && e.text) || '';
      if (code === 'cancelled') bot.note = 'Parado.';
      else if (OFF.includes(code)) { bot.note = ERR[code] || 'El agente no está disponible en esta vista.'; st.off = true; }
      else { bot.note = ERR[code] || 'Se ha cortado la conexión con Claude.'; bot.retry = !['refused', 'prompt_too_large', 'session_expired'].includes(code); }
    }
    st.busy = false; st.ctl = null; ui(); renderLast(); save();
  }

  /* ---------- markdown sencillo: el texto siempre se escapa ---------- */
  const inl = t => t.split('`').map((x, i) => i % 2 ? '<code>' + esc(x) + '</code>' : esc(x).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/(^|[\s(¿¡])\*(?!\s)([^*]+?)\*(?![\w*])/g, '$1<i>$2</i>')).join('');
  function mdText(p) {
    const out = []; let para = [], list = null, tbl = null;
    const flush = () => {
      if (para.length) { out.push('<p>' + inl(para.join(' ')) + '</p>'); para = []; }
      if (list) { out.push('<' + list.t + (list.start > 1 ? ' start="' + list.start + '"' : '') + '>' + list.items.map(x => '<li>' + inl(x) + '</li>').join('') + '</' + list.t + '>'); list = null; }
      if (tbl) { out.push('<table>' + tbl.map((r, k) => '<tr>' + r.map(c => (k ? '<td>' : '<th>') + inl(c) + (k ? '</td>' : '</th>')).join('') + '</tr>').join('') + '</table>'); tbl = null; }
    };
    for (const raw of p.split('\n')) {
      const l = raw.trim(); let m;
      if (!l) { flush(); continue; }
      if (/^\|.*\|$/.test(l)) { if (/^\|[\s:|-]+\|$/.test(l)) continue; if (!tbl) { flush(); tbl = []; } tbl.push(l.slice(1, -1).split('|').map(c => c.trim())); continue; }
      if ((m = l.match(/^#{1,6}\s+(.*)$/))) { flush(); out.push('<p class="at-mh">' + inl(m[1].replace(/\*\*/g, '')) + '</p>'); continue; }
      if ((m = l.match(/^[-*•]\s+(.*)$/))) { if (!list || list.t !== 'ul') { flush(); list = {t: 'ul', items: []}; } list.items.push(m[1]); continue; }
      if ((m = l.match(/^(\d+)[.)]\s+(.*)$/))) { if (!list || list.t !== 'ol') { flush(); list = {t: 'ol', start: +m[1], items: []}; } list.items.push(m[2]); continue; }
      if (list && /^\s{2,}/.test(raw)) { list.items[list.items.length - 1] += ' ' + l; continue; }
      if (list || tbl) flush();
      para.push(l);
    }
    flush();
    return out.join('');
  }
  const md = s => s.split('```').map((p, i) => {
    if (!(i % 2)) return mdText(p);
    const nl = p.indexOf('\n');
    const code = nl >= 0 && /^[\w+#.-]*$/.test(p.slice(0, nl).trim()) ? p.slice(nl + 1) : p;
    return '<pre><code>' + esc(code.replace(/\n+$/, '')) + '</code></pre>';
  }).join('');

  /* ---------- interfaz ---------- */
  const ICON = '<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><path d="M4 4.5h12a1.5 1.5 0 0 1 1.5 1.5v7a1.5 1.5 0 0 1-1.5 1.5H9.2l-3.7 3v-3H4A1.5 1.5 0 0 1 2.5 13V6A1.5 1.5 0 0 1 4 4.5z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>';
  const SUG = {
    _: ['¿Qué entra en cada asignatura?', 'Hazme un plan de repaso para esta semana', 'Ponme 5 preguntas mezcladas de todo'],
    algebra: ['¿Cómo se diagonaliza una matriz?', 'Explícame las coordenadas homogéneas', 'Ponme un ejercicio de gradiente'],
    expresion: ['¿Qué tienes de esta asignatura?', 'Consejos de composición para un póster'],
    programacion: ['¿Cuándo uso una función con retorno?', 'Explícame un constructor con un ejemplo', '¿Cómo leo un fichero con split?'],
    materia: ['¿Cómo se aplica la regla de la palanca?', 'Diferencia entre perlita y martensita', 'Hazme 3 preguntas de enlaces'],
    metodologias: ['Resúmeme el design thinking de Tim Brown', '¿Qué es el doble diamante?', 'Hazme 5 preguntas tipo test']
  };
  const root = document.createElement('div'); root.id = 'at-root';
  root.innerHTML = '<button type="button" class="at-fab" hidden>' + ICON + '<span>Pregunta al agente</span></button>' +
    '<aside class="at-panel" aria-label="Agente del temario" hidden>' +
    '<div class="at-h"><div class="at-tt"><b>Agente del temario</b><span>Responde con tus apuntes de las 5 asignaturas</span></div><button type="button" class="at-btn" data-a="new">Nueva</button><button type="button" class="at-x" data-a="close" aria-label="Cerrar el agente">×</button></div>' +
    '<label class="at-scope">Buscar en <select aria-label="Asignatura"><option value="">Todas las asignaturas</option>' + KB.map(s => '<option value="' + esc(s.id) + '">' + esc(s.n) + '</option>').join('') + '</select></label>' +
    '<div class="at-pin" hidden><span>Ve:</span><b></b><button type="button" class="at-btn" data-a="unpin">Quitar</button></div>' +
    '<div class="at-log" aria-live="polite"></div><div class="at-sug"></div>' +
    '<form class="at-f"><textarea rows="1" placeholder="Escribe tu pregunta" aria-label="Tu pregunta"></textarea><button type="submit" class="at-send">Enviar</button><button type="button" class="at-send" data-a="stop" hidden>Parar</button></form>' +
    '<p class="at-foot">Usa tu cuenta de Claude. Puede equivocarse: contrástalo con tus apuntes.</p></aside>';
  const $ = s => root.querySelector(s);
  const fab = $('.at-fab'), panel = $('.at-panel'), log = $('.at-log'), sel = $('select'), inp = $('textarea'), sendB = $('.at-f button[type=submit]'), stopB = $('[data-a=stop]');

  function msgHTML(t, i) {
    if (t.role === 'user') {
      const sub = t.ctx && t.ctx.scope && BY[t.ctx.scope] ? BY[t.ctx.scope].n : 'Todas';
      const prev = st.turns.slice(0, i).reverse().find(x => x.role === 'user');
      const prevSub = prev && prev.ctx && prev.ctx.scope && BY[prev.ctx.scope] ? BY[prev.ctx.scope].n : 'Todas';
      const pinL = t.ctx && t.ctx.pin && t.ctx.pin.text ? ' · ' + t.ctx.pin.label : '';
      return (!prev || prevSub !== sub || pinL ? '<span class="at-meta">' + esc(sub + pinL) + '</span>' : '') + '<div class="at-u">' + esc(t.q) + '</div>';
    }
    const last = i === st.turns.length - 1, u = st.turns[i - 1];
    const src = u && u.ctx && u.ctx.src && u.ctx.src.length ? '<p class="at-src">Apuntes consultados: ' + esc([...new Set(u.ctx.src.map(d => d.t.replace(/ \(\d+\/\d+\)$/, '').replace(/^Apuntes · /, '')))].join(' · ')) + '</p>' : '';
    const body = t.text ? md(t.text) : (last && st.busy ? '<p class="at-think">Pensando<span>.</span><span>.</span><span>.</span></p>' : '');
    return '<div class="at-a">' + body + (t.text && !(last && st.busy) ? src : '') + (t.note ? '<p class="at-note">' + esc(t.note) + (t.retry && last ? ' <button type="button" class="at-btn" data-retry="' + i + '">Volver a enviar</button>' : '') + '</p>' : '') + '</div>';
  }
  function emptyHTML() {
    if (!st.sample) return '<div class="at-empty"><p><b>El agente no está disponible aquí.</b></p><p>Funciona cuando abres esta web dentro de claude.ai con tu cuenta. Si ya estás en claude.ai, recarga la página y acepta el permiso para usar Claude.</p></div>';
    return '<div class="at-empty"><p><b>Pregunta lo que quieras del temario.</b></p><p>El agente busca en tus apuntes de Álgebra y Cálculo, Programación, Materia y Metodologías del Diseño y te responde con ellos. Elige arriba una asignatura para centrar la búsqueda, o déjalo en «Todas».</p><p>De Expresión Artística todavía no hay apuntes cargados.</p></div>';
  }
  function renderLog() { log.innerHTML = st.turns.length ? st.turns.map(msgHTML).join('') : emptyHTML(); log.scrollTop = log.scrollHeight; }
  function renderLast() {
    const near = log.scrollHeight - log.scrollTop - log.clientHeight < 90, i = st.turns.length - 1, el = log.querySelector('.at-a:last-child');
    if (el && st.turns[i] && st.turns[i].role === 'assistant') el.outerHTML = msgHTML(st.turns[i], i); else renderLog();
    if (near) log.scrollTop = log.scrollHeight;
  }
  function ui() {
    sendB.hidden = st.busy; stopB.hidden = !st.busy;
    sendB.disabled = st.off || !st.sample; inp.disabled = st.off || !st.sample;
    sel.value = st.scope || '';
    const pin = $('.at-pin'); pin.hidden = !(st.pin && st.pin.text); if (!pin.hidden) pin.querySelector('b').textContent = st.pin.label;
    const sug = $('.at-sug');
    sug.innerHTML = st.busy || st.off || !st.sample ? '' : (SUG[st.scope] || SUG._).map(s => '<button type="button">' + esc(s) + '</button>').join('');
  }
  function open(ctx) {
    if (ctx && ctx.text) st.pin = {label: String(ctx.label || 'Lo que tienes en pantalla'), text: String(ctx.text)};
    panel.hidden = false; fab.hidden = true; document.body.classList.add('at-open');
    renderLog(); ui();
    if (matchMedia('(hover: hover)').matches) inp.focus({preventScroll: true});
  }
  function close() { panel.hidden = true; fab.hidden = false; document.body.classList.remove('at-open'); }

  root.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.closest('.at-sug')) return send(b.textContent);
    const a = b.dataset.a;
    if (b === fab) open();
    else if (a === 'close') { close(); fab.focus(); }
    else if (a === 'new') { if (st.ctl) st.ctl.abort(); st.turns = []; st.pin = null; save(); renderLog(); ui(); }
    else if (a === 'stop') { if (st.ctl) st.ctl.abort(); }
    else if (a === 'unpin') { st.pin = null; ui(); }
    else if (b.dataset.retry) {
      const i = +b.dataset.retry, u = st.turns[i - 1];
      if (u && u.role === 'user') { st.turns.splice(i - 1, 2); send(u.q, u.ctx); }
    }
  });
  sel.onchange = () => { st.scope = sel.value || null; ui(); };
  const grow = () => { inp.style.height = 'auto'; inp.style.height = Math.min(inp.scrollHeight, 160) + 'px'; };
  inp.oninput = grow;
  inp.onkeydown = e => { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); $('.at-f').requestSubmit(); } };
  $('.at-f').onsubmit = e => { e.preventDefault(); if (st.busy) return; const q = inp.value; if (!q.trim()) return; inp.value = ''; grow(); send(q); };
  panel.addEventListener('keydown', e => { if (e.key === 'Escape') { close(); fab.focus(); } });

  window.AgenteTemario = {
    setAsignatura(id) { st.scope = id && BY[id] ? id : null; st.pin = null; ui(); },
    open, close,
    get disponible() { return !!st.sample && !st.off; }
  };
  const mount = () => {
    document.body.append(root); fab.hidden = false; ui();
    (async () => {
      let s = null;
      try { if (window.claude && window.claude.use) s = await window.claude.use('sample'); } catch (e) {}
      if (s) { st.sample = s; ui(); if (!panel.hidden) renderLog(); }
    })();
  };
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
})();
