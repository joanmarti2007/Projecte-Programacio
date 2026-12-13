/* ---------- preguntas a Claude ---------- */
const CHAT_KEY = 'fp-parcial2-chat';
const CH = {sample: null, off: false, turns: [], pin: null, pinView: null, ctl: null, busy: false};
try { const t = JSON.parse(localStorage.getItem(CHAT_KEY) || '[]'); if (Array.isArray(t)) CH.turns = t.filter(x => x && ((x.role === 'user' && x.q) || (x.role === 'assistant' && x.text))); } catch (e) {}
function saveChat() { try { localStorage.setItem(CHAT_KEY, JSON.stringify(CH.turns.filter(t => t.role === 'user' || t.text).slice(-30))); } catch (e) {} }
const ICON = '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><path d="M4 4.5h12a1.5 1.5 0 0 1 1.5 1.5v7a1.5 1.5 0 0 1-1.5 1.5H9.2l-3.7 3v-3H4A1.5 1.5 0 0 1 2.5 13V6A1.5 1.5 0 0 1 4 4.5z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>';
const plain = html => { const d = document.createElement('div'); d.innerHTML = html; return d.textContent.replace(/\s+/g, ' ').trim(); };
const curView = () => { const h = (location.hash || '#inicio').slice(1); return VIEWS.includes(h) ? h : 'inicio'; };

/* lo que el alumno tiene en pantalla, como texto */
function toText(el) {
  if (!el) return '';
  let out = '';
  const walk = n => {
    if (n.nodeType === 3) { out += n.nodeValue.replace(/\s+/g, ' '); return; }
    if (n.nodeType !== 1 || n.matches('button,.stage,svg,script,style,.ask-row,input,textarea')) return;
    if (n.matches('pre.code')) { const c = n.querySelector('code'); out += '\n```\n' + (SRC.get(c) || c.textContent) + '\n```\n'; return; }
    if (n.tagName === 'PRE') { out += '\n' + n.textContent + '\n'; return; }
    const blk = /^(P|LI|H\d|DIV|SECTION|TR|FIGURE|UL|OL|TABLE|FIGCAPTION|DETAILS|SUMMARY)$/.test(n.tagName);
    if (n.tagName === 'LI') out += '\n- '; else if (blk) out += '\n';
    if (n.tagName === 'TD' || n.tagName === 'TH') out += ' | ';
    n.childNodes.forEach(walk);
    if (blk) out += '\n';
  };
  walk(el);
  return out.replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim().slice(0, 20000);
}
function secCtx(sec) {
  const h = sec.querySelector('h2');
  return {kind: 'apuntes', label: 'Apuntes · ' + (h ? h.textContent.trim() : ''), text: 'Apartado de los apuntes que está leyendo:\n' + toText(sec)};
}
function qCtx(q, picked, where) {
  const L = 'ABCD', o = orderFor(q);
  let t = 'Pregunta del ' + where + ' (tema: ' + TN[q.t] + '):\n' + plain(q.q) + (q.code ? '\n```\n' + q.code + '\n```' : '') + '\nOpciones, en el orden en que las ve:\n' + o.map((oi, k) => L[k] + ') ' + q.o[oi]).join('\n');
  if (picked != null) t += '\n\nEl estudiante ha elegido la ' + L[o.indexOf(picked)] + '. La correcta es la ' + L[o.indexOf(q.a)] + '.\nExplicación que da la página: ' + plain(q.e);
  else t += '\n\nTodavía no ha respondido: si te pregunta, ayúdale a razonar y no le digas qué opción es la correcta salvo que te lo pida.';
  return {kind: picked == null ? 'test' : (picked === q.a ? 'test-ok' : 'test-ko'), label: where + ' · ' + TN[q.t], text: t};
}
function exCtx(e, k) {
  const st = S.sims[curSim.id] || {text: {}}, det = document.querySelector('#ex-' + e.id + ' details.sol'), ans = (st.text[e.id] || '').trim();
  let t = curSim.titulo + ', ' + (e.n ? 'ejercicio ' + e.n : 'ejercicio ' + (k + 1)) + ' (' + e.titulo + ', ' + e.puntos + ' puntos):\n' + plain(e.enunciado) +
    (e.codigo ? '\n```\n' + e.codigo + '\n```' : '') + (e.datos || []).map(d => '\nFichero data/' + d[0] + ':\n```\n' + d[1].slice(0, 3000) + '\n```').join('') +
    (e.pista ? '\n\nPistas del dossier del profesor («Si te atascas»):\n' + e.pista.map(p => '- ' + plain(p)).join('\n') : '') +
    '\n\nSolución de referencia (comprobada en Processing):\n```\n' + e.solucion + '\n```' + (e.salida ? '\nSalida al probarla: ' + e.salida : '') +
    '\nCriterios de corrección:\n' + e.criterios.map(c => '- ' + c[0] + ' (' + c[1] + ' p)').join('\n') +
    (ans ? '\n\nRespuesta que ha escrito el estudiante:\n```\n' + ans + '\n```' : '\n\nEl estudiante aún no ha escrito nada en este ejercicio.');
  t += det && det.open ? '\nYa ha abierto la solución.' : '\nTodavía NO ha abierto la solución: no le escribas el código de la solución; dale pistas o corrige lo que ha escrito, salvo que te pida la solución explícitamente.';
  return {kind: 'ex', label: curSim.titulo.replace('Examen de prueba', 'Examen').replace('Taller de repaso del profesor', 'Taller') + ' · ' + (e.n || 'ejercicio ' + (k + 1)), text: t};
}
function simText() {
  const st = S.sims[curSim.id] || {text: {}};
  return curSim.titulo + ' (' + (curSim.min || 60) + ' minutos, ' + curSim.ej.reduce((a, e) => a + e.puntos, 0) + ' puntos). Enunciados:\n\n' + curSim.ej.map((e, k) => (e.n || 'Ejercicio ' + (k + 1)) + ' · ' + e.titulo + ' (' + e.puntos + ' p): ' + plain(e.enunciado) +
    (e.codigo ? '\n```\n' + e.codigo + '\n```' : '') + ((st.text[e.id] || '').trim() ? '\nLo que ha escrito el estudiante:\n```\n' + st.text[e.id].trim() + '\n```' : '')).join('\n\n') +
    '\n\nNo le des las soluciones completas salvo que te las pida: ayúdale a llegar a ellas.';
}
function codeCtx(f) {
  if (f.closest('#q-box, #qk') && curQ) return qCtx(curQ.q, curQ.picked, quick ? 'test rápido' : 'test');
  const ex = f.closest('.ex');
  if (ex && curSim && !f.closest('details')) { const k = curSim.ej.findIndex(e => 'ex-' + e.id === ex.id); if (k >= 0) return exCtx(curSim.ej[k], k); }
  const c = f.querySelector('pre.code code'), src = SRC.get(c) || c.textContent, tab = f.querySelector('.ed-tab');
  const box = f.closest('section.ap, .ex, .f-card'), h = box && box.querySelector('h2, h3');
  const where = h ? h.textContent.replace(/\s+/g, ' ').trim() : '';
  let text = 'Código que está mirando' + (where ? ' (en «' + where + '»)' : '') + ':\n```\n' + src + '\n```';
  const out = f.querySelector('.ed-out pre'), con = f.querySelector('.stage .console'), nota = f.querySelector('.f-nota');
  if (nota) text += '\nNota del formulario: ' + nota.textContent.trim();
  if (out) text += '\nSalida comprobada en Processing:\n' + out.textContent;
  if (con && con.textContent.trim()) text += '\nLo que ha salido al ejecutarlo en la página (Processing.js):\n' + con.textContent;
  f.querySelectorAll('.files textarea').forEach(ta => { text += '\nFichero data/' + ta.dataset.f + ' (puede haberlo editado):\n' + ta.value.slice(0, 3000); });
  return {kind: 'code', label: 'Código · ' + (tab && tab.textContent !== 'solución' ? tab.textContent : where || 'ejemplo').slice(0, 48), text};
}
function planText() {
  return $$('#plan .day').map(d => [...d.querySelectorAll('.dh span')].map(s => s.textContent).join(', ') + ' — ' + ([...d.querySelectorAll('h4')].map(h => h.textContent).join(' / ') || 'día libre') + '\n' +
    [...d.querySelectorAll('.task')].map(t => (t.querySelector('input').checked ? '  [hecho] ' : '  [ ] ') + t.textContent.trim()).join('\n')).join('\n');
}
function autoCtx() {
  const v = curView();
  if (v === 'apuntes') { const a = $('#toc a.cur') || $('#toc a'), sec = a && document.getElementById(a.dataset.sec); if (sec) return secCtx(sec); }
  if (v === 'formulario') return {kind: 'formulario', label: 'Formulario' + (fTopic !== 'all' ? ' · ' + TN[fTopic] : ''), text: 'Tarjetas del formulario que tiene en pantalla:\n' + $$('#f-grid .f-card').map(toText).join('\n\n').slice(0, 20000)};
  if (v === 'test' && curQ) return qCtx(curQ.q, curQ.picked, 'test');
  if (v === 'examenes') {
    if (quick && curQ) return qCtx(curQ.q, curQ.picked, 'test rápido');
    if (curSim) return {kind: 'sim', label: curSim.titulo, text: simText()};
    return {kind: 'sims', label: 'Exámenes de prueba', text: 'Está en la lista de exámenes de prueba. Primero, el taller de repaso del profesor (dossier de los Talleres 4 y 9, 2 horas): parte A funciones con retorno (A1–A4), B escribir una clase (B1–B3), C leer, completar y arreglar código (C1–C6) y E teoría (E1–E5), con las pistas del dossier; es el formato real del examen. Después, tres exámenes de prueba hechos antes del dossier con el formato del parcial 1 (funciones 2 p, cambio de estado 2,5 p, lectura de ficheros 2,5 p, objetos 3 p, 60 minutos) y un test rápido de 20 preguntas en 20 minutos.'};
  }
  if (v === 'calendario') return {kind: 'cal', label: 'Calendario y plan de estudio', text: 'Plan de estudio que ve en la página (marcado [hecho] lo que ya ha hecho):\n' + planText() + '\n\nFechas del curso:\n' + DATES.map(d => d[0] + ' (' + d[1] + '): ' + d[2]).join('\n')};
  return {kind: 'inicio', label: 'Inicio', text: 'Página de inicio de la web de estudio.\n' + $$('#v-inicio .card').map(toText).join('\n\n')};
}
const SUG = {
  inicio: ['¿Por dónde empiezo a estudiar?', 'Resúmeme el Bloque 2 en 5 minutos', '¿Qué suele costar más de este parcial?'],
  cal: ['Hoy solo tengo una hora: ¿qué hago?', 'Me he saltado un día: ¿cómo me reorganizo?'],
  apuntes: ['Explícamelo más fácil', 'Ponme otro ejemplo', 'Hazme 3 preguntas de este tema'],
  formulario: ['¿Cuándo uso cada plantilla?', 'Ponme un ejercicio para practicar'],
  code: ['Explícamelo línea a línea', '¿Qué sale por consola y por qué?', 'Ponme un ejercicio parecido'],
  test: ['Dame una pista sin decirme la respuesta', '¿Qué concepto se pregunta aquí?'],
  'test-ok': ['¿Por qué las otras opciones están mal?', 'Ponme una pregunta parecida'],
  'test-ko': ['¿Por qué mi respuesta está mal?', 'Explícame el concepto desde cero', 'Ponme una pregunta parecida'],
  sims: ['¿Cómo me organizo los 60 minutos?', '¿Qué conviene repasar antes de hacer uno?'],
  sim: ['¿Por qué ejercicio empiezo?', 'Dame una pista para el ejercicio 1'],
  ex: ['Dame una pista', 'Revisa mi respuesta', '¿Cuántos puntos sacaría?', 'Explícame la solución paso a paso']
};
const RULES = () => 'Eres el tutor de Fundamentos de Programación (1.º del Grado en Ingeniería de Diseño Industrial, Elisava) de un estudiante que prepara el segundo examen parcial. Hoy es ' + fmt(today()) + '; la fecha probable del examen es el ' + fmt(pd(S.examDate)) + ' (sin confirmar). ' +
  'Entran: funciones y paso de parámetros, funciones con retorno, cambio de estado y eventos (mousePressed, keyPressed), lectura de ficheros (BufferedReader con try/catch, loadStrings, split, int() y float()), programación orientada a objetos (clase, atributos, constructor, métodos, new, arrays de objetos, getters y setters) y esquemas de búsqueda. Formato del parcial, según el dossier del taller de repaso que ha dado el profesor (Talleres 4 y 9; ejercicios del mismo tipo y con los mismos puntos que los exámenes de los dos últimos cursos): A) una función con retorno, 1,5 a 2 p (0,5 por recibir lo que pide, un número o un array; 0,5 por devolver el valor; 0,5 por escribir por consola lo que pide); B) escribir una clase entera y el programa (setup y draw) que la usa, 2,5 a 3 p; C) leer, completar y arreglar código: describir una clase, completar un programa, detectar un error y arreglarlo y decir qué saldrá por consola, 4 p; E) dos preguntas de teoría de 1 p, siempre con una explicación corta y un ejemplo de código. Unos 10 minutos por punto. El test del bloque 1 (parte D) sale en el final y en la recuperación, no en el parcial.\n' +
  'Responde en el idioma en que te escriba (normalmente español), claro y breve, para alguien que empieza a programar. Usa Processing 4 en modo Java y el estilo de sus apuntes. Pon el código en bloques ```processing. Si su código tiene errores, di en qué línea y por qué. Cuando digas qué sale por consola, sigue el programa paso a paso; recuerda que Processing escribe los float con un decimal como mínimo (5.0) y que la división entre int es entera. ' +
  'No inventes datos de la asignatura (fechas, formato del examen, notas, lo que ha dicho el profesor): si no están en el contexto, dile que lo confirme en clase o en el aula virtual.\n' +
  'Entre <contexto> y </contexto> va lo que el estudiante tiene en pantalla en la web de estudio cuando pregunta.';
function buildInput() {
  const T = [];
  for (const t of CH.turns) {
    if (t.role === 'assistant' && !t.text) continue;
    const last = T[T.length - 1];
    if (last && last.role === t.role) last.items.push(t); else T.push({role: t.role, items: [t]});
  }
  while (T.length > 13) T.shift();
  if (T[0] && T[0].role !== 'user') T.shift();
  let prevCtx = null;
  return T.map((g, i) => {
    if (g.role === 'assistant') return {role: 'assistant', content: g.items.map(t => t.text).join('\n\n')};
    const content = g.items.map(t => {
      let s = '';
      if (t.ctx && t.ctx.text !== prevCtx) { s = '<contexto: ' + t.ctx.label + '>\n' + t.ctx.text + '\n</contexto>\n\n'; prevCtx = t.ctx.text; }
      return s + 'Pregunta del estudiante: ' + t.q;
    }).join('\n\n');
    return {role: 'user', content: i === 0 ? RULES() + '\n\n' + content : content};
  });
}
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
  if (!q || !CH.sample || CH.busy || CH.off) return;
  CH.turns.push({role: 'user', q, ctx: ctx || CH.pin || autoCtx()});
  const bot = {role: 'assistant', text: ''};
  CH.turns.push(bot);
  CH.busy = true; CH.ctl = new AbortController(); setBusy(); renderLog(true);
  try {
    const r = await CH.sample(buildInput(), {cache: false, signal: CH.ctl.signal, onText: ({text}) => { bot.text = text; renderLast(); }});
    bot.text = r.text;
    if (r.truncated) bot.note = 'La respuesta se ha cortado: pide algo más concreto.';
  } catch (e) {
    const code = e && e.code;
    bot.text = (e && e.text) || '';
    if (code === 'cancelled') bot.note = 'Parado.';
    else if (OFF.includes(code)) { bot.note = ERR[code] || 'El chat no está disponible en esta vista.'; CH.off = true; document.body.classList.remove('chat-on'); }
    else { bot.note = ERR[code] || 'Se ha cortado la conexión con Claude.'; bot.retry = !['refused', 'prompt_too_large', 'session_expired'].includes(code); }
  }
  CH.busy = false; CH.ctl = null; setBusy(); renderLast(); renderSug(); saveChat();
}
function setBusy() {
  $('#chat-send').hidden = CH.busy; $('#chat-stop').hidden = !CH.busy;
  $('#chat-send').disabled = CH.off || !CH.sample; $('#chat-in').disabled = CH.off;
  renderSug();
}

/* markdown sencillo: el texto siempre se escapa */
function inl(t) {
  return t.split('`').map((x, i) => i % 2 ? '<code>' + esc(x) + '</code>' : esc(x).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/(^|[\s(¿¡])\*(?!\s)([^*]+?)\*(?![\w*])/g, '$1<i>$2</i>')).join('');
}
function mdText(p) {
  const out = []; let para = [], list = null, tbl = null;
  const flush = () => {
    if (para.length) { out.push('<p>' + inl(para.join(' ')) + '</p>'); para = []; }
    if (list) { out.push('<' + list.t + (list.start > 1 ? ' start="' + list.start + '"' : '') + '>' + list.items.map(x => '<li>' + inl(x) + '</li>').join('') + '</' + list.t + '>'); list = null; }
    if (tbl) { out.push('<div class="tbl"><table>' + tbl.map((r, k) => '<tr>' + r.map(c => (k ? '<td>' : '<th>') + inl(c) + (k ? '</td>' : '</th>')).join('') + '</tr>').join('') + '</table></div>'); tbl = null; }
  };
  for (const raw of p.split('\n')) {
    const l = raw.trim(); let m;
    if (!l) { flush(); continue; }
    if (/^\|.*\|$/.test(l)) { if (/^\|[\s:|-]+\|$/.test(l)) continue; if (!tbl) { flush(); tbl = []; } tbl.push(l.slice(1, -1).split('|').map(c => c.trim())); continue; }
    if ((m = l.match(/^#{1,6}\s+(.*)$/))) { flush(); out.push('<p class="mh">' + inl(m[1].replace(/\*\*/g, '')) + '</p>'); continue; }
    if ((m = l.match(/^[-*•]\s+(.*)$/))) { if (!list || list.t !== 'ul') { flush(); list = {t: 'ul', items: []}; } list.items.push(m[1]); continue; }
    if ((m = l.match(/^(\d+)[.)]\s+(.*)$/))) { if (!list || list.t !== 'ol') { flush(); list = {t: 'ol', start: +m[1], items: []}; } list.items.push(m[2]); continue; }
    if (list && /^\s{2,}/.test(raw)) { list.items[list.items.length - 1] += ' ' + l; continue; }
    if (list || tbl) flush();
    para.push(l);
  }
  flush();
  return out.join('');
}
function md(s) {
  return s.split('```').map((p, i) => {
    if (!(i % 2)) return mdText(p);
    const nl = p.indexOf('\n');
    const code = nl >= 0 && /^[\w+#.-]*$/.test(p.slice(0, nl).trim()) ? p.slice(nl + 1) : p;
    return '<figure class="ed"><pre class="code"><code data-hl="1">' + hl(code.replace(/\n+$/, '')) + '</code></pre></figure>';
  }).join('');
}

/* panel */
function msgHTML(t, i) {
  if (t.role === 'user') {
    let prev = null; for (let k = i - 1; k >= 0; k--) if (CH.turns[k].role === 'user') { prev = CH.turns[k]; break; }
    const show = t.ctx && (!prev || !prev.ctx || prev.ctx.label !== t.ctx.label);
    return (show ? '<span class="msg-ctx">Sobre: ' + esc(t.ctx.label) + '</span>' : '') + '<div class="msg u"><p>' + esc(t.q) + '</p></div>';
  }
  const last = i === CH.turns.length - 1;
  const body = t.text ? md(t.text) : (last && CH.busy ? '<p class="thinking">Pensando<span>.</span><span>.</span><span>.</span></p>' : '');
  return '<div class="msg a">' + body + (t.note ? '<p class="msg-note">' + esc(t.note) + (t.retry && last ? ' <button type="button" class="chip" data-retry="' + i + '">Volver a enviar</button>' : '') + '</p>' : '') + '</div>';
}
function renderLog(toEnd) {
  const log = $('#chat-log');
  log.innerHTML = CH.turns.length ? CH.turns.map(msgHTML).join('') : '<div class="chat-empty"><p><b>Pregunta lo que no entiendas.</b></p><p>Claude ve la parte de la página que tienes delante (te lo indica arriba): el apartado de los apuntes, el código, la pregunta del test o el ejercicio del examen. En el código y en los ejercicios tienes también un botón para preguntar por eso en concreto.</p></div>';
  if (toEnd !== false) log.scrollTop = log.scrollHeight;
}
function renderLast() {
  const log = $('#chat-log'), near = log.scrollHeight - log.scrollTop - log.clientHeight < 90;
  const el = log.querySelector('.msg.a:last-child'), i = CH.turns.length - 1;
  if (el && CH.turns[i].role === 'assistant') el.outerHTML = msgHTML(CH.turns[i], i); else renderLog();
  if (near) log.scrollTop = log.scrollHeight;
}
function renderCtx() {
  if ($('#chat').hidden) return;
  const c = CH.pin || autoCtx();
  $('#chat-ctx').innerHTML = '<span>Ve:</span><b title="' + esc(c.label) + '">' + esc(c.label) + '</b>' + (CH.pin ? '<button type="button" class="chip" id="ctx-x" aria-label="Volver a usar lo que hay en pantalla">Quitar</button>' : '');
  if (CH.pin) $('#ctx-x').onclick = () => { CH.pin = null; renderCtx(); renderSug(); };
  renderSug();
}
function renderSug() {
  const box = $('#chat-sug');
  if (CH.busy || CH.off || !CH.sample || $('#chat').hidden) { box.innerHTML = ''; return; }
  const c = CH.pin || autoCtx();
  box.innerHTML = (SUG[c.kind] || []).map(s => '<button type="button">' + esc(s) + '</button>').join('');
  box.querySelectorAll('button').forEach(b => b.onclick = () => send(b.textContent));
}
function openChat(ctx) {
  if (ctx) { CH.pin = ctx; CH.pinView = curView(); }
  $('#chat').hidden = false; document.body.classList.add('chat-open'); $('#ask-fab').hidden = true;
  renderLog(); renderCtx(); setBusy();
  if (matchMedia('(hover: hover)').matches) $('#chat-in').focus({preventScroll: true});
}
function askNow(ctx, q) { openChat(ctx); send(q, ctx); }
function closeChat() {
  $('#chat').hidden = true; document.body.classList.remove('chat-open');
  $('#ask-fab').hidden = !CH.sample || CH.off;
}
function chatRoute(v) { if (CH.pin && CH.pinView !== v) CH.pin = null; renderCtx(); }
function addAsk(root) {
  const r = root || document;
  r.querySelectorAll('figure.ed:not([data-ask])').forEach(f => {
    if (f.closest('.chat') || !f.querySelector('pre.code')) return;
    f.dataset.ask = 1;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'ask-code'; b.innerHTML = ICON + '<span>Preguntar</span>';
    b.setAttribute('aria-label', 'Preguntar a Claude por este código');
    b.onclick = () => openChat(codeCtx(f)); f.append(b);
  });
  r.querySelectorAll('.f-card:not([data-ask])').forEach(f => {
    f.dataset.ask = 1;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'ask-inline ask-card'; b.innerHTML = ICON + '<span>Preguntar por esta plantilla</span>';
    b.onclick = () => openChat(codeCtx(f)); f.append(b);
  });
}
function bindChat() {
  $('#ask-fab').onclick = () => openChat(null);
  $('#chat-x').onclick = closeChat;
  $('#chat-new').onclick = () => { if (CH.busy && CH.ctl) CH.ctl.abort(); CH.turns = []; saveChat(); renderLog(); renderSug(); };
  $('#chat-stop').onclick = () => { if (CH.ctl) CH.ctl.abort(); };
  const inp = $('#chat-in');
  const grow = () => { inp.style.height = 'auto'; inp.style.height = Math.min(inp.scrollHeight, 160) + 'px'; };
  inp.oninput = grow;
  inp.onkeydown = e => { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); $('#chat-f').requestSubmit(); } };
  $('#chat-f').onsubmit = e => { e.preventDefault(); if (CH.busy) return; const q = inp.value; if (!q.trim()) return; inp.value = ''; grow(); send(q); };
  $('#chat-log').addEventListener('click', e => {
    const b = e.target.closest('[data-retry]'); if (!b) return;
    const i = +b.dataset.retry, u = CH.turns[i - 1];
    if (!u || u.role !== 'user') return;
    CH.turns.splice(i - 1, 2); send(u.q, u.ctx);
  });
  $('#chat').addEventListener('keydown', e => { if (e.key === 'Escape') { closeChat(); $('#ask-fab').focus(); } });
  $$('section.ap').forEach(sec => {
    const row = document.createElement('div'); row.className = 'ask-row';
    const b = document.createElement('button'); b.type = 'button'; b.className = 'ask-inline'; b.innerHTML = ICON + '<span>Preguntar a Claude sobre este tema</span>';
    b.onclick = () => openChat(secCtx(sec)); row.append(b);
    const src = sec.querySelector('.src'); if (src) src.before(row); else sec.append(row);
  });
  (async () => {
    let s = null;
    try { if (window.claude && window.claude.use) s = await window.claude.use('sample'); } catch (e) {}
    if (!s) return;
    CH.sample = s; document.body.classList.add('chat-on'); $('#ask-fab').hidden = !$('#chat').hidden; setBusy();
  })();
}
