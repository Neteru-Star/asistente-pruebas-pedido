import pytest

from asistente.ejecuciones import codigo_salida_ejecucion

# codigo_salida_ejecucion(total, fallidas, cobertura_pct, minima=70)  —  C-23 a C-39


@pytest.mark.parametrize(
    ("total", "fallidas", "cobertura"),
    [
        # C-23 partición válida: todo pasa, cobertura alta (HU-09 esc. 1)
        (20, 0, 85.0),
        # C-26 límite: cobertura igual al mínimo
        (20, 0, 70.0),
        # C-28 límite: cobertura máxima
        (20, 0, 100.0),
        # C-36 límite: una sola prueba que pasa
        (1, 0, 85.0),
    ],
)
def test_integracion_pasa_con_cero_si_todo_pasa_y_cobertura_alcanza_el_minimo(
    total, fallidas, cobertura
):
    assert codigo_salida_ejecucion(total, fallidas, cobertura) == 0


@pytest.mark.parametrize(
    ("total", "fallidas", "cobertura"),
    [
        # C-24 partición válida: fallan pruebas, cobertura alta
        (8, 2, 85.0),
        # C-32 límite: una sola fallida
        (20, 1, 85.0),
        # C-33 límite: todas fallan
        (20, 20, 85.0),
    ],
)
def test_integracion_falla_con_uno_si_alguna_prueba_falla(total, fallidas, cobertura):
    assert codigo_salida_ejecucion(total, fallidas, cobertura) == 1


@pytest.mark.parametrize(
    "cobertura",
    [
        # C-25 partición válida: todo pasa, cobertura baja
        40.0,
        # C-27 límite: último valor bajo el mínimo (no se redondea)
        69.99,
        # C-30 límite: cobertura mínima posible
        0.0,
    ],
)
def test_integracion_falla_con_uno_si_la_cobertura_no_alcanza_el_70(cobertura):
    assert codigo_salida_ejecucion(20, 0, cobertura) == 1


def test_integracion_falla_con_uno_si_la_ejecucion_no_tiene_pruebas():
    # C-35 límite: ejecución sin pruebas
    assert codigo_salida_ejecucion(0, 0, 85.0) == 1


def test_integracion_respeta_un_minimo_de_cobertura_distinto():
    # C-39 partición válida: mínimo distinto, 80
    assert codigo_salida_ejecucion(20, 0, 75.0, minima=80) == 1


@pytest.mark.parametrize(
    ("total", "fallidas", "cobertura"),
    [
        # C-29 límite: primer valor sobre el máximo
        (20, 0, 100.01),
        # C-31 límite: primer valor bajo cero
        (20, 0, -0.01),
        # C-34 límite: una fallida más que el total
        (20, 21, 85.0),
        # C-37 partición inválida: total negativo
        (-1, 0, 85.0),
        # C-38 partición inválida: fallidas negativas
        (20, -1, 85.0),
    ],
)
def test_ejecucion_rechaza_datos_imposibles(total, fallidas, cobertura):
    with pytest.raises(ValueError):
        codigo_salida_ejecucion(total, fallidas, cobertura)


def test_ejecucion_sin_pruebas_con_fallidas_es_imposible():
    # C-48 partición inválida: 0 pruebas y 1 fallida. Agregado porque el error M6 (decidir
    # «sin pruebas» antes de validar) no hacía fallar ninguna prueba.
    with pytest.raises(ValueError):
        codigo_salida_ejecucion(0, 1, 85.0)
