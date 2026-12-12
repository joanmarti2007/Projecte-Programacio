import os
# Genera IM/IM.html (A3 apaisado) a partir de los datos del proyecto «Audífonos bajo la lluvia».
import html

ETAPAS = ["Investigación", "Definición", "Conceptualización", "Validación", "Representación técnica", "Comunicación"]

FULL = os.environ.get("IM_FULL") == "1"  # versión completa: portada, índice y diseño original

def stagebar(active):
    if FULL:
        return '<div class="stages">' + "".join(
            f'<span class="{ "on" if e == active else "" }">{e}</span>' for e in ETAPAS) + "</div>"
    return f'<span>{active}</span>' if active else ""

def steps(items):
    return '<ol class="steps">' + "".join(f"<li>{s}</li>" for s in items) + "</ol>"

def ul(items, cls=""):
    return f'<ul class="{cls}">' + "".join(f"<li>{s}</li>" for s in items) + "</ul>"

REFLEX = ('<div class="reflex"><div class="lbl">Reflexión personal</div>'
          '<p class="todo">PENDIENTE · Escribe aquí tu experiencia con esta herramienta: qué aprendiste, '
          'qué te costó y qué harías distinto. No la he redactado para no inventar lo que viviste.</p></div>')

F = []  # fichas

F.append(dict(
 n="01", nombre="Perfil de usuario", en="User profile · Persona", etapa="Investigación",
 que="Una ficha que resume quién es la persona para la que diseñamos: sus datos, su contexto, lo que hace, lo que le cuesta y lo que valora. Se construye con información real, no con suposiciones.",
 para="Poner cara al problema y tener una referencia común para todo el equipo. Cada decisión se puede contrastar con una pregunta: ¿le sirve esto a ella?",
 cuando="Al principio del proyecto, después de los primeros contactos con la persona. Se revisa cada vez que aprendemos algo nuevo.",
 pasos=["Reunir los datos que tenemos de la persona: entrevista, observación, fotos.",
        "Anotar sus datos básicos y su contexto: edad, rutina, trayectos, entorno.",
        "Describir sus características permanentes, temporales o situacionales.",
        "Listar lo que hace, lo que le frustra y lo que le gusta.",
        "Marcar lo que todavía es una hipótesis y validarlo con ella."],
 pros=["Centra al equipo en una persona concreta.", "Hace visibles las barreras de uso."],
 contras=["Si se rellena con suposiciones, se convierte en un estereotipo.", "Una sola persona no representa a todo un colectivo."],
 fuentes="Cooper 1999; Hanington y Martin 2012; Microsoft 2016.",
 proyecto="""<p>Nuestra persona usuaria es <b>Paula, de 15 años</b>. Tiene una <b>pérdida auditiva bilateral parcial</b> y lleva dos audífonos miniRITE de pila. Cada día va de Sabadell a Barcelona en FGC y metro.</p>
<div class="kv"><div><span>Característica permanente</span>Pérdida auditiva</div><div><span>Barrera situacional</span>La lluvia</div><div><span>Contextos</span>Calle, andén, patio, comida</div><div><span>Norma de la clínica</span>Lluvia, playa o piscina: sin audífonos</div></div>
<p>El perfil nos hizo ver que el problema no es la pérdida auditiva en sí, sino lo que pasa cuando se suma la lluvia: se quita los audífonos y deja de oír en la calle. Los nota raros e incómodos, pero no le dan vergüenza.</p>""",
 fotos=["audifono_1.jpg"], pie="Los audífonos de Paula y su estuche. Foto del equipo, con su permiso."))

F.append(dict(
 n="02", nombre="Entrevista", en="Interview", etapa="Investigación",
 que="Una conversación preparada con la persona usuaria para entender cómo vive el problema. Se sigue un guion de preguntas abiertas, con libertad para profundizar en lo que surge.",
 para="Conocer de primera mano sus hábitos, sus motivos y sus emociones. Sirve para descubrir lo que no aparece en ninguna fuente secundaria.",
 cuando="En la fase de investigación. Se puede repetir más adelante para enseñar propuestas y pedir feedback.",
 pasos=["Definir qué queremos saber y escribir un guion por bloques.",
        "Preparar el consentimiento informado (con menores, también lo firma el tutor legal).",
        "Empezar con preguntas generales y pasar después a las concretas.",
        "Preguntar «¿por qué?» y pedir ejemplos reales, sin sugerir respuestas.",
        "Grabar o tomar notas literales y ordenarlas el mismo día."],
 pros=["Da información rica y matizada.", "Aparecen temas que no habíamos previsto."],
 contras=["Lo que la persona dice no siempre coincide con lo que hace.", "Depende mucho de cómo se formulen las preguntas."],
 fuentes="IDEO.org 2015; Hanington y Martin 2012.",
 proyecto="""<p>Preparamos un guion de <b>50 minutos en cinco bloques</b>:</p>
<table class="mini"><tr><th>Bloque</th><th>Min</th><th>Contenido</th></tr>
<tr><td>Arranque</td><td>5</td><td>Explicar el proyecto y firmar el consentimiento.</td></tr>
<tr><td>Contexto</td><td>10</td><td>Qué hace cuando empieza a llover y qué trayectos hace.</td></tr>
<tr><td>A fondo</td><td>20</td><td>Qué falló con los audífonos mojados, qué modelo lleva, cómo cambia la pila.</td></tr>
<tr><td>Reacción</td><td>10</td><td>Ordenar los bocetos de más a menos útil y decir por qué.</td></tr>
<tr><td>Cierre</td><td>5</td><td>¿Nos hemos dejado algo?</td></tr></table>
<p>Dos respuestas cambiaron el enfoque: <b>el problema es la lluvia, no el agua en general</b> (en la playa o la piscina no se los pondría), y <b>el sudor no le preocupa</b>. Por eso la protección puede dejar pasar algo de humedad.</p>""",
 fotos=[], pie=""))

F.append(dict(
 n="03", nombre="Diario de usuario", en="Diary study", etapa="Investigación",
 que="La persona usuaria anota durante un tiempo lo que hace, dónde está y cómo se siente en relación con el problema. Recoge datos en el momento en que pasan.",
 para="Ver el problema en su contexto real y a lo largo del tiempo, algo que una entrevista puntual no capta. Permite contar cuántas veces ocurre algo.",
 cuando="En la fase de investigación, sobre todo si el problema depende de un momento concreto (en nuestro caso, un día de lluvia).",
 pasos=["Decidir qué tiene que anotar la persona y durante cuánto tiempo.",
        "Darle una plantilla sencilla: hora, lugar, qué hace, cómo se siente.",
        "Pedirle que anote en el momento, no al final del día.",
        "Recoger el diario y hablar con ella para aclarar las entradas.",
        "Buscar patrones: momentos que se repiten, picos de frustración."],
 pros=["Datos reales, en el contexto y en el momento.", "Muestra frecuencias y rutinas."],
 contras=["Exige constancia a la persona usuaria.", "Si llueve poco, hay pocos días que registrar."],
 fuentes="Hanington y Martin 2012.",
 proyecto="""<p>Paula registró un día de lluvia, el <b>3 de noviembre</b>.</p>
<div class="bignum"><b>6</b><span>veces se puso y se quitó los audífonos en un solo día de lluvia</span></div>
<p>Cada vez que salía al aire libre dejaba de oír: en el <b>trayecto en FGC y metro</b>, en el <b>patio</b> y en la <b>comida</b>. Ella misma se quejaba de estar «todo el rato así».</p>
<p>El diario nos dio el dato que más pesa en el proyecto: los momentos en los que no los lleva son justo <b>los momentos sociales del día</b>. Sin audífonos le cuesta seguir una conversación tranquila con sus amigos.</p>""",
 fotos=[], pie=""))

F.append(dict(
 n="04", nombre="Análisis del objeto", en="Product analysis", etapa="Investigación",
 que="Estudiar a fondo el objeto que ya existe: sus partes, cómo funciona y por dónde falla. Munari lo llama descomponer el problema en sus componentes.",
 para="Encontrar los puntos críticos antes de diseñar. Un problema grande se vuelve manejable cuando se divide en partes pequeñas.",
 cuando="En la investigación, en cuanto tenemos acceso al objeto o a fotos detalladas.",
 pasos=["Fotografiar el objeto desde varios ángulos.",
        "Identificar y numerar sus partes sobre la foto.",
        "Explicar qué hace cada parte y qué pasa si falla.",
        "Buscar la ficha técnica del fabricante y contrastarla.",
        "Marcar los datos que hay que confirmar con un experto."],
 pros=["Señala dónde actuar con precisión.", "Evita diseñar sobre suposiciones técnicas."],
 contras=["Sin la ficha técnica, algunas medidas son estimadas.", "No dice nada de la experiencia de la persona."],
 fuentes="Munari 1983.",
 proyecto="""<p>Sobre una foto del audífono numeramos cuatro puntos:</p>
<ol class="pts"><li><b>Micrófonos.</b> Dos orificios arriba. Una gota encima tapa o distorsiona el sonido.</li>
<li><b>Tapa de la pila.</b> La junta más grande. La pila de zinc-aire toma oxígeno por agujeros diminutos; si se tapan, deja de dar corriente.</li>
<li><b>Molde y receptor.</b> Dentro del canal auditivo, bastante protegido.</li>
<li><b>Hilo de retención.</b> No es un punto crítico.</li></ol>
<p>Conclusión: <b>proteger no puede ser tapar</b>. Una funda estanca ahogaría el sonido y la pila. Necesitamos frenar el agua y dejar pasar aire y sonido.</p>""",
 fotos=[], pie="",
 figura='''<figure class="g1"><div class="anno"><img src="fotos/audifono_3.jpg" alt=""><b style="left:31%;top:37%">1</b><b style="left:37%;top:50%">2</b><b style="left:57%;top:41%">3</b><b style="left:55%;top:55%">4</b></div><figcaption>Audífono de Paula con la tapa de la pila abierta y los cuatro puntos numerados (posiciones aproximadas). Foto del equipo, con permiso.</figcaption></figure>'''))

F.append(dict(
 n="05", nombre="Estudio de mercado", en="Benchmark", etapa="Investigación",
 que="Comparar los productos que ya existen para resolver el mismo problema con unas variables comunes. Las variables salen de nuestro problema, no de una lista genérica.",
 para="Saber qué está resuelto, qué no y dónde hay un hueco. Evita reinventar algo que ya existe y da argumentos para justificar la propuesta.",
 cuando="Durante la investigación y otra vez al tener las propuestas, para ver qué existe para cada una.",
 pasos=["Buscar productos, patentes y conceptos que respondan al problema.",
        "Definir las variables de comparación a partir de nuestros requisitos.",
        "Rellenar una tabla con datos verificables y citar la fuente.",
        "Leer la tabla por columnas: qué cumple todo el mercado y qué no cumple nadie.",
        "Redactar el hueco de mercado en una frase."],
 pros=["Muestra el hueco con datos.", "Aporta referencias de material y precio."],
 contras=["Los precios cambian y hay que fecharlos.", "Algunos productos no publican datos técnicos."],
 fuentes="Ulrich y Eppinger 2012.",
 proyecto="""<p>Comparamos <b>7 productos</b> con 8 variables: precio, forma, ergonomía de uso, protección con lluvia, si deja oír, si deja respirar la pila, si es reutilizable y material.</p>
<table class="mini"><tr><th>Producto</th><th>Lluvia</th><th>Deja oír</th><th>Pila respira</th></tr>
<tr><td>Ear Gear Mini</td><td>Baja</td><td>Sí</td><td>Sí</td></tr>
<tr><td>MED-EL WaterWear</td><td>Total</td><td>Atenúa</td><td>No</td></tr>
<tr><td>Super Seals</td><td>Media</td><td>Sin datos</td><td>Sin datos</td></tr>
<tr><td>Cinta de neopreno</td><td>Alta</td><td>No</td><td>Poco</td></tr>
<tr><td>Recubrimiento de fábrica</td><td>Salpicaduras</td><td>Sí</td><td>Sí</td></tr></table>
<p><b>Ningún producto protege de la lluvia y deja oír a la vez.</b> Nuestro nicho: un accesorio reutilizable, que no tape el sonido ni ahogue la pila, que se ponga con una mano y cueste menos de 20 €.</p>""",
 fotos=[], pie=""))

F.append(dict(
 n="06", nombre="User journey map", en="Mapa del recorrido de usuario", etapa="Investigación",
 que="Un mapa que sigue a la persona paso a paso durante una experiencia. Para cada etapa recoge qué hace, qué siente y qué oportunidad de diseño aparece.",
 para="Ver el problema en el tiempo y localizar el momento exacto en el que falla la experiencia. La curva emocional señala dónde intervenir.",
 cuando="Después de la entrevista o del diario, cuando ya conocemos la rutina de la persona.",
 pasos=["Elegir la experiencia que queremos mapear y dónde empieza y acaba.",
        "Dividirla en etapas ordenadas en el tiempo.",
        "Para cada etapa, anotar acciones, emociones y puntos de contacto.",
        "Dibujar la curva emocional.",
        "Convertir los puntos bajos en oportunidades de diseño."],
 pros=["Visual y fácil de compartir.", "Conecta emociones con momentos concretos."],
 contras=["Si se hace antes de hablar con la persona, es solo una hipótesis.", "Simplifica experiencias que no son lineales."],
 fuentes="Stickdorn y Schneider 2011; Kalbach 2016.",
 proyecto="""<p>Mapeamos un trayecto con lluvia en <b>seis etapas</b>. Lo hicimos antes de la entrevista, así que era una hipótesis que validamos después.</p>
<table class="mini jm"><tr><th></th><th>Antes de salir</th><th>Empieza a llover</th><th>Se los quita</th><th>Camina sin oír</th><th>Llega</th><th>Por la noche</th></tr>
<tr><td>Siente</td><td>Incertidumbre</td><td>Prisa, miedo a romperlos</td><td>Resignación</td><td class="low">Aislamiento, menos seguridad</td><td>Alivio</td><td>Cansancio</td></tr>
<tr><td>Oportunidad</td><td>Saber si lloverá</td><td>Proteger sin quitarlos</td><td>Guardarlos rápido</td><td class="low">Seguir oyendo bajo la lluvia</td><td>Comprobar que funcionan</td><td>Secado sin esfuerzo</td></tr></table>
<p>El punto más bajo es <b>caminar sin oír</b>: pierde audición justo en la calle, entre coches y conversaciones. Ahí centramos el proyecto.</p>""",
 fotos=[], pie=""))

F.append(dict(
 n="07", nombre="Insights", en="Hallazgos clave", etapa="Definición",
 que="Un insight es un hallazgo no evidente sobre las necesidades o los motivos de la persona. Nessler lo define como «la verdad latente detrás de los hechos».",
 para="Pasar de muchos datos sueltos a pocas ideas que orientan el diseño. Cada insight abre una oportunidad.",
 cuando="Al terminar la investigación, antes de idear. Es el paso de Descubrir a Definir en el doble diamante.",
 pasos=["Poner en común todo lo recogido: entrevista, diario, análisis, mercado.",
        "Agrupar los datos por temas.",
        "Preguntarse qué hay detrás de cada grupo: ¿por qué pasa esto?",
        "Escribir cada insight en una frase corta y anotar de qué fuente sale.",
        "Descartar los que son obvios o no abren ninguna oportunidad."],
 pros=["Resume la investigación en ideas accionables.", "Indica de dónde sale cada idea."],
 contras=["Es fácil confundir un dato con un insight.", "Exige contrastarlos con la persona."],
 fuentes="IDEO.org 2015; Nessler 2018.",
 proyecto="""<div class="cards">
<div><b>El problema es la lluvia, no el agua.</b><span>Entrevista</span></div>
<div><b>Quitárselos es un ritual repetido.</b><span>Diario, 3 nov</span></div>
<div><b>Sin audífonos le cuesta seguir una conversación.</b><span>Diario</span></div>
<div><b>El sudor no es un problema.</b><span>Entrevista</span></div>
<div><b>No puede añadir más molestia.</b><span>Perfil</span></div>
<div><b>Proteger no puede ser tapar.</b><span>Análisis del objeto</span></div>
<div><b>Tiene que convencer a la clínica.</b><span>Perfil</span></div>
<div><b>El hueco de mercado existe.</b><span>Estudio de mercado</span></div></div>
<p>Sacamos <b>8 insights</b> y anotamos la fuente de cada uno. Los más decisivos fueron el ritual de las 6 veces y «proteger no puede ser tapar».</p>""",
 fotos=[], pie=""))

F.append(dict(
 n="08", nombre="¿Cómo podríamos…?", en="How might we", etapa="Definición",
 que="Convertir cada insight o problema en una pregunta abierta que empieza por «¿Cómo podríamos…?». Es el puente entre definir el problema e idear.",
 para="Formular el reto de forma que invite a generar ideas. «Cómo» supone que hay solución, «podríamos» deja abiertas varias y «nosotros» lo hace un trabajo de equipo.",
 cuando="Entre los insights y el brainstorming. Nessler la sitúa en el centro del doble diamante.",
 pasos=["Partir de un insight o de un punto bajo del journey map.",
        "Reescribirlo como pregunta «¿Cómo podríamos…?».",
        "Comprobar que no sea ni demasiado amplia ni demasiado concreta.",
        "No meter la solución dentro de la pregunta.",
        "Elegir las preguntas que guiarán el brainstorming."],
 pros=["Abre el problema a muchas soluciones.", "Ordena la sesión de ideación."],
 contras=["Si es demasiado amplia, las ideas se dispersan.", "Si es demasiado concreta, ya trae la solución."],
 fuentes="IDEO.org 2015; Nessler 2018.",
 proyecto="""<p>Escribimos <b>seis preguntas</b> a partir de los insights:</p>
<ol class="hmw"><li>¿Cómo podríamos mantener secos los micrófonos y la pila sin tapar el sonido?</li>
<li>¿Cómo podríamos desviar el agua antes de que llegue al audífono?</li>
<li>¿Cómo podríamos hacer que no tenga que quitárselos cada vez que sale al patio?</li>
<li>¿Cómo podríamos hacer que guardarlos y ponérselos cueste un solo gesto?</li>
<li>¿Cómo podríamos ayudarla a seguir una conversación las veces que no los lleva?</li>
<li>¿Cómo podríamos hacer que la protección no se note más que el propio audífono?</li></ol>
<p>Con ellas definimos el reto: <b>un accesorio para llevar los audífonos puestos cuando llueve, sin mojar micrófonos ni pila, sin tapar el sonido y sin añadir molestia.</b></p>""",
 fotos=[], pie=""))

F.append(dict(
 n="09", nombre="Propuesta de valor", en="Value Proposition Canvas", etapa="Definición",
 que="Un lienzo de dos partes. A la derecha, el perfil de la persona: sus trabajos, frustraciones y alegrías. A la izquierda, el mapa de valor: el producto, los aliviadores de frustraciones y los creadores de alegrías.",
 para="Comprobar que lo que proponemos encaja con lo que la persona necesita. Si un aliviador no responde a ninguna frustración, sobra.",
 cuando="Después de los insights, para fijar qué valor tiene que dar el producto antes de idear.",
 pasos=["Rellenar el perfil: trabajos, frustraciones y alegrías.",
        "Ordenar las frustraciones y alegrías por importancia.",
        "Rellenar el mapa de valor: producto, aliviadores y creadores.",
        "Unir cada aliviador con la frustración a la que responde.",
        "Escribir la declaración de valor en una frase."],
 pros=["Obliga a justificar cada función.", "Conecta la investigación con el diseño."],
 contras=["Nació para negocio y no siempre encaja en un objeto.", "Con poca investigación, se rellena con suposiciones."],
 fuentes="Osterwalder et al. 2014.",
 proyecto="""<div class="vp"><div><h5>Perfil de Paula</h5><p><i>Trabajos</i> Ir en FGC y metro, seguir conversaciones, cuidar unos audífonos caros.</p><p><i>Frustraciones</i> Quitárselos 6 veces, no oír a sus amigos, miedo a que se mojen.</p><p><i>Alegrías</i> Llevarlos todo el día sin pensar en el tiempo; que la protección no se note.</p></div>
<div><h5>Mapa de valor</h5><p><i>Producto</i> Un accesorio que protege los audífonos puestos con lluvia.</p><p><i>Aliviadores</i> No tiene que quitárselos; protege micrófonos y pila; se pone con un gesto.</p><p><i>Creadores</i> Sigue oyendo aunque llueva; discreto o con un diseño que elija ella.</p></div></div>
<p class="quote">Para Paula, que lleva audífonos de pila y se los tiene que quitar cada vez que llueve, diseñamos un accesorio que mantiene secos los micrófonos y la pila sin tapar el sonido, para que pueda llevarlos puestos todo el día.</p>""",
 fotos=[], pie=""))

F.append(dict(
 n="10", nombre="Requisitos de diseño", en="Design requirements", etapa="Definición",
 que="La lista de condiciones que tiene que cumplir el producto. Se ordenan en tres niveles: la función, los requisitos externos (la relación con la persona) y los internos (cómo está construido).",
 para="Convertir los insights en criterios medibles. Sirven para idear con un objetivo claro y, después, para evaluar y elegir propuestas.",
 cuando="Después de la propuesta de valor y antes de elegir propuestas. Se ajustan con las pruebas.",
 pasos=["Definir la función principal como entrada → producto → salida.",
        "Listar las funciones secundarias.",
        "Escribir los requisitos externos: comunicación (semántica y sintáctica) y ergonomía (física y cognitiva).",
        "Escribir los internos: macroestructura y microestructura.",
        "Asignar a cada requisito un indicador y un método de prueba."],
 pros=["Hace medible lo que antes era una intuición.", "Es la base de la matriz de evaluación."],
 contras=["Los valores objetivo al principio son estimaciones.", "Demasiados requisitos frenan la creatividad."],
 fuentes="Cross 2008; Ulrich y Eppinger 2012.",
 proyecto="""<div class="fn"><div><span>Entrada</span>Audífono puesto bajo la lluvia</div><i>→</i><div class="p"><span>Producto</span>Accesorio que separa el agua del aire y del sonido</div><i>→</i><div><span>Salida</span>Audífono seco que sigue funcionando</div></div>
<table class="mini"><tr><th>Requisito</th><th>Indicador</th><th>Método</th></tr>
<tr><td>Se mantiene seco</td><td>Papel indicador seco tras 5 min</td><td>Réplica y pulverizador, de arriba y de lado</td></tr>
<tr><td>Deja oír</td><td>Pérdida en dB con y sin accesorio</td><td>Móvil con sonómetro en la réplica</td></tr>
<tr><td>Ergonomía física</td><td>Se pone en menos de 10 s</td><td>Cronometrar a Paula</td></tr>
<tr><td>Ergonomía cognitiva</td><td>Lo pone bien a la primera</td><td>Prueba sin explicación</td></tr>
<tr><td>Comunicación</td><td>Palabras con que lo describe</td><td>Enseñarle los prototipos</td></tr></table>
<p>Los valores (1,5 mm de grosor máximo, 10 s, 5 min) son propuestas del equipo y se ajustarán con la primera prueba.</p>""",
 fotos=[], pie=""))

F.append(dict(
 n="11", nombre="Brainstorming", en="Lluvia de ideas", etapa="Conceptualización",
 que="Una sesión en grupo para generar muchas ideas en poco tiempo. Primero se busca cantidad y después se agrupa y se selecciona.",
 para="Abrir el abanico de soluciones antes de decidir. Separar el momento de generar del de juzgar evita descartar ideas demasiado pronto.",
 cuando="Después de definir el reto con las preguntas «¿Cómo podríamos…?».",
 pasos=["Escribir el reto a la vista de todo el grupo.",
        "Fijar un tiempo y un objetivo de cantidad.",
        "Generar ideas sin criticar y construyendo sobre las de los demás.",
        "Agrupar las ideas por temas.",
        "Marcar las que mejor encajan con los requisitos."],
 pros=["Rápido y participativo.", "Salen ideas que nadie tendría solo."],
 contras=["Hablan más los que más hablan.", "Muchas ideas son variantes de la misma."],
 fuentes="Osborn 1953; IDEO.org 2015.",
 proyecto="""<p>La sesión tenía un objetivo de 60 ideas en 15 minutos. Salieron <b>23 ideas</b>, que agrupamos en <b>siete temas</b> en 10 minutos.</p>
<div class="bars">
<div><span>Fundas</span><i style="width:100%"></i><b>5</b></div>
<div><span>Complementos para la oreja</span><i style="width:100%"></i><b>5</b></div>
<div><span>Complementos para vestir</span><i style="width:80%"></i><b>4</b></div>
<div><span>Complementos de uso diario</span><i style="width:60%"></i><b>3</b></div>
<div><span>Recubrimientos</span><i style="width:40%"></i><b>2</b></div>
<div><span>Tecnología</span><i style="width:40%"></i><b>2</b></div>
<div><span>Rediseño</span><i style="width:40%"></i><b>2</b></div></div>
<p>Al agruparlas vimos que <b>casi todo protege desde fuera</b> y que tapar la oreja tapa el sonido. Pasaron a la siguiente fase la funda 3D, la funda hidrofóbica, el caparazón de tortuga, el mini paraguas para la oreja, la diadema y las gafas paraguas.</p>""",
 fotos=[], pie=""))

F.append(dict(
 n="12", nombre="Brain drawing", en="Brainwriting visual", etapa="Conceptualización",
 que="Una variante individual y dibujada del brainstorming. Cada persona dibuja varias ideas en silencio en un tiempo fijo y después las explica al grupo.",
 para="Dar voz a todo el equipo por igual y pensar con las manos. Un dibujo muestra forma, posición y tamaño mejor que una palabra.",
 cuando="Justo después del brainstorming, para concretar las ideas en formas.",
 pasos=["Dividir una hoja en tantas casillas como ideas.",
        "Dibujar en silencio una idea por casilla en el tiempo fijado.",
        "Explicar cada hoja al grupo en un minuto por persona.",
        "Contar las ideas que se repiten entre hojas.",
        "Anotar los insights que salen de la explicación."],
 pros=["Todo el mundo participa igual.", "Las ideas que se repiten señalan consenso."],
 contras=["Sin explicación, algunos dibujos no se entienden.", "Ocho minutos dan bocetos muy rápidos."],
 fuentes="Rohrbach 1969 (principio del brainwriting).",
 proyecto="""<p><b>4 integrantes × 8 dibujos en 8 minutos = 32 dibujos.</b></p>
<table class="mini"><tr><th>Idea</th><th>Veces</th></tr>
<tr><td>Paraguas manos libres (cabeza, mochila, dron)</td><td>8</td></tr>
<tr><td>Gorra o sombrero de ala ancha</td><td>7</td></tr>
<tr><td>Gafas con aleros en las patillas</td><td>4</td></tr>
<tr><td>Orejeras o cascos</td><td>4</td></tr>
<tr><td>Funda sobre el audífono</td><td>4</td></tr>
<tr><td>Mini tejadillo encima de cada oreja</td><td>2</td></tr></table>
<p>Lo más repetido no era lo mejor: el dron-paraguas hace ruido y no sirve en el metro. <b>La funda es la que mejor cumple los requisitos</b>, porque protege micrófonos y pila directamente.</p>""",
 fotos=["brain_drawing.jpg"], pie="Las cuatro hojas de brain drawing del grupo."))

F.append(dict(
 n="13", nombre="Moodboard", en="Panel de inspiración", etapa="Conceptualización",
 que="Un panel de imágenes, materiales, colores y palabras que fija el carácter que tiene que transmitir el producto. Las fotos son referencias de sensación, no productos que copiar.",
 para="Pasar de requisitos abstractos («discreto», «fiable») a referencias visuales compartidas por el equipo.",
 cuando="Antes de bocetar la forma final, cuando ya tenemos los requisitos de comunicación.",
 pasos=["Sacar las palabras clave de los requisitos.",
        "Agruparlas por temas.",
        "Buscar una imagen para cada palabra y citar su licencia.",
        "Definir una paleta de color.",
        "Revisar que el panel cuente una sola idea."],
 pros=["Alinea al equipo en el aspecto del producto.", "Comunica rápido una intención."],
 contras=["Puede quedarse en decoración si no sale de los requisitos.", "Las imágenes necesitan licencia."],
 fuentes="McDonagh y Storer 2004.",
 proyecto="""<p>Las palabras clave salen de los requisitos y se agrupan igual que ellos:</p>
<div class="kv kv4"><div><span>Comunicación</span>discreto · personal · fiable · no médico</div><div><span>Ergonomía</span>a medida · ligero · una mano · intuitivo</div><div><span>Estructura</span>envolvente · dos piezas · unión magnética</div><div><span>Función</span>hidrófugo · transpirable · escurre · deja oír</div></div>""",
 fotos=["m5.jpg", "m7.jpg", "m3.jpg", "m6.jpg", "m4.jpg", "m2.jpg", "m1.jpg", "m8.jpg"],
 pie="Discreto, personal, a medida, integrado, unión magnética, membrana, hidrófugo y escurre. Fotos de Wikimedia Commons (CC BY, CC BY-SA y dominio público)."))

F.append(dict(
 n="14", nombre="Matriz de evaluación", en="Weighted objectives", etapa="Validación",
 que="Una tabla que puntúa cada propuesta con los mismos criterios. Los criterios más importantes pesan más. La suma ayuda a elegir de forma razonada.",
 para="Comparar propuestas con criterios explícitos en lugar de por gusto, y poder justificar la elección.",
 cuando="Con varias propuestas bocetadas, antes de prototipar. Se vuelve a rellenar con el feedback de la persona usuaria.",
 pasos=["Tomar los criterios de los requisitos de diseño.",
        "Dar un peso a cada criterio según su importancia.",
        "Puntuar cada propuesta, por ejemplo de 1 a 3.",
        "Multiplicar por el peso y sumar.",
        "Discutir el resultado: la tabla apoya la decisión, no la sustituye."],
 pros=["Hace explícitos los criterios de decisión.", "Deja rastro de por qué se eligió."],
 contras=["Los números dan una falsa sensación de precisión.", "Depende de quién puntúa."],
 fuentes="Cross 2008; Pugh 1991.",
 proyecto="""<p>Valoración inicial del equipo, de 1 a 3:</p>
<table class="mini sc"><tr><th>Propuesta</th><th>Protege</th><th>Deja oír</th><th>Pila respira</th><th>Reutilizable</th><th>Un gesto</th><th>Prototipable</th></tr>
<tr><td>P1 · Funda hidrofóbica</td><td>●●●</td><td>●●○</td><td>●●●</td><td>●●●</td><td>●●○</td><td>●●○</td></tr>
<tr><td>P2 · Funda 3D con imanes</td><td>●●○</td><td>●●○</td><td>●●○</td><td>●●●</td><td>●●●</td><td>●●●</td></tr>
<tr><td>P3 · Recubrimiento hidrófugo</td><td>●○○</td><td>●●●</td><td>●●○</td><td>●●○</td><td>●●●</td><td>●●○</td></tr>
<tr><td>P4 · Funda de látex</td><td>●●●</td><td>●○○</td><td>●○○</td><td>●○○</td><td>●○○</td><td>●●○</td></tr>
<tr><td>P5 · Diadema con malla</td><td>●●○</td><td>●●○</td><td>●●●</td><td>●●●</td><td>●●●</td><td>●●●</td></tr></table>
<p>Para elegir la propuesta final, la función principal y la ergonomía física cuentan <b>doble</b>. P3 funciona mejor como tratamiento de otra propuesta que sola. <span class="todo-inline">Falta añadir la puntuación final después de hablar con Paula.</span></p>""",
 fotos=[], pie=""))

# ------------------------------------------------------------------ páginas
def ficha(f):
    fotos = ""
    if f["fotos"]:
        cls = "mood" if len(f["fotos"]) > 4 else f"g{len(f['fotos'])}"
        fotos = f'<figure class="{cls}">' + "".join(f'<img src="fotos/{p}" alt="">' for p in f["fotos"]) + \
                f'<figcaption>{f["pie"]}</figcaption></figure>'
    return f"""
<section class="page ficha">
  <header class="top"><span>IM · Informe de Metodologías</span>{stagebar(f['etapa'])}</header>
  <div class="cols">
    <div class="c1">
      <div class="etq">Ficha {f['n']} · {f['etapa']}</div>
      <h2>{f['nombre']}</h2>
      <div class="en">{f['en']}</div>
      <h4>Qué es</h4><p>{f['que']}</p>
      <h4>Para qué sirve</h4><p>{f['para']}</p>
      <h4>Cuándo se usa</h4><p>{f['cuando']}</p>
    </div>
    <div class="c2">
      <h4>Cómo se hace</h4>{steps(f['pasos'])}
      <div class="pc"><div><h4>Ventajas</h4>{ul(f['pros'])}</div><div><h4>Límites</h4>{ul(f['contras'])}</div></div>
      <div class="src"><b>Fuentes</b> {f['fuentes']}</div>
    </div>
    <div class="c3">
      <h3>En nuestro proyecto</h3>
      <div class="proj">{f['proyecto']}</div>
      {fotos}{f.get('figura','')}
      {REFLEX}
    </div>
  </div>
  <div class="num">{f['n']}</div>
</section>"""

BIB = [
 "Brown, Tim. 2008. «Design Thinking». <i>Harvard Business Review</i> 86 (6): 84-92.",
 "Cooper, Alan. 1999. <i>The Inmates Are Running the Asylum</i>. Indianapolis: Sams.",
 "Cross, Nigel. 2008. <i>Engineering Design Methods: Strategies for Product Design</i>. 4.ª ed. Chichester: Wiley.",
 "Del Corral, Anna M.ª, et al. 2016. «Una mirada a l'Enginyeria de Disseny Industrial d'ELISAVA». <i>Temes de Disseny</i> 32: 81-97.",
 "Hanington, Bruce, y Bella Martin. 2012. <i>Universal Methods of Design</i>. Beverly, MA: Rockport.",
 "IDEO.org. 2015. <i>The Field Guide to Human-Centered Design</i>. San Francisco: IDEO.org.",
 "Kalbach, Jim. 2016. <i>Mapping Experiences</i>. Sebastopol, CA: O'Reilly.",
 "McDonagh, Deana, e Ian Storer. 2004. «Mood Boards as a Design Catalyst and Resource: Researching an Under-Researched Area». <i>The Design Journal</i> 7 (3).",
 "Microsoft. 2016. <i>Inclusive Design Toolkit</i>. Consultado el 9 de diciembre de 2026. https://inclusive.microsoft.design.",
 "Munari, Bruno. 1983. <i>¿Cómo nacen los objetos? Apuntes para una metodología proyectual</i>. Barcelona: Gustavo Gili.",
 "Nessler, Dan. 2018. «How to Apply a Design Thinking, HCD, UX or Any Creative Process from Scratch». <i>UX Collective</i> (Medium), 6 de febrero. Consultado el 9 de diciembre de 2026.",
 "Osborn, Alex F. 1953. <i>Applied Imagination</i>. Nueva York: Scribner.",
 "Osterwalder, Alexander, Yves Pigneur, Gregory Bernarda y Alan Smith. 2014. <i>Value Proposition Design</i>. Hoboken, NJ: Wiley.",
 "Pugh, Stuart. 1991. <i>Total Design</i>. Wokingham: Addison-Wesley.",
 "Rohrbach, Bernd. 1969. «Kreativ nach Regeln: Methode 635». <i>Absatzwirtschaft</i> 12 (19).",
 "Stickdorn, Marc, y Jakob Schneider. 2011. <i>This Is Service Design Thinking</i>. Ámsterdam: BIS.",
 "Ulrich, Karl T., y Steven D. Eppinger. 2012. <i>Product Design and Development</i>. 5.ª ed. Nueva York: McGraw-Hill.",
 "Van Boeijen, Annemiek, Jaap Daalhuizen, Jelle Zijlstra y Roos van der Schoor. 2014. <i>Delft Design Guide</i>. Ámsterdam: BIS.",
]

cover = """
<section class="page cover">
  <div class="cv-top"></div>
  <div class="cv-main">
    <div class="im">IM</div>
    <div class="cv-txt">
      <div class="etq">Metodologías del Diseño · GEDI 1.º · ELISAVA · 2026-27</div>
      <h1>Informe de<br>Metodologías</h1>
      <p class="sub">14 herramientas de diseño aplicadas al proyecto «Audífonos bajo la lluvia»</p>
    </div>
  </div>
  <div class="cv-meta">
    <div><span>Autor</span>Joan Martí Muñoz</div>
    <div><span>Grupo</span>4</div>
    <div><span>Tutoras</span>Ainoa Abella Garcia · Àngela Amorós Aparicio</div>
    <div><span>Fecha</span>Diciembre de 2026</div>
  </div>
  <div class="cv-bar"></div>
</section>"""

idx_rows = "".join(f'<li><b>{f["n"]}</b><span>{f["nombre"]}</span><i>{f["etapa"]}</i></li>' for f in F)
index = f"""
<section class="page idx">
  <header class="top"><span>IM · Informe de Metodologías</span>{stagebar("")}</header>
  <div class="idx-grid">
    <div>
      <div class="etq">Índice</div>
      <h2>Contenido</h2>
      <p class="lead">Cada ficha explica una herramienta (qué es, para qué sirve, cuándo se usa y cómo se hace) y muestra cómo la aplicamos en el proyecto del Brief: un accesorio para que Paula, de 15 años, pueda llevar sus audífonos cuando llueve.</p>
      <p class="lead">Las fichas siguen el orden en que usamos las herramientas y se sitúan en las etapas del proceso proyectual de ELISAVA (Del Corral et al. 2016): investigación, definición, conceptualización, validación, representación técnica y comunicación.</p>
    </div>
    <ol class="toc">{idx_rows}<li><b>—</b><span>Bibliografía y declaración de uso de IA</span><i></i></li></ol>
  </div>
</section>"""

bib = f"""
<section class="page bib">
  <header class="top"><span>IM · Informe de Metodologías</span>{stagebar("")}</header>
  <div class="bib-grid">
    <div><div class="etq">Referencias · Chicago autor-fecha</div><h2>Bibliografía</h2>
    <ol class="refs">{"".join(f"<li>{b}</li>" for b in BIB)}</ol></div>
    <div><div class="etq">Créditos</div><h2>Fuentes del proyecto e IA</h2>
    <p>Los datos de la columna «En nuestro proyecto» salen del trabajo del Grupo 4 en el Brief: la entrevista y el diario de usuario de Paula, el análisis del audífono, el estudio de mercado, el brainstorming y el brain drawing. Las fotos de los audífonos son del equipo, con permiso. Las del moodboard son de Wikimedia Commons, con su licencia indicada en la ficha 13.</p>
    <h4>Declaración de uso de IA</h4>
    <p>He usado Claude (Anthropic) para ordenar los datos del proyecto, redactar un primer borrador de la parte teórica de las fichas y maquetar el documento. He revisado el contenido y lo he contrastado con las fuentes citadas. Las reflexiones personales son mías.</p></div>
  </div>
</section>"""

css = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "im.css")).read()
if FULL:  # quitar el bloque de la versión simplificada
    a = css.index("/* ---- Versión simplificada ---- */"); b = css.index("figure { flex: none")
    css = css[:a] + css[b:]
doc = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Informe de Metodologías</title>
<style>{css}</style></head><body>{cover + index if FULL else ""}{"".join(ficha(f) for f in F)}{bib}</body></html>"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "IM_completo.html" if FULL else "IM.html"), "w").write(doc)
print("ok", len(F), "fichas")
