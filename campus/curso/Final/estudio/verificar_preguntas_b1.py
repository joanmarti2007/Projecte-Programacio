import sys, os, subprocess, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preguntas_b1 import Q1 as Q
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vq1')
os.makedirs(base, exist_ok=True)
ok = bad = 0
for x in Q:
    if not x['run']:
        continue
    pde = os.path.join(base, x['id'] + '.pde')
    open(pde, 'w', encoding='utf-8').write(x['run'])
    r = subprocess.run(['python3', '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pde2java.py'), pde, os.path.join(base, 'w_' + x['id'])], capture_output=True, text=True, timeout=300)
    out = '\n'.join(l.rstrip() for l in r.stdout.splitlines() if not l.startswith('Picked up'))
    exp = x['o'][x['a']]
    if out.strip() == exp.strip():
        ok += 1
    else:
        bad += 1
        print('DIFERENTE', x['id'], '\n  esperado:', repr(exp), '\n  real    :', repr(out))
print('ok', ok, 'mal', bad, 'total preguntas', len(Q))
