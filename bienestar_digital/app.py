"""Capa de presentación: solo muestra datos y pide entradas. Las reglas están en logica.py."""
import logica
import datos

MENU = """
=== BIENESTAR DIGITAL ===
1. Registrar un día
2. Ver historial
3. Ver análisis y recomendaciones
4. Borrar todos los registros
5. Salir
"""


def pedir(mensaje, validador):
    """Repite la pregunta hasta que el validador acepte la entrada."""
    while True:
        valor, error = validador(input(mensaje))
        if valor is not None:
            return valor
        print("  ✗", error)


def registrar(registros):
    fecha = pedir("Fecha (AAAA-MM-DD, vacío = hoy): ", logica.validar_fecha)
    minutos = {}
    print("Minutos de uso por categoría:")
    for categoria in logica.categorias():
        minutos[categoria] = pedir("  %s: " % categoria, logica.validar_minutos)
    registro = logica.nuevo_registro(fecha, minutos)
    logica.agregar(registros, registro)
    datos.guardar(registros)
    ocio = logica.ocio_dia(registro)
    print("\n✓ Guardado. Total: %s | Ocio: %s | Nivel: %s"
          % (logica.horas_texto(logica.total_dia(registro)), logica.horas_texto(ocio),
             logica.nivel(ocio)))


def historial(registros):
    if not registros:
        print("Aún no hay registros.")
        return
    print("\n%-12s %-12s %-12s %s" % ("Fecha", "Total", "Ocio", "Nivel"))
    for r in logica.ultimos_dias(registros, 14):
        ocio = logica.ocio_dia(r)
        print("%-12s %-12s %-12s %s" % (r["fecha"], logica.horas_texto(logica.total_dia(r)),
                                        logica.horas_texto(ocio), logica.nivel(ocio)))


def analisis(registros):
    est = logica.resumen(registros)
    if est is None:
        print("Aún no hay registros para analizar.")
        return
    print("\n--- Análisis de %d día(s) ---" % est["dias"])
    print("Promedio diario: %s (ocio: %s)" % (logica.horas_texto(est["promedio"]),
                                              logica.horas_texto(est["promedio_ocio"])))
    print("Nivel general: %s | Tendencia: %s" % (est["nivel"], logica.tendencia(registros)))
    print("Minutos por categoría:")
    for categoria, minutos in est["por_categoria"].items():
        barra = "█" * (minutos * 30 // max(est["total"], 1))
        print("  %-20s %5d %s" % (categoria, minutos, barra))
    print("Recomendaciones:")
    for consejo in logica.recomendaciones(est):
        print("  •", consejo)


def principal():
    registros = datos.cargar()
    while True:
        print(MENU)
        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            registrar(registros)
        elif opcion == "2":
            historial(registros)
        elif opcion == "3":
            analisis(registros)
        elif opcion == "4":
            if input("¿Seguro? Escribe SI para borrar: ").strip().upper() == "SI":
                registros.clear()
                datos.guardar(registros)
                print("Registros borrados.")
        elif opcion == "5":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    principal()
