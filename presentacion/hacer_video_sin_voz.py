"""Video demostrativo: diapositivas + terminal real + voz sintética (macOS say) -> mp4."""
import os, subprocess, sys, tempfile, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bienestar_digital"))
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
W, H = 1280, 720
AZUL, SUAVE, GRIS = (31, 42, 68), (232, 237, 247), (90, 100, 114)
ARIAL = "/System/Library/Fonts/Supplemental/Arial.ttf"
ARIALB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
MONO = "/System/Library/Fonts/Menlo.ttc"
VOZ = "Mónica"


def f(path, n, idx=0):
    return ImageFont.truetype(path, n, index=idx)


def texto_ajustado(d, txt, fuente, x, y, ancho, color, interlinea=1.35):
    for parrafo in txt.split("\n"):
        linea = ""
        for p in parrafo.split():
            prueba = (linea + " " + p).strip()
            if d.textlength(prueba, font=fuente) > ancho:
                d.text((x, y), linea, font=fuente, fill=color); y += int(fuente.size * interlinea); linea = p
            else:
                linea = prueba
        d.text((x, y), linea, font=fuente, fill=color); y += int(fuente.size * interlinea)
    return y


def diapositiva(titulo, puntos=None, imagen=None, pie="Bienestar Digital · Proyecto integrador"):
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 18, H], fill=AZUL)
    d.text((60, 40), titulo, font=f(ARIALB, 44), fill=AZUL)
    d.rectangle([60, 105, 220, 109], fill=(31, 42, 68))
    if puntos:
        y = 150
        for p in puntos:
            d.ellipse([64, y + 12, 76, y + 24], fill=AZUL)
            y = texto_ajustado(d, p, f(ARIAL, 30), 95, y, 560 if imagen else 1100, (40, 40, 40)) + 14
    if imagen:
        g = Image.open(imagen).convert("RGB")
        g.thumbnail((560 if puntos else 1120, 440))
        im.paste(g, (W - g.width - 50 if puntos else (W - g.width) // 2, 150))
    d.text((60, H - 45), pie, font=f(ARIAL, 18), fill=GRIS)
    return im


def terminal(texto, titulo="Terminal — python3 app.py"):
    im = Image.new("RGB", (W, H), (22, 26, 36))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 44], fill=(48, 54, 70))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([18 + i * 28, 14, 34 + i * 28, 30], fill=c)
    d.text((W // 2 - 150, 12), titulo, font=f(ARIAL, 18), fill=(190, 195, 210))
    fuente = f(MONO, 20)
    y = 62
    for linea in texto.split("\n"):
        d.text((30, y), linea, font=fuente, fill=(220, 225, 235) if not linea.startswith(("Elige", "Fecha", "  ")) else (160, 230, 160))
        y += 25
    return im


# ---------- Salidas reales del programa ----------
import app, logica, datos, builtins, io, contextlib

datos.ARCHIVO = os.path.join(tempfile.mkdtemp(), "demo.json")
ENTRADAS = ["1", "2026-12-01", "120", "90", "80", "200", "60", "10",
            "1", "2026-12-02", "300", "120", "60", "100", "40", "0",
            "1", "2026-12-03", "200", "100", "30", "240", "20", "5",
            "1", "2026-12-04", "abc", "150", "90", "40", "150", "50", "0",
            "2", "3", "5"]
buf = io.StringIO()


def entrada(msg=""):
    v = ENTRADAS.pop(0)
    print(msg + v)
    return v


builtins.input = entrada
with contextlib.redirect_stdout(buf):
    app.principal()
salida = buf.getvalue().split("\n")


def tramo(ini_txt, fin_txt, maxl=24):
    i = next(k for k, l in enumerate(salida) if ini_txt in l)
    j = next(k for k, l in enumerate(salida) if fin_txt in l and k > i)
    return "\n".join(salida[i:j + 1][:maxl])


reg = "\n".join(l for l in salida if l)[:0]
lin = [l for l in salida if l.startswith(("Elige una opción: 1", "Fecha", "  Redes", "  Videos", "  Juegos", "  Estudio", "  Mensaj", "  Otros", "✓"))]
cortado, vistos = [], 0
for l in lin:
    cortado.append(l)
    if l.startswith("✓"):
        vistos += 1
        if vistos == 2:
            break
panel_registro = "=== BIENESTAR DIGITAL ===\n1. Registrar un día  2. Historial  3. Análisis  4. Borrar  5. Salir\n" + "\n".join(cortado)
idx_abc = next(k for k, l in enumerate(salida) if "abc" in l)
panel_validacion = "\n".join(salida[idx_abc - 3: idx_abc + 4])
panel_hist = tramo("Fecha        Total", "2026-12-04")
panel_ana = tramo("--- Análisis", "Tuviste", 30)

# ---------- Escenas ----------
ESCENAS = [
 (diapositiva("Bienestar Digital", ["Proyecto integrador de Lógica de Programación", "Danny Balarezo · UIDE · Ingeniería en Inteligencia Artificial"]),
  "Hola, soy Danny Balarezo. Les presento Bienestar Digital, mi proyecto integrador de Lógica de Programación sobre el impacto de las nuevas tecnologías en la sociedad."),
 (diapositiva("El problema", ["Las pantallas ocupan buena parte del día y casi nadie sabe cuánto tiempo dedica a cada tipo de uso.", "Sin un dato concreto es difícil saber si el uso es equilibrado o excesivo.", "El sistema registra, clasifica y recomienda."]),
  "El problema es que muchas personas no saben cuánto tiempo dedican a cada tipo de uso digital. Sin un dato concreto, es difícil decidir si el uso es equilibrado. Mi programa registra ese tiempo, lo clasifica y da recomendaciones."),
 (diapositiva("Diseño: casos de uso", imagen=os.path.join(RAIZ, "diagramas", "casos_de_uso.png")),
  "El único actor es el usuario. Puede registrar un día, y esa acción incluye validar los datos, ver el historial, ver el análisis con recomendaciones y borrar los registros."),
 (diapositiva("Diseño: diagrama de flujo en RAPTOR", imagen=os.path.join(RAIZ, "diagramas", "flujo_raptor.jpg")),
  "Este es el diagrama de flujo que hice en RAPTOR. Un bucle muestra el menú y lee la opción. Una cadena de decisiones lleva a registrar, ver el historial, ver el análisis o borrar. El bucle termina cuando el usuario elige la opción cinco."),
 (diapositiva("Arquitectura de tres capas", imagen=os.path.join(RAIZ, "diagramas", "arquitectura.png")),
  "El código está en tres capas. La presentación muestra y pide datos. La lógica contiene las reglas y no usa print ni input. Y los datos guardan la información en un archivo. Cada capa solo habla con la contigua."),
 (diapositiva("Estructuras aplicadas", ["Estructuras de decisión: if/elif con operadores relacionales para clasificar el día", "Bucles: while con break en el menú y for para recorrer registros", "Tupla (inmutable), lista (mutable, append) y diccionario (key)", "Funciones reutilizables, con parámetros y valor por defecto"]),
  "Aplico estructuras de decisión con operadores relacionales para clasificar cada día. Uso un bucle while con break para el menú, y un for para recorrer los registros. Uso una tupla inmutable para las categorías, una lista mutable con append para los registros, y diccionarios identificados por key. Y funciones reutilizables, con parámetros y valores por defecto."),
 (terminal(panel_registro), "Ahora la demostración con datos de ejemplo. Elijo registrar un día, escribo la fecha y los minutos de cada categoría. El programa guarda y muestra el total, el ocio y el nivel del día."),
 (terminal(panel_validacion), "Si escribo algo inválido, como letras en lugar de minutos, el programa no falla: explica el error y vuelve a preguntar."),
 (terminal(panel_hist, "Terminal — Ver historial"), "En el historial veo cada día con su total, su ocio y su nivel. Aquí el segundo día fue excesivo."),
 (terminal(panel_ana, "Terminal — Análisis y recomendaciones"), "Y en el análisis, el programa calcula el promedio, el nivel general y la tendencia, muestra los minutos por categoría y da recomendaciones según la categoría con más uso."),
 (diapositiva("Pruebas automáticas", ["20 comprobaciones sobre la capa de lógica", "Validación, totales, niveles, orden, tendencia y recomendaciones", "Resultado: todas las pruebas pasaron"]),
  "Para comprobar que las reglas funcionan, escribí veinte pruebas automáticas sobre la capa de lógica. Todas pasaron."),
 (diapositiva("Limitaciones y proyección", ["Los minutos los escribe el usuario", "Las metas son fijas: deberían poder configurarse", "Futuro: interfaz gráfica y lectura automática del uso, cuidando la privacidad"]),
  "Como limitaciones, los minutos los escribe el usuario y las metas son fijas. En el futuro se podría tener una interfaz gráfica y leer el uso automáticamente, siempre protegiendo la privacidad."),
 (diapositiva("Reflexión", ["La tecnología no es buena ni mala: depende del uso.", "Una solución informática puede hacer visible lo que pasa desapercibido.", "Gracias"]),
  "Mi reflexión es que la tecnología no es buena ni mala: depende del uso. Una solución informática puede hacer visible lo que pasa desapercibido, y eso es el primer paso para decidir. Gracias por su atención."),
]

# ---------- Render SIN VOZ con subtítulos ----------
import re
ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
tmp = tempfile.mkdtemp()
FACTOR = 1.2  # margen para que el usuario hable con calma


def subtitulada(img, texto):
    im = img.copy(); d = ImageDraw.Draw(im)
    fu = f(ARIALB, 30)
    lineas, linea = [], ""
    for p in texto.split():
        t = (linea + " " + p).strip()
        if d.textlength(t, font=fu) > W - 140:
            lineas.append(linea); linea = p
        else:
            linea = t
    lineas.append(linea)
    alto = len(lineas) * 40 + 24
    d.rectangle([0, H - alto - 20, W, H], fill=(0, 0, 0))
    for k, l in enumerate(lineas):
        d.text(((W - d.textlength(l, font=fu)) / 2, H - alto - 8 + k * 40), l, font=fu, fill="white")
    return im


def srt_t(x):
    h, m, s = int(x // 3600), int(x % 3600 // 60), x % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


clips, srt, guion, t0 = [], [], [], 0.0
n = 0
for i, (img, narr) in enumerate(ESCENAS):
    aiff = os.path.join(tmp, f"{i}.aiff")
    subprocess.run(["say", "-v", VOZ, "-r", "170", "-o", aiff, narr], check=True)
    r = subprocess.run([ffmpeg, "-i", aiff], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r)
    dur = (int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])) * FACTOR + 0.8
    frases = re.split(r"(?<=[.!?])\s+", narr.strip())
    total = sum(len(x) for x in frases)
    guion.append(f"[{srt_t(t0)[:8]}] Escena {i+1}\n{narr}\n")
    for fr in frases:
        d_f = dur * len(fr) / total
        png, mp4 = os.path.join(tmp, f"c{n}.png"), os.path.join(tmp, f"c{n}.mp4")
        subtitulada(img, fr).save(png)
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-loop", "1", "-t", f"{d_f:.2f}", "-i", png, "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", "-r", "24", "-an", mp4], check=True)
        clips.append(mp4)
        srt.append(f"{n+1}\n{srt_t(t0)} --> {srt_t(t0 + d_f)}\n{fr}\n")
        t0 += d_f; n += 1
lista = os.path.join(tmp, "lista.txt")
open(lista, "w").write("".join(f"file '{c}'\n" for c in clips))
salida_mp4 = os.path.join(AQUI, "Video_SIN_VOZ_con_subtitulos.mp4")
subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", salida_mp4], check=True)
open(os.path.join(AQUI, "Video_SIN_VOZ_subtitulos.srt"), "w").write("\n".join(srt))
open(os.path.join(AQUI, "Guion_para_narrar.txt"), "w").write("\n".join(guion))
print(salida_mp4, round(t0))
