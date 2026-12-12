# Convierte un sketch .pde (modo activo o estático) a una clase Java que extiende PApplet,
# lo compila con core.jar y lo ejecuta. Uso: python3 -I pde2java.py <sketch.pde> <carpeta_trabajo> [sketchPath]
import re, subprocess, sys, os, shutil

def split_code(src):
    """Trocea en (es_codigo, texto) respetando cadenas, caracteres y comentarios."""
    out, i, n, buf = [], 0, len(src), ''
    while i < n:
        c = src[i]
        if src.startswith('//', i):
            j = src.find('\n', i); j = n if j < 0 else j
            out.append((True, buf)); buf = ''; out.append((False, src[i:j])); i = j; continue
        if src.startswith('/*', i):
            j = src.find('*/', i + 2); j = n if j < 0 else j + 2
            out.append((True, buf)); buf = ''; out.append((False, src[i:j])); i = j; continue
        if c in '"\'':
            j = i + 1
            while j < n and src[j] != c:
                j += 2 if src[j] == '\\' else 1
            out.append((True, buf)); buf = ''; out.append((False, src[i:j + 1])); i = j + 1; continue
        buf += c; i += 1
    out.append((True, buf))
    return out

def convert_code(t):
    t = re.sub(r'(?<![\w.])int\s*\(', 'parseInt(', t)
    t = re.sub(r'(?<![\w.])float\s*\(', 'parseFloat(', t)
    t = re.sub(r'(?<![\w.])boolean\s*\(', 'parseBoolean(', t)
    t = re.sub(r'\bcolor\b(?!\s*\()', 'int', t)
    t = re.sub(r'#([0-9A-Fa-f]{6})\b', lambda m: '0xFF' + m.group(1).upper(), t)
    t = re.sub(r'(?<![\w.])(\d+\.\d*|\.\d+)(?![\w.])', r'\1f', t)
    return t

EVENTS = ['setup', 'draw', 'settings', 'mousePressed', 'mouseClicked', 'mouseReleased', 'mouseDragged',
          'mouseMoved', 'keyPressed', 'keyReleased']

def to_java(src, cls):
    parts = split_code(src)
    code = ''.join(convert_code(t) if is_code else t for is_code, t in parts)
    if not re.search(r'^\s*void\s+(setup|draw)\s*\(', code, re.M):
        # modo estático: todo dentro de setup
        code = 'void setup() {\n' + code + '\n}\n'
    for ev in EVENTS:
        code = re.sub(r'^(\s*)void\s+' + ev + r'\s*\(\s*\)', r'\1public void ' + ev + '()', code, flags=re.M)
    # size() de setup -> settings()
    m = re.search(r'size\s*\(\s*(\d+)\s*,\s*(\d+)\s*\)\s*;', code)
    settings = ''
    if m and 'void settings' not in code:
        settings = '  public void settings() { size(%s, %s); }\n' % (m.group(1), m.group(2))
        code = code[:m.start()] + code[m.end():]
    shims = ''
    if not re.search(r'void\s+circle\s*\(', code):
        shims += '  public void circle(float x, float y, float d) { ellipse(x, y, d, d); }\n'
    if not re.search(r'void\s+square\s*\(', code):
        shims += '  public void square(float x, float y, float s) { rect(x, y, s, s); }\n'
    return ('import processing.core.*;\nimport java.io.*;\nimport java.util.*;\n'
            'public class %s extends PApplet {\n%s%s%s\n'
            '  public static void main(String[] a) { PApplet.main(PApplet.concat(a, new String[] { %s.class.getName() })); }\n}\n'
            % (cls, settings, shims, code, cls))

if __name__ == '__main__':
    pde, work = sys.argv[1], sys.argv[2]
    spath = sys.argv[3] if len(sys.argv) > 3 else work
    os.makedirs(work, exist_ok=True)
    cls = 'S' + re.sub(r'\W', '_', os.path.splitext(os.path.basename(pde))[0])
    java = to_java(open(pde, encoding='utf-8').read(), cls)
    jf = os.path.join(work, cls + '.java')
    open(jf, 'w', encoding='utf-8').write(java)
    core = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vj', 'core.jar')
    r = subprocess.run(['javac', '-nowarn', '-encoding', 'UTF-8', '-cp', core, '-d', work, jf], capture_output=True, text=True)
    if r.returncode:
        print('COMPILE_ERROR'); print(r.stderr[-3000:]); sys.exit(2)
    r = subprocess.run(['xvfb-run', '-a', 'java', '-Dfile.encoding=UTF-8', '-Dsun.stdout.encoding=UTF-8', '-Dstdout.encoding=UTF-8', '-cp', core + ':' + work, cls, '--sketch-path=' + spath],
                       capture_output=True, text=True, timeout=120, encoding='utf-8')
    out = '\n'.join(l for l in r.stdout.splitlines() if not l.startswith('Picked up'))
    print(out)
    err = '\n'.join(l for l in r.stderr.splitlines() if 'JAVA_TOOL_OPTIONS' not in l and l.strip())
    if err:
        print('STDERR:', err[-1500:])
