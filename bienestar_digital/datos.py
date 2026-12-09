"""Capa de datos: catálogo fijo y archivo JSON donde se guardan los registros."""
import json
import os

ARCHIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "registros.json")

# Tupla: no cambia mientras el programa corre.
CATEGORIAS = ("Redes sociales", "Videos y streaming", "Juegos", "Estudio y trabajo",
              "Mensajería", "Otros")

# Diccionario: categoría -> ¿se considera de uso productivo?
PRODUCTIVAS = {"Redes sociales": False, "Videos y streaming": False, "Juegos": False,
               "Estudio y trabajo": True, "Mensajería": False, "Otros": False}

CONSEJOS = {
    "Redes sociales": "Fija un límite diario y desactiva las notificaciones.",
    "Videos y streaming": "Evita ver videos antes de dormir; usa temporizador.",
    "Juegos": "Juega después de cumplir tus tareas y haz pausas cada hora.",
    "Mensajería": "Responde en bloques de tiempo en vez de revisar a cada rato.",
    "Otros": "Revisa qué apps ocupan tu tiempo y elimina las que no uses.",
}


def cargar():
    """Lista de registros guardados (cada uno es un diccionario)."""
    if not os.path.exists(ARCHIVO):
        return []
    try:
        with open(ARCHIVO, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def guardar(registros):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(registros, f, ensure_ascii=False, indent=2)
