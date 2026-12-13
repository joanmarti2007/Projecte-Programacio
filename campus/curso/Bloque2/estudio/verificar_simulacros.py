import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from simulacros import SIMS
from taller import TALLER
SIMS = [TALLER] + SIMS
SOLO = sys.argv[1] if len(sys.argv) > 1 else ''
here = os.path.dirname(os.path.abspath(__file__))
base = os.path.join(here, '..', 'vs')
ok = bad = 0
for S in SIMS:
    for e in S['ej']:
        pr = e['prueba']
        if not pr or not e['id'].startswith(SOLO):
            continue
        d = os.path.join(base, e['id']); os.makedirs(os.path.join(d, 'data'), exist_ok=True)
        for nombre, contenido in pr.get('datos', []):
            open(os.path.join(d, 'data', nombre), 'w', encoding='utf-8').write(contenido)
        pde = os.path.join(d, e['id'] + '.pde')
        open(pde, 'w', encoding='utf-8').write(pr['sketch'])
        r = subprocess.run(['python3', '-I', os.path.join(here, 'pde2java.py'), pde, os.path.join(d, 'w'), d], capture_output=True, text=True, timeout=300, encoding='utf-8')
        out = '\n'.join(l.rstrip() for l in r.stdout.splitlines() if not l.startswith('Picked up')).strip()
        if pr['salida'] is None:
            print('SALIDA', e['id'], '\n' + out); ok += 1; continue
        if out == pr['salida'].strip():
            ok += 1
        else:
            bad += 1; print('DIFERENTE', e['id'], '\n  esperado:', repr(pr['salida']), '\n  real    :', repr(out))
print('ok', ok, 'mal', bad)
