import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
AZ = RGBColor(0x1F, 0x2A, 0x44); GR = RGBColor(0x5A, 0x64, 0x72)
p = Presentation(); p.slide_width, p.slide_height = Inches(13.333), Inches(7.5)
n = [0]
def slide(titulo, puntos=None, img=None):
    s = p.slides.add_slide(p.slide_layouts[6]); n[0] += 1
    bar = s.shapes.add_shape(1, 0, 0, Inches(0.2), p.slide_height); bar.fill.solid(); bar.fill.fore_color.rgb = AZ; bar.line.fill.background()
    tb = s.shapes.add_textbox(Inches(0.6), Inches(0.35), Inches(12), Inches(1)).text_frame
    tb.text = titulo; r = tb.paragraphs[0].runs[0]; r.font.size = Pt(38); r.font.bold = True; r.font.color.rgb = AZ; r.font.name = "Arial"
    if puntos:
        w = Inches(5.8) if img else Inches(12)
        t = s.shapes.add_textbox(Inches(0.7), Inches(1.6), w, Inches(5)).text_frame; t.word_wrap = True
        for i, x in enumerate(puntos):
            para = t.paragraphs[0] if i == 0 else t.add_paragraph()
            para.text = "• " + x; para.space_after = Pt(14)
            para.runs[0].font.size = Pt(24); para.runs[0].font.name = "Arial"
    if img:
        from PIL import Image
        w, h = Image.open(img).size; mw, mh = (5.8, 5) if puntos else (11, 5.2)
        k = min(mw / w, mh / h)
        s.shapes.add_picture(img, Inches(13.333 - 0.5 - w * k) if puntos else Inches((13.333 - w * k) / 2), Inches(1.6), Inches(w * k), Inches(h * k))
    f = s.shapes.add_textbox(Inches(0.6), Inches(6.9), Inches(10), Inches(0.4)).text_frame
    f.text = f"Bienestar Digital · Proyecto integrador · {n[0]}"; f.paragraphs[0].runs[0].font.size = Pt(12); f.paragraphs[0].runs[0].font.color.rgb = GR
D = lambda x: os.path.join(RAIZ, "diagramas", x)
slide("Bienestar Digital", ["Proyecto integrador de Lógica de Programación", "Danny Balarezo · UIDE · Ingeniería en Inteligencia Artificial"])
slide("El problema", ["Las pantallas ocupan buena parte del día y casi nadie sabe cuánto tiempo dedica a cada tipo de uso", "Sin un dato concreto es difícil saber si el uso es equilibrado o excesivo", "El sistema registra, clasifica y recomienda"])
slide("Diseño: casos de uso", img=D("casos_de_uso.png"))
slide("Diseño: diagrama de flujo en RAPTOR", img=D("flujo_raptor.jpg"))
slide("Arquitectura de tres capas", img=D("arquitectura.png"))
slide("Estructuras aplicadas", ["Estructuras de decisión: if/elif con operadores relacionales", "Bucles: while con break en el menú; for para recorrer registros", "Tupla (inmutable), lista (mutable, append) y diccionario (key)", "Funciones reutilizables, con parámetros y valor por defecto"])
slide("Demostración: registrar un día", img=os.path.join(AQUI, "vista_registro.png"))
slide("Demostración: análisis y recomendaciones", img=os.path.join(AQUI, "vista_analisis.png"))
slide("Pruebas automáticas", ["20 comprobaciones sobre la capa de lógica", "Validación, totales, niveles, tendencia y recomendaciones", "Resultado: todas las pruebas pasaron"])
slide("Limitaciones y proyección", ["Los minutos los escribe el usuario", "Las metas son fijas: deberían configurarse", "Futuro: interfaz gráfica y lectura automática del uso, cuidando la privacidad"])
slide("Reflexión", ["La tecnología no es buena ni mala: depende del uso", "Una solución informática puede hacer visible lo que pasa desapercibido", "Gracias"])
p.save(os.path.join(AQUI, "Presentacion_BienestarDigital.pptx")); print("ok")
