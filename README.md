# Bienestar Digital

**Proyecto integrador — Lógica de Programación (UIDE)**
**Tema:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas.

## Integrantes
- Danny Balarezo — Ingeniería en Inteligencia Artificial

## Fecha
Diciembre de 2026

## Objetivo del sistema
Ayudar a una persona a ser consciente de cuánto tiempo pasa frente a las pantallas. El programa registra los minutos de uso por categoría (redes sociales, videos, juegos, estudio y trabajo, mensajería y otros), clasifica cada día como *Saludable*, *Atención* o *Excesivo*, muestra la tendencia y da recomendaciones.

## Funcionalidades
1. **Registrar un día:** fecha y minutos por categoría, con validación de las entradas.
2. **Ver historial:** tabla de los últimos 14 días con total, ocio y nivel.
3. **Ver análisis y recomendaciones:** promedio diario, nivel general, tendencia (sube, baja o estable), minutos por categoría con barras y consejos según el uso.
4. **Borrar registros:** con confirmación.
5. **Guardado automático** en `registros.json`.

## Estructura del repositorio
```
bienestar_digital/   código: app.py (presentación), logica.py (reglas), datos.py (datos), pruebas.py
diagramas/           casos de uso, arquitectura y diagrama de flujo en RAPTOR (.rap y .jpg)
documento/           documento del proyecto (PDF)
presentacion/        presentación final y video demostrativo
```

## Cómo ejecutarlo
Requiere Python 3.10 o superior.
```bash
cd bienestar_digital
python3 app.py        # programa
python3 pruebas.py    # pruebas automáticas
```

## Arquitectura (tres capas)
- **Presentación (`app.py`):** menú, entradas y mensajes. No contiene reglas.
- **Lógica (`logica.py`):** validar, calcular, clasificar y recomendar. No usa `print` ni `input`.
- **Datos (`datos.py`):** catálogo de categorías y archivo JSON.

Cada capa solo habla con la contigua: `app.py` usa `logica.py` y `datos.py` solo para cargar y guardar.

## Contenidos de la asignatura aplicados
Condicionales (`if/elif/else`), bucles (`while`, `for`), tuplas (catálogo de categorías), listas (registros), diccionarios (minutos por categoría), funciones, validación de entradas y manejo de archivos.
