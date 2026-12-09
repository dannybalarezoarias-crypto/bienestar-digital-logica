"""Capa de lógica: reglas del programa. Aquí no hay print() ni input()."""
import datetime

import datos

META_DIARIA = 240          # minutos de ocio digital recomendados al día
LIMITE_ALTO = 360          # desde aquí el uso se considera excesivo


def categorias():
    return list(datos.CATEGORIAS)


def validar_minutos(texto):
    """Devuelve (minutos, "") si el texto es válido o (None, motivo) si no."""
    texto = texto.strip()
    if not texto.isdigit():
        return None, "Escribe un número entero de minutos (0 o más)."
    minutos = int(texto)
    if minutos > 1440:
        return None, "Un día solo tiene 1440 minutos."
    return minutos, ""


def validar_fecha(texto):
    """Devuelve (fecha_iso, "") o (None, motivo). Vacío significa hoy."""
    texto = texto.strip()
    if texto == "":
        return datetime.date.today().isoformat(), ""
    try:
        fecha = datetime.date.fromisoformat(texto)
    except ValueError:
        return None, "Usa el formato AAAA-MM-DD, por ejemplo 2026-12-08."
    if fecha > datetime.date.today():
        return None, "No puedes registrar días futuros."
    return fecha.isoformat(), ""


def nuevo_registro(fecha, minutos_por_categoria):
    """Un registro es un diccionario: fecha y minutos de cada categoría."""
    return {"fecha": fecha, "minutos": dict(minutos_por_categoria)}


def agregar(registros, registro):
    """Si ya existía esa fecha la reemplaza; si no, la agrega. Mantiene el orden."""
    for i, r in enumerate(registros):
        if r["fecha"] == registro["fecha"]:
            registros[i] = registro
            break
    else:
        registros.append(registro)
    registros.sort(key=lambda r: r["fecha"])
    return registros


def total_dia(registro):
    total = 0
    for minutos in registro["minutos"].values():
        total += minutos
    return total


def ocio_dia(registro):
    """Minutos de uso no productivo (todo menos estudio y trabajo)."""
    ocio = 0
    for categoria, minutos in registro["minutos"].items():
        if not datos.PRODUCTIVAS.get(categoria, False):
            ocio += minutos
    return ocio


def nivel(minutos_ocio):
    """Clasifica el día según el ocio digital."""
    if minutos_ocio <= META_DIARIA:
        return "Saludable"
    if minutos_ocio <= LIMITE_ALTO:
        return "Atención"
    return "Excesivo"


def ultimos_dias(registros, cantidad=7):
    return registros[-cantidad:]


def resumen(registros):
    """Estadísticas de la lista de registros. Devuelve None si está vacía."""
    if not registros:
        return None
    por_categoria = {c: 0 for c in datos.CATEGORIAS}
    total = 0
    dias_excesivos = 0
    for r in registros:
        total += total_dia(r)
        if nivel(ocio_dia(r)) == "Excesivo":
            dias_excesivos += 1
        for c, m in r["minutos"].items():
            por_categoria[c] = por_categoria.get(c, 0) + m
    mayor = max(por_categoria, key=por_categoria.get)
    ocio_total = sum(ocio_dia(r) for r in registros)
    return {"dias": len(registros), "total": total,
            "promedio": round(total / len(registros)),
            "promedio_ocio": round(ocio_total / len(registros)),
            "por_categoria": por_categoria, "mayor": mayor,
            "dias_excesivos": dias_excesivos,
            "nivel": nivel(round(ocio_total / len(registros)))}


def tendencia(registros):
    """Compara la mitad reciente con la anterior: 'sube', 'baja' o 'estable'."""
    if len(registros) < 4:
        return "sin datos suficientes"
    mitad = len(registros) // 2
    antes = sum(ocio_dia(r) for r in registros[:mitad]) / mitad
    despues = sum(ocio_dia(r) for r in registros[mitad:]) / (len(registros) - mitad)
    if despues > antes * 1.1:
        return "sube"
    if despues < antes * 0.9:
        return "baja"
    return "estable"


def recomendaciones(estadisticas):
    """Lista de consejos según el nivel y la categoría con más uso."""
    consejos = []
    if estadisticas["nivel"] == "Saludable":
        consejos.append("Vas bien: mantén tu equilibrio entre pantalla y descanso.")
    else:
        consejos.append("Tu ocio digital supera la meta de %d minutos al día." % META_DIARIA)
    mayor = estadisticas["mayor"]
    if mayor in datos.CONSEJOS:
        consejos.append("Tu mayor consumo es «%s». %s" % (mayor, datos.CONSEJOS[mayor]))
    if estadisticas["dias_excesivos"] > 0:
        consejos.append("Tuviste %d día(s) con uso excesivo; programa pausas y desconexión."
                        % estadisticas["dias_excesivos"])
    return consejos


def horas_texto(minutos):
    horas, resto = divmod(minutos, 60)
    return "%d h %02d min" % (horas, resto)
