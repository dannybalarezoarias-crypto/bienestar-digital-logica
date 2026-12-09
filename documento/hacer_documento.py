"""Genera el documento del proyecto en PDF."""
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (Image, KeepTogether, PageBreak, Paragraph, Preformatted,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
AZUL = colors.HexColor("#1F2A44")
SUAVE = colors.HexColor("#E8EDF7")
base = getSampleStyleSheet()
N = ParagraphStyle("n", parent=base["Normal"], fontName="Helvetica", fontSize=10.5, leading=15,
                   alignment=TA_JUSTIFY, spaceAfter=7)
H1 = ParagraphStyle("h1", parent=N, fontName="Helvetica-Bold", fontSize=15, leading=19,
                    textColor=AZUL, spaceBefore=12, spaceAfter=8, alignment=0, keepWithNext=1)
H2 = ParagraphStyle("h2", parent=H1, fontSize=12, leading=15, spaceBefore=8, spaceAfter=5)
CEN = ParagraphStyle("c", parent=N, alignment=TA_CENTER)
PIE = ParagraphStyle("p", parent=N, fontSize=9, leading=12, alignment=TA_CENTER,
                     textColor=colors.HexColor("#5A6472"))
COD = ParagraphStyle("cod", parent=N, fontName="Courier", fontSize=8.3, leading=10.5,
                     backColor=SUAVE, borderPadding=6, alignment=0, spaceAfter=10)
h = []


def t(txt, st=N):
    h.append(Paragraph(txt, st))


def tabla(filas, anchos):
    datos = [[Paragraph(str(c), ParagraphStyle("tc", parent=N, fontSize=9, leading=12,
                                               alignment=0, spaceAfter=0,
                                               fontName="Helvetica-Bold" if i == 0 else "Helvetica"))
              for c in fila] for i, fila in enumerate(filas)]
    tb = Table(datos, colWidths=[a * cm for a in anchos], repeatRows=1)
    tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), SUAVE),
                            ("GRID", (0, 0), (-1, -1), 0.5, AZUL),
                            ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    h.extend([tb, Spacer(1, 8)])


def figura(ruta, ancho, pie):
    from PIL import Image as PI
    w, hh = PI.open(ruta).size
    img = Image(ruta, width=ancho * cm, height=ancho * cm * hh / w)
    h.append(KeepTogether([img, Paragraph(pie, PIE)]))


def codigo(txt):
    h.append(Preformatted(txt.strip("\n"), COD))


# ---------- Portada ----------
h.append(Spacer(1, 3 * cm))
t("Universidad Internacional del Ecuador", ParagraphStyle("u", parent=CEN, fontName="Helvetica-Bold",
                                                         fontSize=17, leading=22))
t("Lógica de Programación", CEN)
h.append(Spacer(1, 1.2 * cm))
t("Proyecto integrador<br/>Evaluación en contacto con el docente",
  ParagraphStyle("tt", parent=CEN, fontName="Helvetica-Bold", fontSize=20, leading=26, textColor=AZUL))
h.append(Spacer(1, 0.8 * cm))
t("El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones "
  "informáticas", CEN)
t("<b>Sistema desarrollado: Bienestar Digital</b>", CEN)
h.append(Spacer(1, 1.5 * cm))
for l in ["<b>Estudiante:</b> Danny Balarezo", "<b>Carrera:</b> Ingeniería en Inteligencia Artificial",
          "<b>Materia:</b> Lógica de Programación", "<b>Fecha:</b> diciembre de 2026"]:
    t(l, CEN)
h.append(PageBreak())

# ---------- 1 Introducción ----------
t("1. Introducción", H1)
t("Las nuevas tecnologías cambiaron la forma en que las personas se comunican, estudian, trabajan y se "
  "entretienen. Ese cambio trae beneficios claros, como acceso a información y a herramientas de "
  "aprendizaje, pero también un riesgo que cada persona puede notar en su propio día: pasar más "
  "tiempo frente a una pantalla del que se quería. Este proyecto parte de esa observación cotidiana y "
  "la convierte en un programa: <b>Bienestar Digital</b>, una aplicación de consola en Python que "
  "registra el tiempo de uso por categoría, lo clasifica y ofrece recomendaciones.")
t("El documento sigue las fases del proyecto: planificación, diseño, desarrollo e integración de "
  "contenidos, y termina con una reflexión sobre el impacto de la tecnología y las limitaciones de "
  "la solución.")

# ---------- 2 Problema ----------
t("2. Descripción del problema", H1)
t("Muchas personas no saben cuánto tiempo dedican realmente a cada tipo de uso digital. Las "
  "aplicaciones están diseñadas para que sea fácil seguir usándolas, y el tiempo pasa sin que se note. "
  "Sin un dato concreto es difícil decidir si el uso es equilibrado o excesivo, y mucho menos cambiarlo.")
t("<b>Necesidad específica:</b> una herramienta sencilla que permita (1) registrar el uso diario por "
  "categoría, (2) saber si ese uso está dentro de una meta razonable, (3) ver si va mejorando o "
  "empeorando con los días y (4) recibir consejos concretos según la categoría que más pesa.")
t("<b>Alcance:</b> el sistema es personal y local. Funciona por consola, guarda los datos en un "
  "archivo en la computadora del usuario y no envía información a ninguna parte. No mide el uso de forma "
  "automática: la persona escribe sus minutos. No sustituye la ayuda profesional.")

# ---------- 3 Planificación ----------
t("3. Planificación", H1)
t("El proyecto se organizó en ocho semanas, siguiendo los temas de cada semana del curso.", N)
tabla([["Semana", "Tema de la asignatura", "Avance del proyecto"],
       ["1", "Introducción a la resolución de problemas", "Identificar el problema (uso excesivo de pantallas) y definir el alcance"],
       ["2", "Entorno de programación", "Preparar Python y el repositorio de GitHub"],
       ["3", "Manejo de datos", "Definir los datos: categorías, minutos y fechas; validación de entradas"],
       ["4", "Algoritmos y diagramas de flujo", "Casos de uso, arquitectura y diagrama de flujo en RAPTOR"],
       ["5", "Condicionales", "Clasificación del día (saludable, atención, excesivo) y validaciones"],
       ["6", "Bucles", "Menú principal, reintento de entradas y recorrido de registros"],
       ["7", "Estructura de datos", "Tupla de categorías, lista de registros y diccionarios; guardado en JSON"],
       ["8", "Integración del proyecto", "Funciones y capas, pruebas, documento, presentación y video"]],
      [1.9, 5.2, 9.4])

# ---------- 4 Diseño ----------
t("4. Diseño del sistema", H1)
t("4.1 Funcionalidades (casos de uso)", H2)
t("El único actor es el usuario. Los casos de uso son registrar un día (que incluye validar los datos), "
  "ver el historial, ver el análisis con recomendaciones y borrar los registros.")
figura(os.path.join(RAIZ, "diagramas", "casos_de_uso.png"), 11.5,
       "Figura 1. Diagrama de casos de uso (elaboración propia).")
t("4.2 Arquitectura", H2)
t("Se usa una arquitectura de tres capas, una división habitual para separar responsabilidades. La capa de presentación solo muestra y pide datos; la de lógica contiene las reglas y "
  "no usa <font face='Courier'>print</font> ni <font face='Courier'>input</font>; la de datos guarda y "
  "carga. Cada capa solo se comunica con la contigua.")
figura(os.path.join(RAIZ, "diagramas", "arquitectura.png"), 10.5,
       "Figura 2. Arquitectura de tres capas (elaboración propia).")
t("4.3 Diagrama de flujo (RAPTOR)", H2)
t("El flujo del programa principal se diseñó en RAPTOR antes de programarlo. El bucle repite el menú "
  "hasta que el usuario elige la opción 5; dentro, una cadena de decisiones lleva a cada función.")
figura(os.path.join(RAIZ, "diagramas", "flujo_raptor.jpg"), 13,
       "Figura 3. Diagrama de flujo simplificado del programa principal en RAPTOR (archivo "
       "Bienestar_Digital_flujo.rap). En el código, una opción no válida muestra un aviso y vuelve al menú.")

# ---------- 5 Desarrollo ----------
t("5. Desarrollo del software", H1)
t("5.1 Organización del código", H2)
tabla([["Archivo", "Capa", "Contenido"],
       ["app.py", "Presentación", "Menú, <font face='Courier'>pedir()</font> (repite hasta que la entrada "
                                  "sea válida), registro, historial y análisis"],
       ["logica.py", "Lógica", "Validaciones, totales, nivel del día, resumen, tendencia y "
                              "recomendaciones"],
       ["datos.py", "Datos", "Tupla de categorías, diccionarios de apoyo y lectura/escritura del JSON"],
       ["pruebas.py", "Pruebas", "20 comprobaciones automáticas de la lógica"]],
      [2.6, 3, 10.9])
t("5.2 Estructuras lógicas aplicadas", H2)
t("<b>Condicionales (estructuras de decisión).</b> Cada decisión evalúa una expresión booleana con "
  "<i>operadores relacionales</i> (<font face='Courier'>&lt;=</font>, <font face='Courier'>&gt;</font>, "
  "<font face='Courier'>==</font>) y elige entre dos caminos, igual que el símbolo <i>selection</i> del "
  "diagrama de flujo. La clasificación del día depende del ocio digital: hasta 240 minutos es "
  "<i>Saludable</i>, hasta 360 es <i>Atención</i> y más es <i>Excesivo</i>. El operador lógico "
  "<font face='Courier'>not</font> aparece en la validación (<font face='Courier'>not texto.isdigit()</font>) "
  "y al separar el uso productivo del ocio.")
codigo('''
def nivel(minutos_ocio):
    if minutos_ocio <= META_DIARIA:
        return "Saludable"
    if minutos_ocio <= LIMITE_ALTO:
        return "Atención"
    return "Excesivo"
''')
t("<b>Repetitivas (bucles).</b> El menú principal es un bucle <font face='Courier'>while</font>, que "
  "comprueba su condición al inicio, y termina con el alterador <font face='Courier'>break</font> cuando el "
  "usuario elige salir. La función <font face='Courier'>pedir()</font> usa otro bucle "
  "para repetir la pregunta mientras el dato no sea válido, y los totales se calculan recorriendo la "
  "lista de registros con <font face='Courier'>for</font>, que repite el cuerpo una vez por cada elemento.")
codigo('''
def pedir(mensaje, validador):
    while True:
        valor, error = validador(input(mensaje))
        if valor is not None:
            return valor
        print("  ✗", error)
''')
t("<b>Estructuras de datos.</b> Una <i>tupla</i> guarda las categorías: es inmutable, así que nadie puede "
  "agregar ni borrar categorías mientras el programa corre. Una <i>lista</i>, que sí es mutable, guarda los "
  "registros y crece con <font face='Courier'>append</font> al registrar un día nuevo. Cada registro es un "
  "<i>diccionario</i> cuyos elementos se identifican por una <i>key</i> (la fecha y los minutos por "
  "categoría).")
codigo('''
CATEGORIAS = ("Redes sociales", "Videos y streaming", "Juegos",
              "Estudio y trabajo", "Mensajería", "Otros")
registro = {"fecha": "2026-12-01",
            "minutos": {"Redes sociales": 120, "Juegos": 80, ...}}
''')
t("<b>Funciones.</b> Cada regla se define una vez y se invoca las veces que haga falta, lo que reutiliza el "
  "código. Tienen parámetros, y alguno con valor por defecto, como "
  "<font face='Courier'>ultimos_dias(registros, cantidad=7)</font>. Cada una es pequeña y con una sola responsabilidad "
  "(<font face='Courier'>validar_minutos</font>, <font face='Courier'>total_dia</font>, "
  "<font face='Courier'>ocio_dia</font>, <font face='Courier'>resumen</font>, "
  "<font face='Courier'>tendencia</font>, <font face='Courier'>recomendaciones</font>), lo que permite "
  "probarlas por separado.")
t("5.3 Validación de entradas", H2)
t("El programa no confía en lo que escribe el usuario: rechaza letras donde van números, minutos "
  "negativos o mayores que 1440 (los que tiene un día), fechas con formato incorrecto y fechas futuras. "
  "Si el archivo de datos está dañado, el sistema arranca con una lista vacía en vez de fallar.")

# ---------- 6 Resultados ----------
t("6. Resultados", H1)
t("6.1 Pruebas automáticas", H2)
t("Se ejecutó <font face='Courier'>python3 pruebas.py</font>. Las 20 comprobaciones pasaron y el "
  "programa imprimió: <i>Todas las pruebas pasaron ✔</i>. Cubren validación de minutos y fechas, "
  "cálculo de totales, clasificación en los tres niveles, reemplazo de un día repetido, orden por "
  "fecha, resumen, tendencia, recomendaciones y formato de horas.")
t("6.2 Ejecución con datos de ejemplo", H2)
t("Se registraron cuatro días con datos inventados para la demostración (no corresponden a una "
  "persona real) y se pidió el análisis. En el cuarto día se escribió «abc» como minutos y el programa "
  "volvió a preguntar, como se esperaba.")
codigo('''
Fecha        Total        Ocio         Nivel
2026-12-01   9 h 20 min   6 h 00 min   Atención
2026-12-02   10 h 20 min  8 h 40 min   Excesivo
2026-12-03   9 h 55 min   5 h 55 min   Atención
2026-12-04   8 h 00 min   5 h 30 min   Atención

--- Análisis de 4 día(s) ---
Promedio diario: 9 h 24 min (ocio: 6 h 31 min)
Nivel general: Excesivo | Tendencia: baja
Recomendaciones:
  • Tu ocio digital supera la meta de 240 minutos al día.
  • Tu mayor consumo es «Redes sociales». Fija un límite diario y desactiva las notificaciones.
  • Tuviste 1 día(s) con uso excesivo; programa pausas y desconexión.
''')
t("6.3 Análisis de los resultados", H2)
t("El sistema cumple los cuatro objetivos planteados: registra por categoría, clasifica el día, "
  "calcula la tendencia y recomienda según la categoría dominante. Un resultado útil del análisis es que "
  "el promedio general puede ser «Excesivo» aunque la tendencia sea a la baja: el programa distingue "
  "<i>dónde está</i> la persona de <i>hacia dónde va</i>.")

# ---------- 7 Relación con la asignatura ----------
t("7. Relación con los contenidos de la asignatura", H1)
tabla([["Contenido", "Dónde aparece en el proyecto"],
       ["Resolución de problemas y entorno de programación", "Problema definido antes de programar; Python, "
                                                            "terminal y GitHub como entorno de trabajo"],
       ["Manejo de datos", "Entradas del usuario convertidas y validadas (enteros, fechas), guardado y lectura "
                           "en JSON"],
       ["Algoritmos y diagramas de flujo", "Diagrama de flujo en RAPTOR y casos de uso previos al código"],
       ["Estructuras de decisión y operadores", "<font face='Courier'>nivel()</font>, validaciones y menú con "
                                    "<font face='Courier'>if/elif</font>, operadores relacionales y <font face='Courier'>not</font>"],
       ["Bucles y alteradores", "Menú con <font face='Courier'>while</font> y <font face='Courier'>break</font>, "
                            "reintento de entradas y recorridos con <font face='Courier'>for</font>"],
       ["Tuplas, listas y diccionarios", "Categorías (tupla inmutable), registros (lista mutable con "
                                        "<font face='Courier'>append</font>) y minutos (diccionario por key)"],
       ["Funciones y parámetros", "Reglas en funciones reutilizables, con parámetros y valor por defecto"],
       ["Organización y herramientas", "Tres capas, pruebas automáticas, Python y control de versiones "
                                       "en GitHub"]], [5, 11.5])

# ---------- 8 Reflexión ----------
t("8. Reflexión sobre el impacto de la tecnología", H1)
t("La tecnología no es buena ni mala en sí misma: depende del uso. Las mismas pantallas que permiten "
  "estudiar a distancia, como en esta carrera, también compiten por la atención. Lo que este proyecto "
  "muestra es que una solución informática puede ayudar a <b>hacer visible</b> lo que normalmente pasa "
  "desapercibido, y que hacerlo visible es el primer paso para decidir.")
t("También deja una lección sobre quién programa. Quien diseña un sistema decide qué mide y qué "
  "recomienda. En este caso la meta de 240 minutos de ocio al día es un valor que elegí como punto de "
  "partida razonable, no una verdad científica; por eso está en una constante que cualquiera puede "
  "cambiar. Diseñar software implica asumir esa responsabilidad y ser transparente con ella.")
t("Mirando hacia adelante, soluciones como esta podrían conectarse con la información que ya "
  "registran los teléfonos para no depender de que la persona escriba sus minutos, siempre que se "
  "proteja su privacidad y los datos se queden bajo su control.")

# ---------- 9 Limitaciones ----------
t("9. Implicaciones y limitaciones", H1)
tabla([["Limitación", "Implicación", "Mejora posible"],
       ["Los minutos los escribe el usuario", "Pueden ser inexactos u olvidarse", "Leer el uso desde el "
                                                                              "sistema del teléfono"],
       ["Meta fija de 240 y 360 minutos", "No considera edad, profesión ni contexto", "Permitir que cada "
                                                                                        "persona configure su meta"],
       ["Interfaz de consola", "Menos atractiva para quien no usa terminal", "Interfaz gráfica o "
                                                                              "aplicación móvil"],
       ["Un solo usuario y datos locales", "No hay comparación ni respaldo", "Respaldo opcional y cifrado "
                                                                              "del archivo"],
       ["Ocio = todo menos estudio y trabajo", "Un video educativo cuenta como ocio", "Dejar marcar cada "
                                                                                     "registro como productivo"],
       ["Es una herramienta de apoyo", "No diagnostica ni reemplaza a un profesional",
        "Aclararlo en el programa y sugerir ayuda si el uso es muy alto"]], [4.6, 5.4, 6.5])

# ---------- 10 Conclusiones ----------
t("10. Conclusiones", H1)
t("El proyecto integra las estructuras vistas en las cuatro unidades en un programa que funciona, está "
  "organizado en capas, tiene pruebas automáticas y resuelve una necesidad concreta. Las decisiones de "
  "diseño (separar las reglas de la pantalla, validar todo lo que entra, no asumir que el archivo de datos "
  "existe) son las que hacen que el código se pueda probar y mantener. Las limitaciones están "
  "identificadas y ordenadas para guiar una próxima versión.")

# ---------- Referencias ----------
t("Referencias", H1)
t("Universidad Internacional del Ecuador. (2026). <i>Lógica de Programación</i> [Material del curso]. "
  "Plataforma Canvas.")
t("Python Software Foundation. (2026). <i>The Python tutorial</i>. https://docs.python.org/3/tutorial/")
t("Carlisle, M. C., Wilson, T. A., Humphries, J. W., &amp; Hadfield, S. M. (2005). RAPTOR: A visual "
  "programming environment for teaching algorithmic problem solving. <i>ACM SIGCSE Bulletin, 37</i>(1), "
  "176–180.")

t("Repositorio del proyecto", H1)
t("El código, los diagramas, este documento, la presentación y el video están en GitHub:")
t("<a href='https://github.com/dannybalarezoarias-crypto/bienestar-digital-logica' color='#1F4FD8'><u>https://github.com/dannybalarezoarias-crypto/bienestar-digital-logica</u></a>")


def pie(c, doc):
    c.setFont("Helvetica", 8.5)
    c.setFillColor(colors.HexColor("#5A6472"))
    c.drawString(2.2 * cm, 1.1 * cm, "Danny Balarezo · Lógica de Programación · Proyecto integrador")
    c.drawRightString(A4[0] - 2.2 * cm, 1.1 * cm, str(doc.page))


doc = SimpleDocTemplate(os.path.join(AQUI, "Proyecto_Integrador_BienestarDigital.pdf"), pagesize=A4,
                        leftMargin=2.2 * cm, rightMargin=2.2 * cm, topMargin=2.2 * cm,
                        bottomMargin=2 * cm, title="Proyecto integrador — Bienestar Digital",
                        author="Danny Balarezo")
doc.build(h, onFirstPage=lambda c, d: None, onLaterPages=pie)
print("ok")
