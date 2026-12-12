import sys, os, re, subprocess, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apuntes
here = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(here, '..', 'va'); os.makedirs(base, exist_ok=True)
# extrae cada bloque con salida: <pre class="code"><code>CODE</code></pre>...<div class="ed-out"><span>…</span><pre>OUT</pre>
todo = ''.join(x[3] for x in apuntes.APUNTES)
ok = bad = 0
for k, m in enumerate(re.finditer(r'<pre class="code"><code>((?:(?!</code>).)*)</code></pre>(?:<button[^>]*>(?:(?!</button>).)*</button>)?<div class="ed-out"><span>[^<]*</span><pre>((?:(?!</pre>).)*)</pre>', todo, re.S)):
    code, out = H.unescape(m.group(1)), H.unescape(m.group(2))
    if 'void setup() {' in code:
        code = code.replace('void setup() {', 'void setup() {\n  setup0();\n  exit();\n}\nvoid setup0() {', 1)
    else:
        code = code + '\nexit();'
    pde = os.path.join(base, 'a%02d.pde' % k); open(pde, 'w', encoding='utf-8').write(code)
    r = subprocess.run(['python3', '-I', os.path.join(here, 'pde2java.py'), pde, os.path.join(base, 'w%02d' % k)], capture_output=True, text=True, timeout=300, encoding='utf-8')
    real = '\n'.join(l.rstrip() for l in r.stdout.splitlines() if not l.startswith('Picked up')).strip()
    if real == out.strip(): ok += 1
    else: bad += 1; print('DIFERENTE bloque', k, '\n  esperado:', repr(out), '\n  real    :', repr(real))
print('ok', ok, 'mal', bad)
