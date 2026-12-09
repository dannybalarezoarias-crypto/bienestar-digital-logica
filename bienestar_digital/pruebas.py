"""Pruebas automáticas de la capa de lógica. Ejecutar:  python3 pruebas.py"""
import datetime
import logica


def reg(fecha, **kw):
    base = {c: 0 for c in logica.categorias()}
    base.update({k.replace("_", " "): v for k, v in kw.items()})
    return logica.nuevo_registro(fecha, base)


def run():
    assert logica.validar_minutos("90") == (90, "")
    assert logica.validar_minutos("-5")[0] is None
    assert logica.validar_minutos("abc")[0] is None
    assert logica.validar_minutos("1441")[0] is None
    assert logica.validar_fecha("")[0] == datetime.date.today().isoformat()
    assert logica.validar_fecha("2026-13-40")[0] is None
    assert logica.validar_fecha("2999-01-01")[0] is None
    r = reg("2026-12-01", Redes_sociales=100, Estudio_y_trabajo=200, Juegos=50)
    assert logica.total_dia(r) == 350
    assert logica.ocio_dia(r) == 150
    assert logica.nivel(150) == "Saludable"
    assert logica.nivel(300) == "Atención"
    assert logica.nivel(400) == "Excesivo"
    lista = []
    logica.agregar(lista, reg("2026-12-02", Juegos=10))
    logica.agregar(lista, reg("2026-12-01", Juegos=20))
    logica.agregar(lista, reg("2026-12-02", Juegos=99))
    assert [x["fecha"] for x in lista] == ["2026-12-01", "2026-12-02"]
    assert lista[1]["minutos"]["Juegos"] == 99
    assert logica.resumen([]) is None
    est = logica.resumen([reg("2026-12-01", Juegos=500), reg("2026-12-02", Juegos=100)])
    assert est["dias_excesivos"] == 1 and est["mayor"] == "Juegos" and est["promedio"] == 300
    assert logica.tendencia([reg("2026-12-0%d" % i, Juegos=100) for i in range(1, 3)]) == "sin datos suficientes"
    sube = [reg("2026-12-0%d" % i, Juegos=m) for i, m in enumerate([60, 60, 200, 200], 1)]
    assert logica.tendencia(sube) == "sube"
    assert logica.recomendaciones(est)
    assert logica.horas_texto(125) == "2 h 05 min"
    print("Todas las pruebas pasaron ✔")


if __name__ == "__main__":
    run()
