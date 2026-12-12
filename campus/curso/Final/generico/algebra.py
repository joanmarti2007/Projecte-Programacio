# -*- coding: utf-8 -*-
# Álgebra y Cálculo · examen final. Los resultados numéricos se han comprobado con sympy (ver verificar_algebra.py).
T = [
 dict(id='mat', n='Matrices y sistemas', c='#c9c2e6'), dict(id='ev', n='Espacios vectoriales', c='#a8d4cf'),
 dict(id='al', n='Aplicaciones lineales', c='#9fbbe0'), dict(id='diag', n='Diagonalización', c='#e3c46a'),
 dict(id='tr', n='Transformaciones', c='#f0b37e'), dict(id='cur', n='Curvas', c='#dfa88f'),
 dict(id='sup', n='Superficies', c='#b8cfa0'), dict(id='opt', n='Optimización', c='#e9b8a6'), dict(id='int', n='Integración', c='#b9b5a8'),
]
def box(k, t, h): return f'<div class="box {k}"><b>{t}</b>{h}</div>'

HERO = '''<svg viewBox="0 0 420 320" fill="none" font-family="JetBrains Mono,monospace" font-size="11">
<g stroke="#e6e5e0">''' + ''.join(f'<path d="M{20+i*30} 10V310"/>' for i in range(14)) + ''.join(f'<path d="M10 {20+i*30}H410"/>' for i in range(11)) + '''</g>
<path d="M10 230H410M110 10V310" stroke="#807d72" stroke-width="1.2"/>
<path d="M170 230L260 230L260 170L200 140L170 170Z" fill="#c9c2e6" fill-opacity=".55" stroke="#26251e" stroke-width="2"/>
<path d="M170 230L170 140L230 140L260 200L230 230Z" fill="#f54e00" fill-opacity=".22" stroke="#f54e00" stroke-width="2" stroke-dasharray="6 4"/>
<circle cx="170" cy="230" r="5" fill="#f54e00"/>
<path d="M226 230A56 56 0 0 0 170 174" stroke="#f54e00" stroke-width="1.5" marker-end="url(#ar)"/>
<defs><marker id="ar" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#f54e00"/></marker></defs>
<path d="M30 290C90 40 150 40 210 150S330 300 400 60" stroke="#26251e" stroke-width="2.2"/>
<circle cx="30" cy="290" r="4" fill="#26251e"/><circle cx="400" cy="60" r="4" fill="#26251e"/>
<text x="176" y="252" fill="#f54e00">giro 90° desde un vértice</text>
<text x="292" y="92" fill="#26251e">curva</text>
<rect x="14" y="14" width="200" height="40" rx="8" fill="#fff" stroke="#e6e5e0"/>
<text x="24" y="31" fill="#26251e">T(a,b)·R(θ)·T(−a,−b)</text><text x="24" y="46" fill="#807d72">coordenadas homogéneas</text>
</svg>'''

RES = []
def r(id, t, titulo, html): RES.append(dict(id=id, t=t, titulo=titulo, html=html))

r('r-mat', 'mat', 'Matrices, determinantes y sistemas', r'''
<ul><li>Producto \(AB\) solo si columnas de \(A\) = filas de \(B\). En general \(AB\neq BA\).</li>
<li>\(\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc\). En 3×3: Sarrus o desarrollo por una fila.</li>
<li>\(\det(AB)=\det A\,\det B\), \(\det A^T=\det A\), \(\det(kA)=k^n\det A\) (\(n\) = orden).</li>
<li>\(A^{-1}\) existe \(\iff \det A\neq 0\). En 2×2: \(A^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}\).</li>
<li>Rango = número de filas independientes = pivotes al escalonar.</li></ul>
<h3>Rouché-Frobenius</h3>
<div class="tblw"><table><tr><th>Rangos (n incógnitas)</th><th>Sistema</th></tr>
<tr><td>\(\operatorname{rg}A\neq\operatorname{rg}[A|b]\)</td><td>Incompatible: no hay solución</td></tr>
<tr><td>\(\operatorname{rg}A=\operatorname{rg}[A|b]=n\)</td><td>Compatible determinado: una solución</td></tr>
<tr><td>\(\operatorname{rg}A=\operatorname{rg}[A|b]<n\)</td><td>Compatible indeterminado: \(n-\operatorname{rg}A\) parámetros</td></tr></table></div>
''' + box('warn', 'Lo que más se falla', r'<p>\(\det(3A)\) en 3×3 es \(27\det A\), no \(3\det A\). Y si \(\det A=0\) no hay inversa ni regla de Cramer.</p>'))

r('r-ev', 'ev', 'Espacios vectoriales, bases y coordenadas', r'''
<ul><li><b>Subespacio</b>: contiene el \(\mathbf 0\) y es cerrado por sumas y por escalares. Si no pasa por el origen, no lo es.</li>
<li><b>Combinación lineal</b>: \(\alpha_1v_1+\dots+\alpha_kv_k\). <b>span</b> = todas las combinaciones: en \(\mathbb R^3\), un vector genera una recta y dos independientes un plano, siempre por el origen.</li>
<li><b>Independientes</b>: la única combinación que da \(\mathbf 0\) es la de todos los coeficientes 0. Con \(n\) vectores de \(\mathbb R^n\): independientes \(\iff\) el determinante es \(\neq 0\).</li>
<li><b>Base</b>: independientes y generan el espacio. En \(\mathbb R^n\), cualquier base tiene \(n\) vectores (dimensión).</li>
<li><b>Coordenadas</b> de \(v\) en la base \(B\): los coeficientes \((\alpha_i)\) con \(v=\sum\alpha_i b_i\). <b>Cambio de base</b>: \(v=P\,[v]_B\), donde las columnas de \(P\) son los vectores de \(B\); por tanto \([v]_B=P^{-1}v\).</li></ul>
''' + box('easy', 'En una frase', '<p>El punto no cambia: cambia la receta (las coordenadas) con la que lo describes.</p>'))

r('r-al', 'al', 'Aplicaciones lineales', r'''
<p>\(f\) es lineal si \(f(u+v)=f(u)+f(v)\) y \(f(\lambda u)=\lambda f(u)\). Consecuencia: \(f(\mathbf 0)=\mathbf 0\) (una traslación <b>no</b> es lineal).</p>
<ul><li><b>Matriz asociada</b>: sus columnas son las imágenes de los vectores de la base: \(A=[\,f(e_1)\;f(e_2)\;\cdots]\).</li>
<li><b>Núcleo</b> \(\ker f=\{v: Av=\mathbf 0\}\). <b>Imagen</b> = span de las columnas de \(A\).</li>
<li>\(\dim\ker f+\dim\operatorname{Im}f=\dim\) del espacio de salida, y \(\dim\operatorname{Im}f=\operatorname{rg}A\).</li>
<li>Inyectiva \(\iff \ker f=\{\mathbf 0\}\). Si \(A\) es cuadrada: biyectiva \(\iff\det A\neq0\).</li>
<li><b>Composición</b>: primero \(f\) y después \(g\) es \(g\circ f\), con matriz \(B\,A\). <b>La primera que actúa va a la derecha.</b></li></ul>
''')

r('r-diag', 'diag', 'Valores y vectores propios. Diagonalización', r'''
<p>\(v\neq\mathbf 0\) es vector propio de valor propio \(\lambda\) si \(Av=\lambda v\): la dirección no cambia.</p>
<ol><li>Polinomio característico: \(p(\lambda)=\det(A-\lambda I)=0\). En 2×2: \(\lambda^2-\operatorname{tr}(A)\lambda+\det A=0\).</li>
<li>Para cada \(\lambda\): resolver \((A-\lambda I)v=\mathbf 0\).</li>
<li>Si hay \(n\) vectores propios independientes: \(A=PDP^{-1}\), con los vectores propios en las columnas de \(P\) y los \(\lambda\) en la diagonal de \(D\), <b>en el mismo orden</b>.</li></ol>
<ul><li>\(n\) valores propios distintos \(\Rightarrow\) diagonalizable.</li>
<li>\(\operatorname{tr}A=\sum\lambda_i\), \(\det A=\prod\lambda_i\). Sirve para comprobar.</li>
<li>Un giro del plano (\(\theta\neq0,\pi\)) no tiene valores propios reales. Una simetría tiene \(\lambda=1\) (el eje) y \(\lambda=-1\) (la dirección perpendicular).</li>
<li>\(A^k=PD^kP^{-1}\): la potencia de una diagonal es elevar cada número.</li></ul>
''')

r('r-tr', 'tr', 'Transformaciones ortogonales y coordenadas homogéneas', r'''
<p><b>Ortogonal</b>: \(A^TA=I\), conserva distancias y ángulos, \(\det A=\pm1\).</p>
<div class="tblw"><table><tr><th></th><th>Matriz</th><th>det</th><th>Qué queda fijo</th></tr>
<tr><td>Giro \(\theta\) (antihorario)</td><td>\(\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}\)</td><td>+1</td><td>solo el origen</td></tr>
<tr><td>Simetría respecto a la recta de ángulo \(\alpha\)</td><td>\(\begin{pmatrix}\cos2\alpha&\sin2\alpha\\\sin2\alpha&-\cos2\alpha\end{pmatrix}\)</td><td>−1</td><td>la recta (el espejo)</td></tr>
<tr><td>Escala \(k_x,k_y\)</td><td>\(\begin{pmatrix}k_x&0\\0&k_y\end{pmatrix}\)</td><td>\(k_xk_y\)</td><td>(no es ortogonal)</td></tr></table></div>
<p>En \(\mathbb R^3\): giro alrededor de un eje (det +1, el eje fijo), simetría respecto a un plano (det −1, el plano fijo) y rotosimetría (giro + simetría, det −1, solo el origen fijo).</p>
<h3>Coordenadas homogéneas</h3>
<p>\((x,y)\to(x,y,1)\). La traslación pasa a ser una matriz: \(T(a,b)=\begin{pmatrix}1&0&a\\0&1&b\\0&0&1\end{pmatrix}\).</p>
<p>Transformar respecto a un punto \(P=(a,b)\): \(\;M=T(a,b)\cdot R\cdot T(-a,-b)\). Se lee de derecha a izquierda: llevar \(P\) al origen, girar, devolver.</p>
''' + box('warn', 'Comprobación rápida', r'<p>El punto respecto al que giras o escalas tiene que quedar fijo: \(MP=P\).</p>') + '<p class="small muted">Es exactamente lo que pide el Proyecto 1 (giro desde un vértice, simetría respecto a y = ax, escala y composición).</p>')

r('r-cur', 'cur', 'Curvas, cónicas e interpolación', r'''
<ul><li><b>Explícita</b> \(y=f(x)\); <b>paramétrica</b> \(\mathbf r(t)=(x(t),y(t))\). Vector tangente \(\mathbf r'(t)=(x'(t),y'(t))\); recta tangente en \(t_0\): \(\mathbf r(t_0)+\lambda\,\mathbf r'(t_0)\).</li>
<li>Tangente horizontal: \(y'(t)=0\) (con \(x'(t)\neq0\)); vertical: \(x'(t)=0\).</li>
<li>Cónicas: circunferencia \((x-a)^2+(y-b)^2=r^2\), elipse \(\frac{x^2}{a^2}+\frac{y^2}{b^2}=1\) (\((a\cos t,b\sin t)\)), parábola \(y=ax^2+bx+c\), hipérbola \(\frac{x^2}{a^2}-\frac{y^2}{b^2}=1\).</li></ul>
<h3>Interpolación</h3>
<div class="tblw"><table><tr><th></th><th>Pasa por</th><th>Cuidado</th></tr>
<tr><td><b>Lagrange</b> (un polinomio de grado \(n-1\) para \(n\) puntos)</td><td>todos los puntos</td><td>oscila en los extremos con muchos puntos (Runge)</td></tr>
<tr><td><b>Spline</b> cúbico (trozos)</td><td>todos los puntos</td><td>suave: continuas \(f, f', f''\) en las uniones</td></tr>
<tr><td><b>Bézier</b> grado \(n\)</td><td>solo el primero y el último</td><td>los intermedios «tiran»; tangente inicial \(\propto P_1-P_0\)</td></tr></table></div>
<p>Bézier cuadrática: \(B(t)=(1-t)^2P_0+2t(1-t)P_1+t^2P_2\), \(t\in[0,1]\). Cúbica: \((1-t)^3P_0+3t(1-t)^2P_1+3t^2(1-t)P_2+t^3P_3\).</p>
''')

r('r-sup', 'sup', 'Funciones de dos variables y superficies', r'''
<ul><li><b>Curvas de nivel</b>: \(f(x,y)=k\). Juntas = pendiente fuerte.</li>
<li><b>Derivadas parciales</b> \(f_x,f_y\): derivar respecto a una variable con la otra constante.</li>
<li><b>Gradiente</b> \(\nabla f=(f_x,f_y)\): dirección de máxima subida, perpendicular a la curva de nivel. Derivada direccional: \(D_uf=\nabla f\cdot u\) con \(|u|=1\).</li>
<li><b>Plano tangente</b> en \((a,b)\): \(z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b)\).</li></ul>
<h3>Puntos críticos (\(\nabla f=\mathbf 0\)) y hessiana</h3>
<p>\(H=\begin{pmatrix}f_{xx}&f_{xy}\\f_{xy}&f_{yy}\end{pmatrix}\), \(\;D=\det H\).</p>
<div class="tblw"><table><tr><th>\(D\)</th><th>\(f_{xx}\)</th><th>Punto</th></tr>
<tr><td>> 0</td><td>> 0</td><td>mínimo</td></tr><tr><td>> 0</td><td>< 0</td><td>máximo</td></tr><tr><td>< 0</td><td></td><td>punto de silla</td></tr><tr><td>= 0</td><td></td><td>no se puede decidir así</td></tr></table></div>
''')

r('r-opt', 'opt', 'Optimización', r'''
<p><b>Sin restricciones</b>: puntos críticos y hessiana (tema anterior). En una variable: \(f'(x)=0\) y signo de \(f''\).</p>
<p><b>Con una restricción</b> \(g(x,y)=c\):</p>
<ol><li>Despejar una variable de la restricción y sustituir (queda una variable), o</li>
<li>Multiplicadores de Lagrange: \(\nabla f=\lambda\nabla g\) junto con \(g=c\).</li></ol>
<p>Pasos de un problema de diseño: variables y dibujo → función a optimizar → restricción → derivar e igualar a 0 → comprobar que es máximo o mínimo → responder con unidades.</p>
''' + box('easy', 'Resultado clásico', r'<p>La lata cilíndrica de volumen fijo que gasta menos chapa tiene \(h=2r\): altura igual al diámetro.</p>'))

r('r-int', 'int', 'Integración', r'''
<ul><li>Regla de Barrow: \(\int_a^b f(x)\,dx=F(b)-F(a)\).</li>
<li><b>Área entre curvas</b>: \(\int_a^b\big(f_{\text{arriba}}-f_{\text{abajo}}\big)dx\), con \(a,b\) los cortes.</li>
<li><b>Integral doble</b> sobre un rectángulo: integrar primero una variable (la otra constante) y después la otra. \(\iint_R 1\,dA\) = área; \(\iint_R f\,dA\) = volumen bajo la superficie.</li>
<li>Volumen de revolución (disco) alrededor del eje \(x\): \(\pi\int_a^b f(x)^2dx\).</li></ul>
<h3>Integración numérica (\(h=\frac{b-a}{n}\))</h3>
<ul><li><b>Trapecios</b>: \(\frac h2\,[f_0+2f_1+\dots+2f_{n-1}+f_n]\).</li>
<li><b>Simpson</b> (\(n\) par): \(\frac h3\,[f_0+4f_1+2f_2+4f_3+\dots+4f_{n-1}+f_n]\). Exacto para polinomios de grado ≤ 3.</li></ul>
''')

F = []
def f(t, titulo, html, nota=''): F.append(dict(t=t, titulo=titulo, html=html, nota=nota))
f('mat', 'Inversa 2×2', r'\[\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}\]', r'Solo si \(ad-bc\neq0\).')
f('mat', 'Determinante', r'\[\det(AB)=\det A\det B\qquad\det(kA)=k^n\det A\]', r'Una fila de ceros o dos filas proporcionales: det = 0.')
f('mat', 'Rouché-Frobenius', r'\[\operatorname{rg}A=\operatorname{rg}[A|b]=n\Rightarrow\text{SCD}\]', r'Menor que n: SCI con n − rg parámetros. Distintos: SI.')
f('ev', 'Independencia en ℝⁿ', r'\[\det[v_1\,\cdots\,v_n]\neq0\iff\text{base}\]', r'Si det = 0, alguno es combinación de los otros.')
f('ev', 'Cambio de base', r'\[v=P\,[v]_B\qquad[v]_B=P^{-1}v\]', r'Columnas de P = vectores de B.')
f('al', 'Matriz de f', r'\[A=\big[\,f(e_1)\;\;f(e_2)\;\;f(e_3)\,\big]\]', r'Las imágenes van en columnas.')
f('al', 'Dimensiones', r'\[\dim\ker f+\operatorname{rg}A=n\]', r'Primera transformación a la derecha: \(g\circ f\to BA\).')
f('diag', 'Valores propios', r'\[\det(A-\lambda I)=0\qquad\lambda^2-\operatorname{tr}A\,\lambda+\det A=0\]', r'\(\sum\lambda=\operatorname{tr}A\), \(\prod\lambda=\det A\).')
f('diag', 'Diagonalizar', r'\[A=PDP^{-1}\qquad A^k=PD^kP^{-1}\]', r'Mismo orden en P y en D.')
f('tr', 'Giro', r'\[R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}\]', r'Antihorario. det = +1.')
f('tr', 'Simetría (recta de ángulo α)', r'\[S_\alpha=\begin{pmatrix}\cos2\alpha&\sin2\alpha\\\sin2\alpha&-\cos2\alpha\end{pmatrix}\]', r'Para y = ax: \(\alpha=\arctan a\). det = −1.')
f('tr', 'Respecto a un punto P = (a, b)', r'\[M=T(a,b)\,R\,T(-a,-b)\]', r'Homogéneas: \(T(a,b)\) lleva a, b en la tercera columna.')
f('cur', 'Tangente', r'\[\mathbf r(t_0)+\lambda\,\mathbf r^{\prime}(t_0)\]', r'Horizontal: \(y^{\prime}(t)=0\).')
f('cur', 'Bézier cuadrática', r'\[B(t)=(1-t)^2P_0+2t(1-t)P_1+t^2P_2\]', r'B(0) = P₀, B(1) = P₂, \(B^{\prime}(0)=2(P_1-P_0)\).')
f('sup', 'Gradiente y plano tangente', r'\[\nabla f=(f_x,f_y)\qquad z=f_0+f_x\,\Delta x+f_y\,\Delta y\]', r'Máxima subida en la dirección de ∇f.')
f('sup', 'Hessiana', r'\[D=f_{xx}f_{yy}-f_{xy}^2\]', r'D > 0: extremo (signo de fₓₓ). D < 0: silla.')
f('opt', 'Lagrange', r'\[\nabla f=\lambda\nabla g,\quad g(x,y)=c\]', r'O despejar y sustituir.')
f('int', 'Área entre curvas', r'\[\int_a^b(f-g)\,dx\]', r'a y b: puntos de corte; f la de arriba.')
f('int', 'Simpson y trapecios', r'\[S=\tfrac h3[f_0+4f_1+2f_2+\dots+f_n]\]', r'Trapecios: \(\frac h2[f_0+2f_1+\dots+f_n]\).')

P = []
def p(id, t, titulo, enun, pasos, res): P.append(dict(id=id, t=t, titulo=titulo, enunciado=enun, pasos=pasos, resultado=res))
p('p1', 'mat', 'Clasificar y resolver un sistema', r'<p>Clasifica y resuelve: \(x+y+z=6,\;x-y+2z=5,\;2x+3z=11\).</p>',
  [r'\(A=\begin{pmatrix}1&1&1\\1&-1&2\\2&0&3\end{pmatrix}\). La fila 3 es la suma de las dos primeras (también en \(b\): 6 + 5 = 11).',
   r'\(\operatorname{rg}A=\operatorname{rg}[A|b]=2<3\): compatible indeterminado con 1 parámetro.',
   r'Tomamos \(z=\lambda\). De la 3.ª: \(x=\frac{11-3\lambda}{2}\). De la 1.ª: \(y=6-x-\lambda=\frac{1+\lambda}{2}\).'],
  r'\((x,y,z)=\left(\frac{11-3\lambda}{2},\frac{1+\lambda}{2},\lambda\right)\). Comprobación con \(\lambda=1\): (4, 1, 1) cumple las tres.')
p('p2', 'mat', 'Inversa y determinante de kA', r'<p>a) Calcula la inversa de \(A=\begin{pmatrix}2&1\\5&3\end{pmatrix}\). b) Si \(B\) es 3×3 con \(\det B=2\), ¿cuánto vale \(\det(3B)\)?</p>',
  [r'\(\det A=2\cdot3-1\cdot5=1\neq0\): tiene inversa.', r'\(A^{-1}=\frac11\begin{pmatrix}3&-1\\-5&2\end{pmatrix}\). Comprueba que \(AA^{-1}=I\).', r'\(\det(3B)=3^3\det B=27\cdot2\).'],
  r'a) \(A^{-1}=\begin{pmatrix}3&-1\\-5&2\end{pmatrix}\). b) \(\det(3B)=54\).')
p('p3', 'ev', 'Independencia y base', r'<p>¿Son base de \(\mathbb R^3\) los vectores \((1,2,1),(0,1,1),(2,3,1)\)? Si no, escribe uno como combinación de los otros.</p>',
  [r'Determinante con los vectores en columnas: \(\begin{vmatrix}1&0&2\\2&1&3\\1&1&1\end{vmatrix}=0\).', r'Determinante 0: son dependientes (rango 2) y no forman base.', r'Buscamos \(\alpha(1,2,1)+\beta(0,1,1)=(2,3,1)\): de la 1.ª coordenada \(\alpha=2\), de la 2.ª \(\beta=-1\); la 3.ª cumple \(2-1=1\).'],
  r'No son base: \((2,3,1)=2(1,2,1)-(0,1,1)\). Generan un plano por el origen.')
p('p4', 'al', 'Núcleo e imagen', r'<p>Sea \(f(x,y,z)=(x+2y,\;y+z,\;x+3y+z)\). Halla su matriz, el núcleo y la imagen.</p>',
  [r'Imágenes de la base canónica en columnas: \(A=\begin{pmatrix}1&2&0\\0&1&1\\1&3&1\end{pmatrix}\).',
   r'\(\det A=0\) y \(\operatorname{rg}A=2\). Núcleo: \(Av=0\Rightarrow y=-z,\;x=-2y=2z\). Con \(z=1\): \((2,-1,1)\).',
   r'\(\dim\ker f=3-2=1\). La imagen la generan dos columnas independientes: \((1,0,1)\) y \((2,1,3)\).'],
  r'\(\ker f=\operatorname{span}\{(2,-1,1)\}\) (recta), \(\operatorname{Im}f=\operatorname{span}\{(1,0,1),(2,1,3)\}\) (plano). No es inyectiva.')
p('p5', 'diag', 'Diagonalizar una matriz 2×2', r'<p>Diagonaliza \(A=\begin{pmatrix}4&1\\2&3\end{pmatrix}\).</p>',
  [r'\(\operatorname{tr}A=7\), \(\det A=10\): \(\lambda^2-7\lambda+10=0\Rightarrow\lambda=5,\;\lambda=2\).',
   r'\(\lambda=5\): \((A-5I)v=0\Rightarrow -x+y=0\Rightarrow v_1=(1,1)\).', r'\(\lambda=2\): \(2x+y=0\Rightarrow v_2=(1,-2)\).',
   r'Comprobación: \(5+2=7=\operatorname{tr}A\) y \(5\cdot2=10=\det A\).'],
  r'\(P=\begin{pmatrix}1&1\\1&-2\end{pmatrix}\), \(D=\begin{pmatrix}5&0\\0&2\end{pmatrix}\), \(A=PDP^{-1}\).')
p('p6', 'tr', 'Giro de 90° desde un vértice', r'<p>Gira 90° en sentido antihorario el triángulo \(A=(2,1),B=(4,1),C=(3,3)\) alrededor del vértice \(A\).</p>',
  [r'\(M=T(2,1)\,R_{90°}\,T(-2,-1)\), con \(R_{90°}=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix}\).',
   r'Multiplicando: \(M=\begin{pmatrix}0&-1&3\\1&0&-1\\0&0&1\end{pmatrix}\).',
   r'\(M(2,1,1)^T=(2,1,1)\): A queda fija. \(M(4,1,1)^T=(2,3,1)\), \(M(3,3,1)^T=(0,2,1)\).'],
  r'\(A^{\prime}=(2,1),\;B^{\prime}=(2,3),\;C^{\prime}=(0,2)\).')
p('p7', 'tr', 'Simetría respecto a una recta', r'<p>Halla la matriz de la simetría respecto a la recta \(y=\sqrt3\,x\) y la imagen de \((2,0)\). Comprueba que es ortogonal.</p>',
  [r'La recta forma \(\alpha=60°\) con el eje x, así que \(2\alpha=120°\).', r'\(S=\begin{pmatrix}\cos120°&\sin120°\\\sin120°&-\cos120°\end{pmatrix}=\begin{pmatrix}-\frac12&\frac{\sqrt3}2\\\frac{\sqrt3}2&\frac12\end{pmatrix}\).',
   r'\(\det S=-\frac14-\frac34=-1\) y las columnas son unitarias y perpendiculares: ortogonal (simetría). Un punto del espejo, \((1,\sqrt3)\), queda fijo.'],
  r'\(S(2,0)=(-1,\sqrt3)\).')
p('p8', 'cur', 'Tangente a una curva paramétrica', r'<p>Para \(\mathbf r(t)=(t^2,\;t^3-3t)\): recta tangente en \(t=2\) y puntos de tangente horizontal.</p>',
  [r'\(\mathbf r(2)=(4,2)\) y \(\mathbf r\,^{\prime}(t)=(2t,\;3t^2-3)\Rightarrow\mathbf r\,^{\prime}(2)=(4,9)\).', r'Recta: \((x,y)=(4,2)+\lambda(4,9)\).', r'Horizontal: \(3t^2-3=0\Rightarrow t=\pm1\) (ahí \(x^{\prime}=\pm2\neq0\)).'],
  r'Tangente \((4,2)+\lambda(4,9)\). Tangente horizontal en \(\mathbf r(1)=(1,-2)\) y \(\mathbf r(-1)=(1,2)\).')
p('p9', 'cur', 'Lagrange y Bézier', r'<p>a) Polinomio de Lagrange por \((0,1),(1,3),(2,2)\) y su valor en \(x=1{,}5\). b) Bézier cuadrática con \(P_0=(0,0),P_1=(2,4),P_2=(4,0)\): calcula \(B(0{,}5)\).</p>',
  [r'a) \(L(x)=1\frac{(x-1)(x-2)}{2}+3\frac{x(x-2)}{-1}+2\frac{x(x-1)}{2}\).', r'Simplificando: \(L(x)=-\frac32x^2+\frac72x+1\). \(L(1{,}5)=\frac{23}{8}\).',
   r'b) \(B(0{,}5)=0{,}25P_0+0{,}5P_1+0{,}25P_2=(0,0)+(1,2)+(1,0)\).'],
  r'a) \(L(x)=-\frac32x^2+\frac72x+1\), \(L(1{,}5)=2{,}875\). b) \(B(0{,}5)=(2,2)\): la curva no llega a \(P_1\).')
p('p10', 'sup', 'Puntos críticos', r'<p>Clasifica los puntos críticos de \(f(x,y)=x^3-3x+y^2\) y calcula \(\nabla f(2,1)\).</p>',
  [r'\(f_x=3x^2-3=0\Rightarrow x=\pm1\); \(f_y=2y=0\Rightarrow y=0\). Críticos: \((1,0)\) y \((-1,0)\).', r'\(H=\begin{pmatrix}6x&0\\0&2\end{pmatrix}\), \(D=12x\).',
   r'\((1,0)\): \(D=12>0\), \(f_{xx}=6>0\) → mínimo (\(f=-2\)). \((-1,0)\): \(D=-12<0\) → silla.', r'\(\nabla f(2,1)=(3\cdot4-3,\;2)\).'],
  r'Mínimo en \((1,0)\), silla en \((-1,0)\). \(\nabla f(2,1)=(9,2)\).')
p('p11', 'opt', 'Caja de volumen máximo', r'<p>De una chapa cuadrada de 12 cm de lado se cortan cuatro cuadrados de lado \(x\) en las esquinas y se doblan para hacer una caja sin tapa. ¿Qué \(x\) da el volumen máximo?</p>',
  [r'\(V(x)=(12-2x)^2x\), con \(0<x<6\).', r'\(V^{\prime}(x)=(12-2x)(12-6x)=0\Rightarrow x=2\) o \(x=6\) (fuera del dominio útil).', r'\(V^{\prime\prime}(x)=24x-96\) y \(V^{\prime\prime}(2)=-48<0\): es un máximo.'],
  r'\(x=2\) cm, \(V=8\cdot8\cdot2=128\ \text{cm}^3\).')
p('p12', 'opt', 'Optimización con restricción', r'<p>Maximiza \(f(x,y)=xy\) con \(x+2y=8\).</p>',
  [r'Lagrange: \(\nabla f=(y,x)\), \(\nabla g=(1,2)\). \(y=\lambda,\;x=2\lambda\).', r'En la restricción: \(2\lambda+2\lambda=8\Rightarrow\lambda=2\).', r'O sustituyendo \(x=8-2y\): \(f=8y-2y^2\), \(f^{\prime}=8-4y=0\Rightarrow y=2\).'],
  r'\(x=4,\;y=2\), \(f_{\max}=8\).')
p('p13', 'int', 'Área entre curvas e integral doble', r'<p>a) Área entre \(y=x^2\) e \(y=2x\). b) \(\iint_R(x+y)\,dA\) con \(R=[0,1]\times[0,2]\).</p>',
  [r'a) Cortes: \(x^2=2x\Rightarrow x=0,2\). Entre ellos \(2x\ge x^2\).', r'\(\int_0^2(2x-x^2)dx=\big[x^2-\frac{x^3}3\big]_0^2=4-\frac83\).', r'b) \(\int_0^1\!\int_0^2(x+y)\,dy\,dx=\int_0^1(2x+2)\,dx=[x^2+2x]_0^1\).'],
  r'a) \(\frac43\). b) 3.')
p('p14', 'int', 'Trapecios contra Simpson', r'<p>Aproxima \(\int_0^2x^3dx\) con \(n=2\) por trapecios y por Simpson y compáralo con el valor exacto.</p>',
  [r'\(h=1\); \(f_0=0,\;f_1=1,\;f_2=8\).', r'Trapecios: \(\frac12(0+2\cdot1+8)=5\).', r'Simpson: \(\frac13(0+4\cdot1+8)=4\). Exacto: \(\frac{2^4}{4}=4\).'],
  r'Trapecios 5 (error 1), Simpson 4 (exacto: Simpson integra sin error los polinomios de grado ≤ 3).')

Q = []
def q(id, t, pregunta, o, a, e): Q.append(dict(id=id, t=t, q=pregunta, o=o, a=a, e=e))
q('m1', 'mat', r'Si \(A\) es 3×3 y \(\det A=4\), ¿cuánto vale \(\det(2A)\)?', ['32', '8', '16', '4'], 0, r'\(\det(kA)=k^n\det A=2^3\cdot4=32\).')
q('m2', 'mat', r'Un sistema de 3 incógnitas con \(\operatorname{rg}A=2\) y \(\operatorname{rg}[A|b]=3\) es…', ['Incompatible', 'Compatible determinado', 'Compatible indeterminado', 'Depende de b'], 0, 'Los rangos son distintos: no hay solución.')
q('m3', 'mat', r'¿Cuándo tiene inversa una matriz cuadrada?', [r'Cuando \(\det A\neq0\)', r'Cuando \(\det A=0\)', 'Siempre', 'Cuando es simétrica'], 0, 'La inversa existe si y solo si el determinante no es cero.')
q('m4', 'mat', r'\(\operatorname{rg}A=\operatorname{rg}[A|b]=2\) con 4 incógnitas. ¿Cuántos parámetros tiene la solución?', ['2', '1', '4', '0'], 0, r'\(n-\operatorname{rg}=4-2=2\).')
q('m5', 'mat', r'¿Qué es cierto en general?', [r'\(\det(AB)=\det A\det B\)', r'\(AB=BA\)', r'\(\det(A+B)=\det A+\det B\)', r'\((AB)^T=A^TB^T\)'], 0, r'El producto no conmuta, el determinante no es lineal y \((AB)^T=B^TA^T\).')
q('e1', 'ev', r'¿Cuál de estos es un subespacio de \(\mathbb R^3\)?', [r'\(x+y+z=0\)', r'\(x=1\)', r'\(x^2+y^2=1\)', r'\(z\ge0\)'], 0, 'Es un plano que pasa por el origen y es cerrado por sumas y escalares. Los otros no contienen el 0 o no son cerrados.')
q('e2', 'ev', r'Tres vectores de \(\mathbb R^3\) con determinante 0…', ['Son dependientes y no forman base', 'Son una base', 'Son ortogonales', 'Generan todo ℝ³'], 0, 'Determinante cero: uno es combinación de los otros; como mucho generan un plano.')
q('e3', 'ev', r'\(\operatorname{span}\{(1,0,1),(0,1,1)\}\) es…', [r'El plano \(z=x+y\)', 'Una recta', r'Todo \(\mathbb R^3\)', r'El plano \(z=0\)'], 0, r'\(\alpha(1,0,1)+\beta(0,1,1)=(\alpha,\beta,\alpha+\beta)\).')
q('e4', 'ev', '¿Cuántos vectores tiene cualquier base de ℝ⁴?', ['4', '3', 'Depende', 'Infinitos'], 0, 'La dimensión es el número de vectores de cualquier base.')
q('e5', 'ev', r'Las columnas de \(P\) son los vectores de la base \(B\). Las coordenadas de \(v\) en \(B\) son…', [r'\(P^{-1}v\)', r'\(Pv\)', r'\(P^Tv\)', r'\(v\)'], 0, r'\(v=P[v]_B\Rightarrow[v]_B=P^{-1}v\).')
q('a1', 'al', '¿Cuál NO es una aplicación lineal del plano?', ['La traslación (x, y) → (x + 1, y)', 'El giro de 30°', 'La simetría respecto al eje x', 'La escala ×2'], 0, r'Una aplicación lineal deja fijo el 0; la traslación lo mueve. Por eso se usan coordenadas homogéneas.')
q('a2', 'al', 'Las columnas de la matriz de f son…', ['Las imágenes de los vectores de la base', 'Las preimágenes', 'Los vectores propios', 'Las filas de la traspuesta'], 0, r'\(A=[f(e_1)\;f(e_2)\;\dots]\).')
q('a3', 'al', r'Primero aplicas \(f\) (matriz \(A\)) y después \(g\) (matriz \(B\)). La matriz total es…', [r'\(BA\)', r'\(AB\)', r'\(A+B\)', r'\(A^{-1}B\)'], 0, 'La primera que actúa se escribe a la derecha.')
q('a4', 'al', r'\(f:\mathbb R^3\to\mathbb R^3\) tiene \(\operatorname{rg}A=2\). ¿Dimensión del núcleo?', ['1', '2', '0', '3'], 0, r'\(\dim\ker=3-2=1\).')
q('a5', 'al', 'Una aplicación es inyectiva si y solo si…', ['Su núcleo es solo el 0', 'Su imagen es todo el espacio', 'Es simétrica', 'Tiene valores propios reales'], 0, 'Si dos vectores distintos van al mismo sitio, su diferencia está en el núcleo.')
q('d1', 'diag', r'Valores propios de \(\begin{pmatrix}4&1\\2&3\end{pmatrix}\):', ['5 y 2', '4 y 3', '7 y 10', '1 y 6'], 0, r'\(\lambda^2-7\lambda+10=0\). Comprobación: suma 7 = traza, producto 10 = det.')
q('d2', 'diag', 'Un giro de 45° en el plano…', ['No tiene valores propios reales', 'Tiene λ = 1 doble', 'Tiene λ = 1 y λ = −1', 'Es diagonal'], 0, 'Todas las direcciones se tuercen: ninguna recta queda fija.')
q('d3', 'diag', 'Valores propios de una simetría del plano respecto a una recta:', ['1 y −1', '1 y 1', '−1 y −1', '0 y 1'], 0, 'El espejo queda fijo (λ = 1) y la perpendicular se invierte (λ = −1).')
q('d4', 'diag', r'Si \(A=PDP^{-1}\), entonces \(A^5\) es…', [r'\(PD^5P^{-1}\)', r'\(P^5D^5P^{-5}\)', r'\(5PDP^{-1}\)', r'\(D^5\)'], 0, r'Los \(P^{-1}P\) del medio se anulan.')
q('d5', 'diag', 'Una matriz 3×3 con tres valores propios distintos…', ['Siempre es diagonalizable', 'Nunca es diagonalizable', 'Tiene determinante 0', 'Es ortogonal'], 0, 'Valores propios distintos dan vectores propios independientes.')
q('t1', 'tr', 'El determinante de una simetría del plano es…', ['−1', '1', '0', '2'], 0, 'Invierte la orientación (la mano derecha pasa a izquierda).')
q('t2', 'tr', 'Para girar respecto a P = (a, b) en homogéneas:', ['T(a,b) · R · T(−a,−b)', 'R · T(a,b)', 'T(−a,−b) · R · T(a,b)', 'T(a,b) + R'], 0, 'Se lee de derecha a izquierda: llevar P al origen, girar y devolver.')
q('t3', 'tr', r'La matriz \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\) es…', ['La simetría respecto a y = x', 'Un giro de 90°', 'La simetría respecto al eje x', 'Una escala'], 0, r'Intercambia x e y; det = −1. Es \(S_\alpha\) con \(\alpha=45°\).')
q('t4', 'tr', 'En ℝ³, una transformación ortogonal con det = −1 que solo deja fijo el origen es…', ['Una rotosimetría', 'Un giro alrededor de un eje', 'Una simetría respecto a un plano', 'La identidad'], 0, 'La simetría respecto a un plano deja fijo todo el plano; el giro, el eje.')
q('t5', 'tr', 'En coordenadas homogéneas, la traslación de vector (3, −2) lleva 3 y −2…', ['En la tercera columna', 'En la diagonal', 'En la tercera fila', 'No se puede escribir como matriz'], 0, r'\(T=\begin{pmatrix}1&0&3\\0&1&-2\\0&0&1\end{pmatrix}\).')
q('t6', 'tr', 'Una matriz ortogonal cumple…', [r'\(A^TA=I\)', r'\(A^2=I\)', r'\(\det A=0\)', r'\(A=A^T\) siempre'], 0, r'Sus columnas son unitarias y perpendiculares, así que \(A^{-1}=A^T\).')
q('c1', 'cur', 'Una curva de Bézier pasa por…', ['El primer y el último punto de control', 'Todos los puntos de control', 'Ningún punto de control', 'Solo los intermedios'], 0, 'Los intermedios tiran de la curva pero no los toca.')
q('c2', 'cur', 'Con muchos puntos, el polinomio de Lagrange…', ['Puede oscilar mucho en los extremos', 'Siempre es una recta', 'No pasa por los puntos', 'Es igual que un spline'], 0, 'Es el fenómeno de Runge: por eso se usan splines.')
q('c3', 'cur', r'Para \(\mathbf r(t)=(t^2,t^3-3t)\), el vector tangente en \(t=2\) es…', ['(4, 9)', '(4, 2)', '(2, 9)', '(4, 5)'], 0, r'\(\mathbf r\,^{\prime}(t)=(2t,3t^2-3)\).')
q('c4', 'cur', r'\((a\cos t,\;b\sin t)\) con \(a\neq b\) es…', ['Una elipse', 'Una circunferencia', 'Una hipérbola', 'Una parábola'], 0, r'Cumple \(\frac{x^2}{a^2}+\frac{y^2}{b^2}=1\).')
q('c5', 'cur', 'Un spline cúbico…', ['Pasa por todos los puntos y es suave en las uniones', 'Solo pasa por el primero y el último', 'Es un único polinomio de grado alto', 'Tiene esquinas en los puntos'], 0, 'Son trozos de cúbica con f, f′ y f″ continuas.')
q('s1', 'sup', 'El gradiente apunta…', ['Hacia donde la función sube más deprisa', 'A lo largo de la curva de nivel', 'Hacia donde baja más deprisa', 'Siempre hacia el origen'], 0, 'Y es perpendicular a la curva de nivel.')
q('s2', 'sup', r'En un punto crítico, \(D=f_{xx}f_{yy}-f_{xy}^2<0\). Es…', ['Un punto de silla', 'Un máximo', 'Un mínimo', 'No se sabe'], 0, 'D negativo: sube en una dirección y baja en otra.')
q('s3', 'sup', r'\(D>0\) y \(f_{xx}<0\):', ['Máximo', 'Mínimo', 'Silla', 'No se sabe'], 0, 'Curvatura hacia abajo en todas las direcciones.')
q('s4', 'sup', r'\(f(x,y)=x^2y\). ¿\(f_x\)?', ['2xy', 'x²', '2x', '2xy + x²'], 0, 'y se trata como constante.')
q('s5', 'sup', 'Curvas de nivel muy juntas indican…', ['Mucha pendiente', 'Poca pendiente', 'Un mínimo', 'Que la función no es continua'], 0, 'La altura cambia mucho en poca distancia.')
q('o1', 'opt', 'La lata cilíndrica de volumen fijo con menos superficie cumple…', ['h = 2r', 'h = r', 'h = r/2', 'h = 4r'], 0, 'Altura igual al diámetro.')
q('o2', 'opt', 'Multiplicadores de Lagrange para max f con g = c:', ['∇f = λ∇g y g = c', '∇f = 0', '∇g = 0', 'f = λg'], 0, 'En el óptimo los gradientes son paralelos.')
q('o3', 'opt', r'Máximo de \(xy\) con \(x+2y=8\):', ['8 (x = 4, y = 2)', '16', '4', '12'], 0, r'\(f=y(8-2y)\), \(f^{\prime}=8-4y=0\).')
q('i1', 'int', r'\(\int_0^2(2x-x^2)\,dx\) =', ['4/3', '8/3', '4', '2/3'], 0, r'\([x^2-x^3/3]_0^2=4-8/3\).')
q('i2', 'int', 'Simpson es exacto para…', ['Polinomios de grado ≤ 3', 'Cualquier función', 'Solo rectas', 'Solo parábolas de grado 2'], 0, 'Aunque usa parábolas, los errores del grado 3 se compensan.')
q('i3', 'int', r'\(\int_0^1\int_0^2(x+y)\,dy\,dx\) =', ['3', '2', '4', '1,5'], 0, r'Interior: \(2x+2\); exterior: \([x^2+2x]_0^1=3\).')
q('i4', 'int', 'Para el área entre dos curvas hay que…', ['Restar la de abajo a la de arriba entre los cortes', 'Sumar las dos integrales', 'Integrar el producto', 'Integrar de 0 a 1 siempre'], 0, 'Si se cruzan dentro del intervalo, se parte en trozos.')

def crit(*c): return [list(x) for x in c]
SIM = [
 dict(id='a1', titulo='Simulacro de final 1', min=120, ej=[
  dict(titulo='Sistemas y matrices', puntos=2, enunciado=r'<p>Sea \(A=\begin{pmatrix}1&2&1\\0&1&k\\1&3&2\end{pmatrix}\). a) ¿Para qué valores de \(k\) es invertible? b) Para \(k=1\), clasifica el sistema \(A\mathbf x=(1,1,2)^T\).</p>',
       solucion=r'<p>a) \(\det A=1(2-3k)-2(0-k)+1(0-1)=1-k\). Invertible si \(k\neq1\).</p><p>b) Con \(k=1\): la fila 3 = fila 1 + fila 2 y también \(2=1+1\) en \(b\). \(\operatorname{rg}A=\operatorname{rg}[A|b]=2<3\): compatible indeterminado con 1 parámetro.</p>',
       criterios=crit(('a) Determinante bien calculado (1 − k)', 0.75), ('a) Conclusión k ≠ 1', 0.25), ('b) Rangos de A y de [A|b]', 0.75), ('b) Clasificación con Rouché', 0.25))),
  dict(titulo='Diagonalización', puntos=2, enunciado=r'<p>Diagonaliza \(A=\begin{pmatrix}3&2\\1&2\end{pmatrix}\) y calcula \(A^{10}\) indicando la expresión (sin hacer las cuentas finales).</p>',
       solucion=r'<p>\(\operatorname{tr}=5,\det=4\): \(\lambda^2-5\lambda+4=0\Rightarrow\lambda=4,1\). \(\lambda=4\): \(-x+2y=0\Rightarrow(2,1)\). \(\lambda=1\): \(2x+2y=0\Rightarrow(1,-1)\).</p><p>\(P=\begin{pmatrix}2&1\\1&-1\end{pmatrix}\), \(D=\operatorname{diag}(4,1)\), \(A^{10}=P\begin{pmatrix}4^{10}&0\\0&1\end{pmatrix}P^{-1}\).</p>',
       criterios=crit(('Polinomio característico y valores propios', 0.75), ('Un vector propio para cada valor', 0.75), ('P y D en el mismo orden', 0.25), ('Expresión de A¹⁰', 0.25))),
  dict(titulo='Transformaciones en el plano', puntos=2, enunciado=r'<p>a) Escribe en coordenadas homogéneas la matriz que gira 90° (antihorario) alrededor del punto \((2,1)\). b) Aplícala al punto \((4,1)\). c) ¿Qué tipo de transformación es \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\)? Justifícalo.</p>',
       solucion=r'<p>a) \(T(2,1)R_{90}T(-2,-1)=\begin{pmatrix}0&-1&3\\1&0&-1\\0&0&1\end{pmatrix}\). b) \((2,3)\). c) Simetría respecto a \(y=x\): det −1, deja fija la recta y = x.</p>',
       criterios=crit(('a) Orden T · R · T⁻¹', 0.5), ('a) Matriz resultante', 0.5), ('b) Imagen (2, 3)', 0.5), ('c) Simetría con det y eje', 0.5))),
  dict(titulo='Curvas', puntos=1.5, enunciado=r'<p>Para \(\mathbf r(t)=(t^2,\;t^3-3t)\): a) recta tangente en \(t=2\); b) puntos de tangente horizontal.</p>',
       solucion=r'<p>a) \((4,2)+\lambda(4,9)\). b) \(t=\pm1\): \((1,-2)\) y \((1,2)\).</p>',
       criterios=crit(('a) Derivada y punto', 0.5), ('a) Recta', 0.25), ('b) y′(t) = 0 y puntos', 0.75))),
  dict(titulo='Superficies y optimización', puntos=2.5, enunciado=r'<p>a) Clasifica los puntos críticos de \(f(x,y)=x^3-3x+y^2\). b) De una chapa de 12 × 12 cm se hace una caja sin tapa cortando cuadrados de lado \(x\). Halla el volumen máximo.</p>',
       solucion=r'<p>a) \((1,0)\) mínimo (D = 12, fₓₓ = 6), \((-1,0)\) silla (D = −12). b) \(V=(12-2x)^2x\), \(V^{\prime}=0\Rightarrow x=2\), \(V=128\text{ cm}^3\).</p>',
       criterios=crit(('a) Gradiente = 0 y puntos', 0.5), ('a) Hessiana y clasificación', 0.75), ('b) Función V(x) y dominio', 0.5), ('b) Derivada, x = 2 y justificación de máximo', 0.5), ('b) Volumen con unidades', 0.25))),
 ]),
 dict(id='a2', titulo='Simulacro de final 2', min=120, ej=[
  dict(titulo='Espacios vectoriales', puntos=2, enunciado=r'<p>a) ¿Son base de \(\mathbb R^3\) los vectores \((1,2,1),(0,1,1),(2,3,1)\)? b) Halla las coordenadas de \((3,5,2)\) respecto a \(\{(1,2,1),(0,1,1)\}\) si es posible.</p>',
       solucion=r'<p>a) det = 0, no son base: \((2,3,1)=2(1,2,1)-(0,1,1)\). b) \(\alpha(1,2,1)+\beta(0,1,1)=(3,5,2)\Rightarrow\alpha=3,\beta=-1\) (la tercera coordenada cumple 3 − 1 = 2).</p>',
       criterios=crit(('a) Determinante o rango', 0.5), ('a) Conclusión y combinación', 0.5), ('b) Planteamiento del sistema', 0.5), ('b) Coordenadas (3, −1) comprobadas', 0.5))),
  dict(titulo='Aplicaciones lineales', puntos=2, enunciado=r'<p>\(f(x,y,z)=(x+2y,\;y+z,\;x+3y+z)\). Matriz, núcleo, imagen y si es inyectiva.</p>',
       solucion=r'<p>\(A=\begin{pmatrix}1&2&0\\0&1&1\\1&3&1\end{pmatrix}\), rango 2. \(\ker f=\operatorname{span}\{(2,-1,1)\}\), \(\operatorname{Im}f=\operatorname{span}\{(1,0,1),(2,1,3)\}\). No es inyectiva.</p>',
       criterios=crit(('Matriz por columnas', 0.5), ('Núcleo', 0.75), ('Imagen y dimensiones', 0.5), ('Inyectividad justificada', 0.25))),
  dict(titulo='Simetría y composición', puntos=1.5, enunciado=r'<p>Matriz de la simetría respecto a \(y=\sqrt3x\), imagen de \((2,0)\) y comprobación de que es ortogonal.</p>',
       solucion=r'<p>\(S=\begin{pmatrix}-1/2&\sqrt3/2\\\sqrt3/2&1/2\end{pmatrix}\), \(S(2,0)=(-1,\sqrt3)\), \(S^TS=I\), det −1.</p>',
       criterios=crit(('Ángulo 2α = 120°', 0.5), ('Matriz', 0.5), ('Imagen y ortogonalidad', 0.5))),
  dict(titulo='Interpolación', puntos=2, enunciado=r'<p>a) Polinomio de Lagrange por \((0,1),(1,3),(2,2)\). b) Bézier con \(P_0=(0,0),P_1=(2,4),P_2=(4,0)\): \(B(0{,}5)\) y vector tangente en \(t=0\). c) ¿Qué ventaja tiene un spline frente a Lagrange con muchos puntos?</p>',
       solucion=r'<p>a) \(-\frac32x^2+\frac72x+1\). b) \(B(0{,}5)=(2,2)\), \(B^{\prime}(0)=2(P_1-P_0)=(4,8)\). c) No oscila: son trozos de grado bajo pegados con suavidad.</p>',
       criterios=crit(('a) Polinomio', 0.75), ('b) B(0,5)', 0.5), ('b) Tangente', 0.25), ('c) Explicación', 0.5))),
  dict(titulo='Integración y optimización con restricción', puntos=2.5, enunciado=r'<p>a) Área entre \(y=x^2\) e \(y=2x\). b) \(\int_0^2x^3dx\) con trapecios y Simpson (\(n=2\)). c) Maximiza \(xy\) con \(x+2y=8\).</p>',
       solucion=r'<p>a) 4/3. b) Trapecios 5, Simpson 4 (exacto). c) \(x=4,y=2\), máximo 8.</p>',
       criterios=crit(('a) Cortes y planteamiento', 0.5), ('a) Resultado', 0.25), ('b) Las dos aproximaciones', 0.5), ('b) Comparación con el exacto', 0.25), ('c) Lagrange o sustitución', 0.75), ('c) Resultado', 0.25))),
 ]),
]

PLAN = [
 dict(id='b1', t='mat', h='Matrices y sistemas', tasks=[['Resumen: matrices y Rouché', 'resumen', 'r-mat'], ['Problemas 1 y 2', 'problemas', 'p-p1'], ['Test: Matrices', 'test', 'mat']]),
 dict(id='b2', t='ev', h='Espacios y aplicaciones lineales', tasks=[['Resumen: bases y aplicaciones', 'resumen', 'r-ev'], ['Problemas 3 y 4', 'problemas', 'p-p3'], ['Test: Espacios y Aplicaciones', 'test', 'ev']]),
 dict(id='b3', t='diag', h='Diagonalización', tasks=[['Resumen', 'resumen', 'r-diag'], ['Problema 5', 'problemas', 'p-p5'], ['Test: Diagonalización', 'test', 'diag']]),
 dict(id='b4', t='tr', h='Transformaciones y homogéneas', tasks=[['Resumen', 'resumen', 'r-tr'], ['Problemas 6 y 7', 'problemas', 'p-p6'], ['Repasar tu Proyecto 1', 'resumen', 'r-tr']]),
 dict(id='b5', t='cur', h='Curvas e interpolación', tasks=[['Resumen', 'resumen', 'r-cur'], ['Problemas 8 y 9', 'problemas', 'p-p8'], ['Test: Curvas', 'test', 'cur']]),
 dict(id='b6', t='sup', h='Superficies', tasks=[['Resumen', 'resumen', 'r-sup'], ['Problema 10', 'problemas', 'p-p10'], ['Test: Superficies', 'test', 'sup']]),
 dict(id='b7', t='opt', h='Optimización', tasks=[['Resumen', 'resumen', 'r-opt'], ['Problemas 11 y 12', 'problemas', 'p-p11']]),
 dict(id='b8', t='int', h='Integración', tasks=[['Resumen', 'resumen', 'r-int'], ['Problemas 13 y 14', 'problemas', 'p-p13'], ['Test: Integración', 'test', 'int']]),
 dict(id='b9', t='tr', h='Simulacro 1', tasks=[['Hacerlo en 2 horas', 'simulacros', 'a1'], ['Corregirlo con los criterios', 'simulacros', 'a1']]),
 dict(id='b10', t='mat', h='Falladas y formulario', tasks=[['Repetir las falladas', 'test', 'falladas'], ['Formulario de memoria', 'formulario', '']]),
 dict(id='b11', t='cur', h='Simulacro 2', tasks=[['Hacerlo en 2 horas y corregirlo', 'simulacros', 'a2']]),
 dict(id='b12', t='int', h='Repaso ligero', tasks=[['Formulario entero', 'formulario', ''], ['Falladas del test', 'test', 'falladas']]),
]

DATA = dict(
 asig=dict(title='Álgebra y Cálculo · Examen final', key='alg-final-v1', mk='AC', nombre='Álgebra y Cálculo', sub='Examen final · GEDI 1.º', eyebrow='Bloques I y II',
  search='Página de estudio para el examen final de Álgebra y Cálculo: resumen por temas, formulario, problemas resueltos paso a paso, test y simulacros cronometrados con criterios de corrección. Matrices, transformaciones, curvas, superficies, optimización e integración.',
  h1='Examen final de Álgebra y Cálculo', lead='Matrices, espacios vectoriales, aplicaciones lineales, diagonalización y transformaciones; curvas, superficies, optimización e integración. Resumen, formulario, 14 problemas resueltos paso a paso, 43 preguntas y dos simulacros.',
  examDate='2027-01-13', examLbl='el final', examH='Examen final (40 %)', dateNote='Según el calendario de la asignatura. Confirma día, hora y aula en el aula virtual.',
  entraNota='Todo el temario del plan docente. El parcial fue de Álgebra; el final suele pesar más el Cálculo, pero confírmalo en clase.',
  formato='<p style="margin:6px 0 0">Examen escrito de problemas: plantear, calcular y justificar. Los simulacros siguen ese estilo con 5 ejercicios y 10 puntos.</p><p class="small muted" style="margin:8px 0 0">El formato exacto del final no está publicado: es una suposición. Pregunta si se puede llevar calculadora o formulario.</p>',
  evaluacion='<div class="grid g3" style="margin-top:10px;gap:10px 24px"><p style="margin:0"><b>Examen final: 40 %</b>, recuperable (25–29 de enero).</p><p style="margin:0"><b>Mínimo un 4</b> de media ponderada entre parcial (20 %) y final para que se calcule la nota.</p><p style="margin:0">Proyectos de laboratorio 25 %, prácticas Mathcad 5 %, ejercicios 10 %.</p></div>',
  planNota='Un bloque al día hasta la víspera. Si cambia la fecha, ajústala en Inicio y el plan se reparte de nuevo.',
  simNota='Dos simulacros de 5 ejercicios y 10 puntos, con 2 horas orientativas. Hazlos en papel y después puntúate con los criterios.',
  hero=HERO, sugs=['¿Por dónde empiezo?', 'Explícamelo más fácil', 'Ponme un ejercicio parecido'],
  rules='Eres el tutor de Álgebra y Cálculo (1.º del Grado en Ingeniería de Diseño Industrial, Elisava) de un estudiante que prepara el examen final. Temario: matrices y sistemas (Rouché-Frobenius), espacios vectoriales, aplicaciones lineales, diagonalización, transformaciones ortogonales en R2 y R3 y coordenadas homogéneas; curvas paramétricas, cónicas, Lagrange, splines y Bézier; funciones de dos variables, gradiente, hessiana; optimización con y sin restricciones; integrales, áreas, integrales dobles y métodos numéricos. Se trabaja con Mathcad.',
  fuentes=['Página «Álgebra y Cálculo GEDI» (apuntes de la asignatura, plan docente y plan de trabajo).', 'Calendario académico de grados 2026-27 y fechas del hub GEDI.ST.', 'Todos los resultados numéricos de problemas, test y simulacros se han comprobado con sympy.']),
 temas=T, resumen=RES, formulas=F, problemas=P, preguntas=Q, simulacros=SIM, plan=PLAN,
 dates=[['14–18 dic', 'semana 14', 'Proyecto de laboratorio 02.'], ['23 dic – 6 ene', 'vacaciones', 'Navidad.'], ['8 ene', 'viernes', 'Test de Mathcad y proyecto de laboratorio 03.'],
        ['13 ene', 'miércoles', 'Examen final (40 %).', True], ['21–22 ene', '', 'Notas provisionales y revisión.'], ['25–29 ene', 'evaluación complementaria', 'Recuperación.']],
)
