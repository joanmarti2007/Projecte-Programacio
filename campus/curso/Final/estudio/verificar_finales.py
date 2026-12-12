import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from simulacros_final import FINALS
here = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(here, '..', 'vf')
ok = bad = 0
for S in FINALS:
    for e in S['ej']:
        if 'origen' in e: continue
        pr = e['prueba']; d = os.path.join(base, e['id']); os.makedirs(os.path.join(d, 'data'), exist_ok=True)
        pde = os.path.join(d, e['id'] + '.pde'); open(pde, 'w', encoding='utf-8').write(pr['sketch'] if 'exit();' in pr['sketch'] else pr['sketch'].replace('void setup() {', 'void setup() {\n  setup0();\n  exit();\n}\nvoid setup0() {', 1))
        r = subprocess.run(['python3', '-I', os.path.join(here, 'pde2java.py'), pde, os.path.join(d, 'w'), d], capture_output=True, text=True, timeout=300, encoding='utf-8')
        out = '\n'.join(l.rstrip() for l in r.stdout.splitlines() if not l.startswith('Picked up')).strip()
        if pr['salida'] is None: print('SALIDA', e['id'], '\n' + out); ok += 1; continue
        if out == pr['salida'].strip(): ok += 1
        else: bad += 1; print('DIFERENTE', e['id'], '\n  esperado:', repr(pr['salida']), '\n  real    :', repr(out))
print('ok', ok, 'mal', bad)
