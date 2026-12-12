# -*- coding: utf-8 -*-
# Materia · examen parcial 2 (el examen de enero) y recuperación del parcial 1.
T = [
 dict(id='nf', n='Aleaciones no férreas', c='#9fbbe0'), dict(id='cer', n='Cerámicas y vidrio', c='#f0b37e'),
 dict(id='pol', n='Polímeros', c='#b8cfa0'), dict(id='comp', n='Compuestos', c='#c9c2e6'),
 dict(id='prop', n='Propiedades y selección', c='#e3c46a'), dict(id='fases', n='Repaso: fases y aceros', c='#dfa88f'),
]
def box(k, t, h): return f'<div class="box {k}"><b>{t}</b>{h}</div>'

HERO = '''<svg viewBox="0 0 420 320" fill="none" font-family="JetBrains Mono,monospace" font-size="11">
<path d="M60 20V270H400" stroke="#26251e" stroke-width="1.5"/>
<path d="M60 70Q230 70 400 180Q230 250 60 70Z" fill="#9fbbe0" fill-opacity=".35"/>
<path d="M60 70Q230 70 400 180" stroke="#26251e" stroke-width="2"/><path d="M60 70Q230 250 400 180" stroke="#26251e" stroke-width="2"/>
<path d="M118 112H262" stroke="#f54e00" stroke-width="2"/>
<circle cx="118" cy="112" r="5" fill="#26251e"/><circle cx="262" cy="112" r="5" fill="#26251e"/><circle cx="170" cy="112" r="6" fill="#f54e00"/>
<path d="M170 112V270" stroke="#f54e00" stroke-dasharray="4 4"/>
<path d="M118 92H168M172 92H262" stroke="#807d72"/><text x="128" y="86" fill="#807d72">S</text><text x="206" y="86" fill="#807d72">R</text>
<text x="70" y="40" fill="#26251e">Líquido</text><text x="300" y="250" fill="#26251e">α (sólido)</text><text x="214" y="140" fill="#26251e">L + α</text>
<text x="96" y="132" fill="#26251e">C_L</text><text x="252" y="132" fill="#26251e">C_α</text><text x="160" y="290" fill="#f54e00">C₀</text>
<text x="20" y="30" fill="#807d72">T</text><text x="370" y="292" fill="#807d72">% Ni</text>
<rect x="250" y="20" width="158" height="44" rx="8" fill="#fff" stroke="#e6e5e0"/>
<text x="260" y="38" fill="#26251e">W_L = R / (S + R)</text><text x="260" y="54" fill="#807d72">regla de la palanca</text>
</svg>'''

RES = []
def r(id, t, titulo, html): RES.append(dict(id=id, t=t, titulo=titulo, html=html))
r('r-nf', 'nf', 'Aleaciones no férreas', '''
<p>La segunda mitad del AULA_7 (la profesora la dejó para el parcial 2). Para cada metal: densidad, por qué se usa y sus aleaciones.</p>
<div class="tblw"><table><tr><th>Metal</th><th>Densidad</th><th>Lo que lo hace útil</th><th>Aleaciones y usos</th></tr>
<tr><td><b>Aluminio</b> (FCC)</td><td>2,7 g/cm³</td><td>ligero, buen conductor, resiste la corrosión por su capa de Al₂O₃ (se refuerza anodizando), fácil de extruir y reciclar</td><td>Series de forja: 1xxx puro, 2xxx Cu (duraluminio), 3xxx Mn, 4xxx Si, 5xxx Mg (naval), 6xxx Mg + Si (perfiles, 6061/6063), 7xxx Zn (7075, aeronáutica)</td></tr>
<tr><td><b>Titanio</b> (HCP)</td><td>4,5 g/cm³</td><td>muy alta resistencia específica, resiste la corrosión, biocompatible; caro y difícil de mecanizar</td><td>Ti-6Al-4V: implantes, aeronáutica, bicis, relojes</td></tr>
<tr><td><b>Cobre</b> (FCC)</td><td>8,9 g/cm³</td><td>el mejor conductor eléctrico y térmico de uso común, dúctil; se cubre de pátina verde</td><td><b>Latón</b> = Cu + Zn (grifería, instrumentos). <b>Bronce</b> = Cu + Sn (campanas, esculturas, cojinetes). Cuproníquel = Cu + Ni (monedas)</td></tr>
<tr><td><b>Níquel</b> (FCC)</td><td>8,9 g/cm³</td><td>resiste la corrosión y las temperaturas altas</td><td>Superaleaciones (Inconel: turbinas), Monel (Ni-Cu), y es el que hace austenítico al inoxidable 18/8</td></tr>
<tr><td><b>Magnesio</b> (HCP)</td><td>1,74 g/cm³</td><td>el metal estructural más ligero; poco dúctil en frío y las virutas arden</td><td>AZ91 (Al + Zn): carcasas de portátiles, llantas, piezas de coche</td></tr>
</table></div>
<h3>Endurecimiento por precipitación (series 2xxx, 6xxx y 7xxx)</h3>
<ol><li><b>Solubilización</b>: calentar hasta que todo el soluto se disuelve en una sola fase.</li><li><b>Temple</b>: enfriar rápido; queda una solución sobresaturada.</li><li><b>Envejecimiento</b> (natural o artificial, a temperatura moderada): precipitan partículas finas que frenan las dislocaciones. Si te pasas (sobreenvejecimiento), las partículas crecen y la dureza baja.</li></ol>
''' + box('warn', 'Para no confundir', '<p><b>Latón</b> lleva zinc; <b>bronce</b> lleva estaño. Las series 1xxx, 3xxx y 5xxx no se endurecen por tratamiento térmico: solo por deformación en frío.</p>'))

r('r-cer', 'cer', 'Cerámicas y vidrio', '''
<p>Compuestos de metal y no metal con enlace <b>iónico y covalente</b>: los electrones no están libres. De ahí todas sus propiedades:</p>
<ul><li>Duras, rígidas y refractarias (aguantan temperaturas muy altas); aislantes eléctricos y térmicos; muy estables químicamente.</li>
<li><b>Frágiles</b>: no hay deformación plástica, una grieta crece sin freno. Resisten mucho más a <b>compresión</b> que a tracción.</li></ul>
<div class="tblw"><table><tr><th>Tradicionales (arcilla)</th><th>Técnicas</th></tr>
<tr><td>Loza, gres, porcelana, ladrillo, refractarios</td><td>Alúmina Al₂O₃, circona ZrO₂ (cuchillos, implantes), carburo de silicio SiC, nitruro de silicio Si₃N₄</td></tr></table></div>
<p><b>Proceso</b>: polvo + agua o aglomerante → conformado (torno, colada en molde de escayola, prensado, extrusión) → secado → <b>cocción o sinterizado</b> (las partículas se sueldan sin fundirse; la pieza encoge).</p>
<h3>Vidrio</h3>
<p>Cerámica <b>amorfa</b> (sin orden cristalino): no tiene punto de fusión fijo, se ablanda poco a poco (temperatura de transición vítrea). El común es sílice SiO₂ + Na₂O (baja la temperatura de trabajo) + CaO (lo estabiliza). <b>Templado</b>: se enfría rápido la superficie, que queda a compresión; al romper se hace añicos pequeños. <b>Laminado</b>: dos vidrios con una lámina de PVB; si se rompe, no se suelta.</p>
''')

r('r-pol', 'pol', 'Polímeros', '''
<p>Cadenas largas de <b>monómeros</b> unidos por enlace covalente; entre cadenas, fuerzas débiles (Van der Waals, puentes de hidrógeno). Polimerización por <b>adición</b> (PE, PP, PVC, PS) o por <b>condensación</b> (PET, nylon; suelta una molécula pequeña, como agua).</p>
<div class="tblw"><table><tr><th></th><th>Estructura</th><th>Con calor</th><th>Ejemplos</th></tr>
<tr><td><b>Termoplásticos</b></td><td>cadenas lineales o ramificadas, sin enlaces entre ellas</td><td>se ablandan y funden: se reciclan y se inyectan</td><td>PE, PP, PVC, PS, PET, PMMA, PC, ABS, PA (nylon)</td></tr>
<tr><td><b>Termoestables</b></td><td>red muy entrecruzada</td><td>no funden: se queman. No se reciclan fundiéndolos</td><td>epoxi, poliéster insaturado, fenólicas (baquelita), melamina</td></tr>
<tr><td><b>Elastómeros</b></td><td>pocas uniones entre cadenas</td><td>elásticos a temperatura ambiente (por encima de su Tg)</td><td>caucho natural (vulcanizado con azufre), silicona, neopreno, EPDM</td></tr></table></div>
<ul><li><b>Tg</b> (transición vítrea): por debajo, el polímero es rígido y frágil; por encima, blando o gomoso.</li>
<li><b>Amorfos</b> (PS, PMMA, PC: transparentes) y <b>semicristalinos</b> (PE, PP, PET, PA: más resistentes químicamente, translúcidos).</li>
<li>Aditivos: plastificantes (PVC flexible), cargas, estabilizantes UV, pigmentos, retardantes de llama.</li></ul>
<h3>Códigos de reciclaje e identificación</h3>
<div class="tblw"><table><tr><th>Código</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr>
<tr><td></td><td>PET</td><td>HDPE</td><td>PVC</td><td>LDPE</td><td>PP</td><td>PS</td><td>otros (PC, PLA, ABS…)</td></tr></table></div>
<ul><li><b>Densidad</b>: PE y PP flotan en agua (menos de 1 g/cm³); PET, PVC y PS se hunden.</li>
<li><b>Llama</b>: PE y PP arden con gotas y huelen a vela; PS hace humo negro con hollín y olor dulce; PVC se apaga solo, humo acre y llama verde con un hilo de cobre (prueba de Beilstein, por el cloro).</li></ul>
''' + box('easy', 'Reto 3: microplásticos', '<p>Fragmentos de menos de 5 mm. Primarios (fabricados así: microesferas, pellets) y secundarios (de romperse piezas grandes por la luz UV, el roce o el lavado de tejidos sintéticos).</p>'))

r('r-comp', 'comp', 'Materiales compuestos', '''
<p>Dos o más materiales que no se mezclan a nivel atómico: una <b>matriz</b> (une, protege y reparte la carga) y un <b>refuerzo</b> (aporta rigidez y resistencia).</p>
<ul><li>Por el refuerzo: de <b>partículas</b> (hormigón, metal duro WC-Co), de <b>fibras</b> (vidrio, carbono, aramida-Kevlar, naturales como lino) y <b>estructurales</b> (laminados y paneles sándwich: dos pieles rígidas + núcleo ligero de nido de abeja o espuma).</li>
<li>Por la matriz: polimérica (la más común: GFRP, CFRP), metálica y cerámica.</li>
<li>Con fibras largas son <b>anisótropos</b>: mucho más rígidos en la dirección de la fibra.</li></ul>
<h3>Regla de las mezclas (fibras largas)</h3>
<p>Carga en la dirección de las fibras (isodeformación): \\[E_c=E_mV_m+E_fV_f\\]
Carga perpendicular (isoesfuerzo): \\[\\frac1{E_c}=\\frac{V_m}{E_m}+\\frac{V_f}{E_f}\\]
La densidad siempre sigue la mezcla simple: \\(\\rho_c=\\rho_mV_m+\\rho_fV_f\\).</p>
''' + box('warn', 'Fíjate', '<p>\\(V_m+V_f=1\\). En perpendicular el módulo queda cerca del de la matriz: es la dirección débil.</p>'))

r('r-prop', 'prop', 'Propiedades mecánicas y selección de materiales', '''
<p><b>Ensayo de tracción</b>: \\(\\sigma=F/A_0\\) (MPa = N/mm²), \\(\\varepsilon=\\Delta L/L_0\\). En la zona elástica \\(\\sigma=E\\varepsilon\\) (ley de Hooke).</p>
<ul><li><b>E</b> (módulo de Young): rigidez. Acero ≈ 200 GPa, aluminio ≈ 70 GPa, polímeros 1–4 GPa.</li>
<li><b>Límite elástico</b> \\(\\sigma_y\\) (convenio del 0,2 %): a partir de ahí, deformación permanente.</li>
<li><b>Resistencia a tracción</b> (máximo de la curva) y <b>alargamiento a rotura</b> (ductilidad).</li>
<li><b>Tenacidad</b>: energía hasta romper (área bajo la curva). <b>Dureza</b>: Brinell, Vickers, Rockwell, Shore (polímeros).</li>
<li><b>Resistencia y rigidez específicas</b>: \\(\\sigma/\\rho\\) y \\(E/\\rho\\). Deciden en lo que se mueve o vuela.</li></ul>
<p><b>Selección (Ashby)</b>: función → restricciones → objetivo → índice de material; en los mapas, los materiales de la misma familia se agrupan.</p>
''')

r('r-fases', 'fases', 'Repaso del parcial 1: diagramas de fases y aceros', '''
<p>Por si vas a recuperar el parcial 1 o salen problemas de diagramas.</p>
<ol><li><b>Fases</b>: mira en qué región cae el punto (T, composición).</li><li><b>Composición</b> de cada fase: horizontal (isoterma) hasta las líneas; se leen \\(C_L\\) y \\(C_\\alpha\\).</li>
<li><b>Proporción</b> (palanca): \\(W_L=\\frac{C_\\alpha-C_0}{C_\\alpha-C_L}\\), \\(W_\\alpha=\\frac{C_0-C_L}{C_\\alpha-C_L}\\). El brazo <b>opuesto</b>.</li></ol>
<p>Fe-C: 0,022 % (máx. C en ferrita), 0,76 % (eutectoide, 727 °C → perlita = ferrita + cementita), 2,14 % (límite acero/fundición), 4,3 % (eutéctico, 1147 °C → ledeburita), 6,7 % (cementita Fe₃C).</p>
<p>Tratamientos: lento → perlita; intermedio → bainita; temple → martensita (dura y frágil) → revenido. Recocido ablanda; normalizado afina el grano.</p>
''')

F = []
def f(t, titulo, html, nota=''): F.append(dict(t=t, titulo=titulo, html=html, nota=nota))
f('prop', 'Tensión y deformación', r'\[\sigma=\frac{F}{A_0}\qquad\varepsilon=\frac{\Delta L}{L_0}\]', r'1 MPa = 1 N/mm². Probeta redonda: \(A_0=\pi d^2/4\).')
f('prop', 'Hooke', r'\[\sigma=E\,\varepsilon\]', r'Solo en la zona elástica.')
f('prop', 'Específicas', r'\[\frac{\sigma}{\rho}\qquad\frac{E}{\rho}\]', r'Ligero y resistente: Ti, Al 7xxx, CFRP.')
f('comp', 'Mezclas: paralelo', r'\[E_c=E_mV_m+E_fV_f\]', r'Carga a lo largo de las fibras.')
f('comp', 'Mezclas: perpendicular', r'\[\frac1{E_c}=\frac{V_m}{E_m}+\frac{V_f}{E_f}\]', r'Queda cerca de la matriz.')
f('comp', 'Densidad de un compuesto', r'\[\rho_c=\rho_mV_m+\rho_fV_f\]', r'\(V_m+V_f=1\).')
f('fases', 'Regla de la palanca', r'\[W_L=\frac{C_\alpha-C_0}{C_\alpha-C_L}\qquad W_\alpha=\frac{C_0-C_L}{C_\alpha-C_L}\]', r'Brazo opuesto a la fase.')
f('fases', 'Perlita en un hipoeutectoide', r'\[W_{\alpha,\text{pro}}=\frac{0{,}76-C_0}{0{,}76-0{,}022}\]', r'Lo que falta hasta 1 es perlita.')
f('nf', 'Series del aluminio', '<p>1 puro · 2 Cu · 3 Mn · 4 Si · 5 Mg · 6 Mg+Si · 7 Zn</p>', r'Tratables: 2, 6 y 7.')
f('nf', 'Cobre', '<p>Latón = Cu + <b>Zn</b> · Bronce = Cu + <b>Sn</b></p>', r'Cuproníquel: Cu + Ni.')
f('pol', 'Reciclaje', '<p>1 PET · 2 HDPE · 3 PVC · 4 LDPE · 5 PP · 6 PS · 7 otros</p>', r'Flotan en agua: PE y PP.')
f('pol', 'Familias', '<p>Termoplástico: funde · Termoestable: se quema · Elastómero: estira</p>', r'Según el entrecruzamiento de cadenas.')

P = []
def p(id, t, titulo, enun, pasos, res): P.append(dict(id=id, t=t, titulo=titulo, enunciado=enun, pasos=pasos, resultado=res))
p('p1', 'prop', 'Ensayo de tracción', r'<p>Una probeta de acero de 10 mm de diámetro y \(L_0=50\) mm soporta 31 400 N en zona elástica y se alarga 0,1 mm. Calcula la tensión, la deformación y E.</p>',
  [r'\(A_0=\pi\cdot10^2/4=78{,}5\ \text{mm}^2\).', r'\(\sigma=31\,400/78{,}5\approx400\ \text{MPa}\).', r'\(\varepsilon=0{,}1/50=0{,}002\).', r'\(E=\sigma/\varepsilon=400/0{,}002=200\,000\ \text{MPa}\).'],
  r'\(\sigma\approx400\) MPa, \(\varepsilon=0{,}002\), \(E=200\) GPa: el valor típico del acero.')
p('p2', 'comp', 'Regla de las mezclas', r'<p>Compuesto de epoxi (\(E_m=3\) GPa, \(\rho=1{,}2\)) con un 60 % en volumen de fibra de vidrio (\(E_f=72\) GPa, \(\rho=2{,}5\)). Halla E en paralelo y en perpendicular, y la densidad.</p>',
  [r'\(V_f=0{,}6,\;V_m=0{,}4\).', r'Paralelo: \(E=0{,}4\cdot3+0{,}6\cdot72=1{,}2+43{,}2\).', r'Perpendicular: \(1/E=0{,}4/3+0{,}6/72=0{,}1417\).', r'Densidad: \(0{,}4\cdot1{,}2+0{,}6\cdot2{,}5\).'],
  r'\(E_\parallel=44{,}4\) GPa, \(E_\perp\approx7{,}1\) GPa, \(\rho=1{,}98\ \text{g/cm}^3\). Seis veces más rígido a lo largo de la fibra.')
p('p3', 'prop', 'Resistencia específica', r'<p>Compara la resistencia específica de Al 7075 (570 MPa; 2,81 g/cm³), Ti-6Al-4V (950 MPa; 4,43) y acero 1040 (620 MPa; 7,85).</p>',
  [r'\(570/2{,}81\approx203\).', r'\(950/4{,}43\approx214\).', r'\(620/7{,}85\approx79\).'],
  'Titanio (214) ≈ aluminio 7075 (203) muy por encima del acero (79), en MPa/(g/cm³) = kN·m/kg. Por eso se usan en aviones y bicicletas.')
p('p4', 'fases', 'Palanca en el Cu-Ni', r'<p>Una aleación Cu-35 % Ni está a 1250 °C, donde la isoterma corta el líquido en \(C_L=32\) % Ni y el sólido en \(C_\alpha=43\) % Ni. ¿Qué fases hay y en qué proporción?</p>',
  [r'Hay líquido y \(\alpha\) (región bifásica).', r'\(W_L=(43-35)/(43-32)=8/11\).', r'\(W_\alpha=(35-32)/(43-32)=3/11\).'],
  r'\(W_L\approx73\) % de líquido con 32 % Ni y \(W_\alpha\approx27\) % de sólido con 43 % Ni.')
p('p5', 'fases', 'Microconstituyentes de un acero', r'<p>Acero con 0,4 % C enfriado lentamente justo por debajo de 727 °C. Proporción de ferrita proeutectoide y de perlita; y de ferrita y cementita totales.</p>',
  [r'Ferrita proeutectoide: \((0{,}76-0{,}4)/(0{,}76-0{,}022)=0{,}488\).', r'Perlita: \(1-0{,}488=0{,}512\).', r'Fases totales: \(W_\alpha=(6{,}7-0{,}4)/(6{,}7-0{,}022)=0{,}943\), \(W_{Fe_3C}=0{,}057\).'],
  '48,8 % ferrita proeutectoide y 51,2 % perlita. En fases: 94,3 % ferrita y 5,7 % cementita.')
p('p6', 'nf', 'Elegir aleación', '<p>Hay que diseñar el cuerpo de una linterna ligera, extruida y anodizada en colores, y un grifo de cocina. ¿Qué aleación propones para cada uno y por qué?</p>',
  ['Linterna: perfil extruido → aluminio de la serie 6xxx (6063 o 6061): se extruye bien, se anodiza y es tratable térmicamente (T5/T6).', 'Grifo: latón (Cu-Zn), a menudo cromado: se mecaniza y se moldea bien y resiste la corrosión del agua.'],
  'Al 6063/6061 anodizado para la linterna; latón para el grifo.')
p('p7', 'pol', 'Identificar un plástico', '<p>Un trozo de plástico flota en agua, arde con gotas y huele a vela. Otro se hunde y, con un hilo de cobre caliente, da llama verde. ¿Qué son?</p>',
  ['Flota (ρ < 1) y arde como cera: poliolefina, PE o PP.', 'Llama verde en la prueba de Beilstein: hay cloro → PVC (además se hunde, ρ ≈ 1,4).'],
  'El primero es PE o PP (códigos 2, 4 o 5); el segundo, PVC (código 3).')

Q = []
def q(id, t, pregunta, o, a, e): Q.append(dict(id=id, t=t, q=pregunta, o=o, a=a, e=e))
q('n1', 'nf', 'El latón es una aleación de…', ['Cobre y zinc', 'Cobre y estaño', 'Cobre y níquel', 'Aluminio y cobre'], 0, 'El bronce es la de cobre y estaño.')
q('n2', 'nf', '¿Qué serie de aluminio usa el zinc como aleante principal?', ['7xxx', '2xxx', '5xxx', '6xxx'], 0, 'La 7xxx (7075) es la más resistente: aeronáutica.')
q('n3', 'nf', 'El metal estructural más ligero es…', ['Magnesio', 'Aluminio', 'Titanio', 'Litio'], 0, 'Mg ≈ 1,74 g/cm³. El litio es más ligero, pero no se usa como metal estructural.')
q('n4', 'nf', '¿Por qué resiste la corrosión el aluminio?', ['Se forma una capa fina de Al₂O₃ que lo protege', 'No reacciona con el oxígeno', 'Porque es FCC', 'Porque lleva cromo'], 0, 'Esa capa se puede engrosar a propósito anodizando.')
q('n5', 'nf', 'Orden del endurecimiento por precipitación:', ['Solubilización, temple, envejecimiento', 'Temple, revenido, recocido', 'Envejecimiento, temple, solubilización', 'Recocido, temple, normalizado'], 0, 'Disolver, congelar la solución sobresaturada y dejar precipitar partículas finas.')
q('n6', 'nf', 'El titanio se usa en implantes porque…', ['Es biocompatible y no se corroe', 'Es el más barato', 'Es el más denso', 'Conduce muy bien la electricidad'], 0, 'Además tiene una resistencia específica muy alta.')
q('n7', 'nf', '¿Cuál de estas series de aluminio NO se endurece por tratamiento térmico?', ['5xxx', '2xxx', '6xxx', '7xxx'], 0, '1xxx, 3xxx y 5xxx solo endurecen por deformación en frío.')
q('n8', 'nf', 'Las superaleaciones de turbinas están basadas en…', ['Níquel', 'Magnesio', 'Cobre', 'Zinc'], 0, 'Mantienen la resistencia a temperaturas muy altas.')
q('c1', 'cer', '¿Por qué son frágiles las cerámicas?', ['Sus enlaces iónicos y covalentes no permiten que las dislocaciones se muevan', 'Porque son amorfas', 'Porque tienen electrones libres', 'Porque tienen poca densidad'], 0, 'Sin deformación plástica, una grieta crece hasta romper.')
q('c2', 'cer', 'Una cerámica resiste mucho más a…', ['Compresión', 'Tracción', 'Flexión', 'Impacto'], 0, 'A compresión las grietas se cierran; a tracción se abren.')
q('c3', 'cer', 'El vidrio es…', ['Un sólido amorfo', 'Un cristal FCC', 'Un metal', 'Un polímero termoestable'], 0, 'No tiene orden de largo alcance ni punto de fusión fijo.')
q('c4', 'cer', 'En el vidrio templado…', ['La superficie queda a compresión', 'La superficie queda a tracción', 'Hay una lámina de PVB', 'Se añade plomo'], 0, 'Por eso aguanta más y rompe en trozos pequeños. El de PVB es el laminado.')
q('c5', 'cer', 'Sinterizar es…', ['Soldar partículas de polvo con calor sin fundirlas', 'Fundir y colar', 'Enfriar muy rápido', 'Añadir carbono'], 0, 'La pieza se densifica y encoge.')
q('c6', 'cer', '¿Cuál es una cerámica técnica?', ['Circona (ZrO₂)', 'Loza', 'Ladrillo', 'Gres'], 0, 'Las otras son tradicionales, a base de arcilla.')
q('p1', 'pol', '¿Cuál se puede fundir y reciclar?', ['Un termoplástico', 'Un termoestable', 'Un elastómero vulcanizado', 'La baquelita'], 0, 'Sus cadenas no están unidas entre sí.')
q('p2', 'pol', 'La baquelita es…', ['Un termoestable (fenólica)', 'Un termoplástico', 'Un elastómero', 'Una cerámica'], 0, 'Fue el primer plástico sintético (1907).')
q('p3', 'pol', 'Por debajo de su Tg un polímero es…', ['Rígido y frágil', 'Gomoso', 'Líquido', 'Conductor'], 0, 'Por encima de la Tg las cadenas se pueden mover: blando o gomoso.')
q('p4', 'pol', 'El código de reciclaje 5 es…', ['PP', 'PS', 'PET', 'PVC'], 0, '1 PET, 2 HDPE, 3 PVC, 4 LDPE, 5 PP, 6 PS, 7 otros.')
q('p5', 'pol', '¿Cuáles flotan en agua?', ['PE y PP', 'PET y PVC', 'PS y PVC', 'PET y PS'], 0, 'Son los únicos comunes con densidad menor que 1.')
q('p6', 'pol', 'La vulcanización del caucho…', ['Crea uniones entre cadenas con azufre', 'Lo funde', 'Le quita el azufre', 'Lo convierte en termoplástico'], 0, 'Pocas uniones: se vuelve elástico y no se pega.')
q('p7', 'pol', 'La prueba de Beilstein (llama verde con un hilo de cobre) detecta…', ['Cloro: PVC', 'Nitrógeno: nylon', 'Flúor: PTFE', 'Azufre: caucho'], 0, 'Se forma cloruro de cobre, que tiñe la llama de verde.')
q('p8', 'pol', 'El PET se obtiene por…', ['Condensación', 'Adición', 'Vulcanización', 'Sinterizado'], 0, 'Al unir los monómeros se libera agua.')
q('p9', 'pol', 'Un polímero amorfo como el PMMA o el PC suele ser…', ['Transparente', 'Siempre opaco', 'Conductor', 'Termoestable'], 0, 'Sin cristales que dispersen la luz.')
q('p10', 'pol', 'Los microplásticos secundarios…', ['Vienen de piezas grandes que se rompen', 'Se fabrican de ese tamaño', 'Son de más de 5 mm', 'Solo vienen de cosméticos'], 0, 'Por UV, roce o lavado de tejidos. Los primarios se fabrican ya pequeños.')
q('k1', 'comp', 'En un compuesto, la matriz…', ['Une las fibras y les reparte la carga', 'Aporta toda la rigidez', 'Es siempre metálica', 'Es el refuerzo'], 0, 'El refuerzo aporta rigidez y resistencia.')
q('k2', 'comp', r'\(E_m=3\), \(E_f=72\) GPa, \(V_f=0{,}6\). E en la dirección de la fibra:', ['44,4 GPa', '7,1 GPa', '37,5 GPa', '75 GPa'], 0, r'\(0{,}4\cdot3+0{,}6\cdot72\).')
q('k3', 'comp', 'Un compuesto de fibras largas es…', ['Anisótropo', 'Isótropo', 'Amorfo', 'Siempre frágil'], 0, 'Sus propiedades dependen de la dirección.')
q('k4', 'comp', 'Un panel sándwich tiene…', ['Dos pieles rígidas y un núcleo ligero', 'Fibras cortas al azar', 'Partículas de cerámica', 'Una sola capa'], 0, 'Las pieles trabajan a tracción y compresión; el núcleo las separa.')
q('k5', 'comp', 'El hormigón es un compuesto reforzado con…', ['Partículas (áridos)', 'Fibras de carbono', 'Láminas', 'Nada: es una cerámica pura'], 0, 'Y el hormigón armado añade barras de acero para la tracción.')
q('r1', 'prop', 'El módulo de Young mide…', ['La rigidez', 'La dureza', 'La tenacidad', 'La ductilidad'], 0, 'La pendiente de la zona elástica.')
q('r2', 'prop', 'La tenacidad es…', ['La energía absorbida hasta romper', 'La resistencia a ser rayado', 'La rigidez', 'La densidad'], 0, 'El área bajo la curva tensión-deformación.')
q('r3', 'prop', '1 MPa equivale a…', ['1 N/mm²', '1 N/m²', '1 kN/m²', '1 kg/cm²'], 0, '10⁶ N/m² = 1 N/mm².')
q('r4', 'prop', 'El límite elástico se toma normalmente con el convenio del…', ['0,2 %', '2 %', '20 %', '0,02 %'], 0, 'Tensión que deja un 0,2 % de deformación permanente.')
q('r5', 'prop', 'Para una pieza ligera y resistente se compara…', ['La resistencia específica σ/ρ', 'Solo la densidad', 'Solo la dureza', 'El punto de fusión'], 0, 'Un material puede ser débil en absoluto pero muy bueno por kilo.')
q('f1', 'fases', 'La perlita es…', ['Ferrita + cementita en láminas', 'Austenita', 'Martensita', 'Grafito'], 0, 'Se forma en el eutectoide a 727 °C con 0,76 % C.')
q('f2', 'fases', 'Regla de la palanca: la fracción de una fase se calcula con…', ['El brazo opuesto', 'El brazo de su lado', 'La temperatura', 'La composición del eutéctico'], 0, r'\(W_L=(C_\alpha-C_0)/(C_\alpha-C_L)\).')
q('f3', 'fases', 'El temple de un acero da…', ['Martensita, dura y frágil', 'Perlita gruesa', 'Ferrita', 'Bainita blanda'], 0, 'Después se hace un revenido para bajar la fragilidad.')
q('f4', 'fases', 'Un acero inoxidable lleva al menos…', ['11 % de cromo', '11 % de níquel', '2 % de carbono', '18 % de manganeso'], 0, 'El cromo forma una capa pasiva de óxido.')

def crit(*c): return [list(x) for x in c]
SIM = [
 dict(id='m1', titulo='Simulacro 1', min=90, ej=[
  dict(titulo='Teoría corta', puntos=3, enunciado='<p>Responde en 3–4 líneas cada una: a) Diferencia entre latón y bronce y un uso de cada uno. b) Por qué una cerámica es frágil y resiste más a compresión. c) Diferencia entre termoplástico, termoestable y elastómero.</p>',
       solucion='<p>a) Latón Cu-Zn (grifería), bronce Cu-Sn (campanas, esculturas). b) Enlace iónico-covalente: sin movimiento de dislocaciones, las grietas crecen; a compresión se cierran. c) Sin entrecruzamiento (funde), muy entrecruzado (no funde), poco entrecruzado (elástico).</p>',
       criterios=crit(('a) Composiciones y usos', 1), ('b) Enlace y explicación de la fragilidad', 1), ('c) Las tres familias por su estructura', 1))),
  dict(titulo='Compuestos', puntos=2.5, enunciado=r'<p>Epoxi (3 GPa; 1,2 g/cm³) con 60 % de fibra de vidrio (72 GPa; 2,5 g/cm³). a) E en paralelo y en perpendicular. b) Densidad. c) ¿Qué pasa con la pieza si la carga va perpendicular a la fibra?</p>',
       solucion=r'<p>a) 44,4 GPa y 7,1 GPa. b) 1,98 g/cm³. c) Trabaja casi como la matriz: hay que orientar las fibras con la carga o hacer un laminado cruzado.</p>',
       criterios=crit(('a) Paralelo', 0.75), ('a) Perpendicular', 0.75), ('b) Densidad', 0.5), ('c) Interpretación', 0.5))),
  dict(titulo='Ensayo de tracción', puntos=2, enunciado=r'<p>Probeta Ø 10 mm, \(L_0=50\) mm. Con 31 400 N se alarga 0,1 mm (elástico). a) σ y ε. b) E. c) ¿Qué material puede ser?</p>',
       solucion=r'<p>a) 400 MPa y 0,002. b) 200 GPa. c) Un acero.</p>',
       criterios=crit(('a) Área y tensión', 0.75), ('a) Deformación', 0.5), ('b) Módulo', 0.5), ('c) Identificación', 0.25))),
  dict(titulo='Selección e identificación', puntos=2.5, enunciado='<p>a) Elige aleación para el chasis de una bici de gama alta y justifícalo con la resistencia específica (Al 7075: 570 MPa, 2,81; Ti-6Al-4V: 950 MPa, 4,43; acero 1040: 620 MPa, 7,85). b) Un plástico flota y arde como una vela: ¿cuál puede ser y qué código tiene?</p>',
       solucion='<p>a) 203, 214 y 79 MPa/(g/cm³): titanio o aluminio 7075 (más barato). b) PE (2 o 4) o PP (5).</p>',
       criterios=crit(('a) Cálculo de las tres', 0.75), ('a) Elección justificada', 0.75), ('b) Familia y código', 1))),
 ]),
 dict(id='m2', titulo='Simulacro 2', min=90, ej=[
  dict(titulo='Aluminio', puntos=3, enunciado='<p>a) Explica las series del aluminio de forja y cuáles se endurecen por tratamiento térmico. b) Describe los tres pasos del endurecimiento por precipitación y qué es el sobreenvejecimiento. c) ¿Por qué el aluminio resiste la corrosión y qué es anodizar?</p>',
       solucion='<p>a) 1 puro, 2 Cu, 3 Mn, 4 Si, 5 Mg, 6 Mg+Si, 7 Zn; tratables 2, 6 y 7. b) Solubilización, temple, envejecimiento; si se pasa, los precipitados crecen y baja la dureza. c) Capa de Al₂O₃; anodizar la engruesa por electrólisis y permite teñirla.</p>',
       criterios=crit(('a) Series', 0.75), ('a) Cuáles son tratables', 0.25), ('b) Tres pasos', 1), ('b) Sobreenvejecimiento', 0.25), ('c) Capa de óxido y anodizado', 0.75))),
  dict(titulo='Polímeros', puntos=2.5, enunciado='<p>a) ¿Qué es la Tg y qué le pasa a un polímero por debajo y por encima? b) Explica cómo distinguirías en el laboratorio PE, PS y PVC. c) Microplásticos primarios y secundarios.</p>',
       solucion='<p>a) Transición vítrea: rígido/frágil por debajo, gomoso por encima. b) Agua (PE flota), llama (PE gotea y huele a vela, PS humo negro, PVC llama verde con cobre). c) Fabricados pequeños vs. fragmentados.</p>',
       criterios=crit(('a) Tg', 0.75), ('b) Ensayos y resultados', 1.25), ('c) Tipos', 0.5))),
  dict(titulo='Diagrama de fases', puntos=2.5, enunciado=r'<p>Cu-35 % Ni a 1250 °C, con \(C_L=32\) % y \(C_\alpha=43\) % Ni. a) Fases y composiciones. b) Proporciones. c) ¿Qué pasa al seguir enfriando hasta 1100 °C?</p>',
       solucion=r'<p>a) L (32 % Ni) y α (43 % Ni). b) 73 % L y 27 % α. c) Se cruza el solidus: todo α con 35 % Ni (solubilidad total).</p>',
       criterios=crit(('a) Fases y composiciones', 0.75), ('b) Palanca bien planteada', 1.25), ('c) Explicación', 0.5))),
  dict(titulo='Acero', puntos=2, enunciado='<p>Acero 0,4 % C enfriado lentamente. a) Microconstituyentes bajo 727 °C y proporción. b) ¿Qué obtendrías con un temple y qué harías después?</p>',
       solucion='<p>a) 48,8 % ferrita proeutectoide y 51,2 % perlita. b) Martensita dura y frágil; revenido.</p>',
       criterios=crit(('a) Palanca y resultado', 1.25), ('b) Temple y revenido', 0.75))),
 ]),
]

PLAN = [
 dict(id='b1', t='nf', h='Aluminio y titanio', tasks=[['Resumen: no férreas', 'resumen', 'r-nf'], ['Test: no férreas', 'test', 'nf']]),
 dict(id='b2', t='nf', h='Cobre, níquel y magnesio', tasks=[['Releer la tabla de metales', 'resumen', 'r-nf'], ['Problema 6', 'problemas', 'p-p6']]),
 dict(id='b3', t='cer', h='Cerámicas y vidrio', tasks=[['Resumen', 'resumen', 'r-cer'], ['Test: cerámicas', 'test', 'cer']]),
 dict(id='b4', t='pol', h='Polímeros', tasks=[['Resumen', 'resumen', 'r-pol'], ['Problema 7', 'problemas', 'p-p7'], ['Test: polímeros', 'test', 'pol']]),
 dict(id='b5', t='comp', h='Compuestos', tasks=[['Resumen', 'resumen', 'r-comp'], ['Problema 2', 'problemas', 'p-p2'], ['Test: compuestos', 'test', 'comp']]),
 dict(id='b6', t='prop', h='Propiedades', tasks=[['Resumen', 'resumen', 'r-prop'], ['Problemas 1 y 3', 'problemas', 'p-p1']]),
 dict(id='b7', t='fases', h='Repaso de diagramas', tasks=[['Resumen', 'resumen', 'r-fases'], ['Problemas 4 y 5', 'problemas', 'p-p4']]),
 dict(id='b8', t='pol', h='Simulacro 1', tasks=[['Hacerlo en 90 minutos', 'simulacros', 'm1'], ['Corregirlo', 'simulacros', 'm1']]),
 dict(id='b9', t='nf', h='Simulacro 2 y falladas', tasks=[['Simulacro 2', 'simulacros', 'm2'], ['Falladas del test', 'test', 'falladas']]),
 dict(id='b10', t='comp', h='Repaso ligero', tasks=[['Formulario', 'formulario', ''], ['Falladas', 'test', 'falladas']]),
]

DATA = dict(
 asig=dict(title='Materia · Examen de enero', key='mat-final-v1', mk='Ma', nombre='Materia', sub='Parcial 2 · GEDI 1.º', eyebrow='Bloque IV y repaso',
  search='Página de estudio para el examen de enero de Materia: aleaciones no férreas, cerámicas, vidrio, polímeros, compuestos y propiedades mecánicas, con repaso de diagramas de fases. Resumen, formulario, problemas resueltos, test y simulacros.',
  h1='Examen de enero de Materia', lead='Aleaciones no férreas, cerámicas y vidrio, polímeros, compuestos y propiedades, más un repaso de diagramas de fases y aceros por si recuperas el parcial 1. Resumen, formulario, 7 problemas resueltos, 38 preguntas y dos simulacros.',
  examDate='2027-01-12', examLbl='el examen', examH='Parcial 2 (25 %)', dateNote='Fecha sin confirmar: Materia no publica el día del parcial 2. Pon la fecha real cuando la sepas.',
  entraNota='Materia no tiene «final»: el examen de enero es el Parcial 2 (25 %). Según el correo de la profesora entran las aleaciones no férreas; el resto del alcance es una suposición.',
  formato='<p style="margin:6px 0 0">Como el parcial 1: teoría y problemas de los hechos en clase o en el taller. Los simulacros tienen 4 ejercicios y 10 puntos.</p><p class="small muted" style="margin:8px 0 0">Confirma el alcance exacto con la profesora.</p>',
  evaluacion='<div class="grid g3" style="margin-top:10px;gap:10px 24px"><p style="margin:0"><b>Parcial 2: 25 %</b>, recuperable. El parcial 1 (25 %) también.</p><p style="margin:0"><b>Mínimo un 4</b> de media en los exámenes.</p><p style="margin:0">Retos: 20 % + 10 % + 15 %; participación 5 %.</p></div>',
  planNota='Un bloque al día hasta la víspera. Cambia la fecha en Inicio cuando la sepas.',
  simNota='Dos simulacros de 4 ejercicios (teoría y problemas) y 90 minutos orientativos.',
  hero=HERO, sugs=['¿Qué entra seguro?', 'Explícamelo más fácil', 'Hazme 3 preguntas'],
  rules='Eres el tutor de Materia (ciencia de materiales, 1.º del Grado en Ingeniería de Diseño Industrial, Elisava) de un estudiante que prepara el examen parcial 2 de enero. Entran aleaciones no férreas (Al y sus series, Ti, Cu, latón, bronce, Ni, Mg), y probablemente cerámicas, vidrio, polímeros, compuestos y propiedades mecánicas; el parcial 1 trató estructura atómica, cristalina, diagramas de fases, tratamientos térmicos y aleaciones férreas.',
  fuentes=['Página «Materia GEDI» y «Parcial 1 Materia» (alcance y correo de la profesora sobre el parcial 2).', 'Conocimiento general de ciencia de materiales para cerámicas, polímeros y compuestos: contrástalo con los apuntes de clase.', 'Los cálculos de los problemas se han comprobado con Python.']),
 temas=T, resumen=RES, formulas=F, problemas=P, preguntas=Q, simulacros=SIM, plan=PLAN,
 dates=[['15 dic', 'martes', 'Reto 3: microplásticos.'], ['23 dic – 6 ene', 'vacaciones', 'Navidad.'], ['11–20 ene', 'evaluación ordinaria', 'Parcial 2 (día por confirmar).', True], ['25–29 ene', 'evaluación complementaria', 'Recuperación de los parciales.']],
)
