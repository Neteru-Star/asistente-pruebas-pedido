import pytest

from asistente.revisiones import (
    PropuestaSinDescripcionError,
    PruebasSinDecidirError,
    decidir,
    pruebas_para_enviar,
)

# ---------------------------------------------------------------------------
# decidir(explicacion, decision)  —  C-01 a C-12
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("explicacion", "decision", "esperado"),
    [
        # C-01 partición válida: aceptada con frase
        ("rechaza pedido cuando cantidad > stock", "aceptada", "aceptada"),
        # C-02 partición válida: editada con frase
        ("aplica volumen y luego cupón", "editada", "editada"),
        # C-03 partición válida: descartada con frase
        ("verifica el redondeo", "descartada", "descartada"),
        # C-04 partición válida: descartada sin frase
        ("", "descartada", "descartada"),
        # C-09 límite: primer valor válido de la frase, un carácter
        ("x", "aceptada", "aceptada"),
    ],
)
def test_decidir_devuelve_la_decision_cuando_es_valida(explicacion, decision, esperado):
    assert decidir(explicacion, decision) == esperado


@pytest.mark.parametrize(
    ("explicacion", "decision"),
    [
        # C-05 partición inválida: aceptada sin frase
        ("", "aceptada"),
        # C-06 partición inválida: editada sin frase
        ("", "editada"),
        # C-07 partición inválida: frase con solo espacios
        ("   ", "aceptada"),
        # C-08 límite: último valor inválido de la frase, un espacio
        (" ", "aceptada"),
    ],
)
def test_decidir_rechaza_aceptar_o_editar_una_prueba_sin_frase(explicacion, decision):
    with pytest.raises(PropuestaSinDescripcionError):
        decidir(explicacion, decision)


@pytest.mark.parametrize(
    "decision",
    [
        # C-10 partición inválida: estado que no es decisión
        "pendiente",
        # C-11 partición inválida: decisión con mayúscula
        "Aceptada",
        # C-12 partición inválida: decisión vacía
        "",
    ],
)
def test_decidir_rechaza_una_decision_que_no_es_valida(decision):
    with pytest.raises(ValueError):
        decidir("frase", decision)


# ---------------------------------------------------------------------------
# pruebas_para_enviar(decisiones)  —  C-13 a C-22
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("decisiones", "esperado"),
    [
        # C-13 partición válida: todas decididas, mezcla (HU-06 esc. 1)
        (["aceptada"] * 7 + ["editada"] + ["descartada"] * 2, 8),
        # C-14 partición válida: todas descartadas
        (["descartada"] * 3, 0),
        # C-15 límite: propuesta vacía
        ([], 0),
        # C-16 límite: primer valor que entra, una sola
        (["aceptada"], 1),
        # C-17 límite: una editada, ninguna aceptada
        (["editada", "descartada"], 1),
    ],
)
def test_pruebas_para_enviar_cuenta_aceptadas_y_editadas(decisiones, esperado):
    assert pruebas_para_enviar(decisiones) == esperado


@pytest.mark.parametrize(
    ("decisiones", "mensaje"),
    [
        # C-18 partición inválida: con pendientes (HU-06 esc. 2)
        (["aceptada"] * 6 + ["descartada"] + ["pendiente"] * 3, "Faltan 3 pruebas por decidir"),
        # C-19 límite: primer valor con pendientes, una (singular)
        (["aceptada", "aceptada", "pendiente"], "Falta 1 prueba por decidir"),
        # C-20 límite: segundo valor, dos pendientes (plural)
        (["pendiente", "pendiente"], "Faltan 2 pruebas por decidir"),
    ],
)
def test_pruebas_para_enviar_no_envia_si_faltan_pruebas_por_decidir(decisiones, mensaje):
    with pytest.raises(PruebasSinDecidirError, match=mensaje):
        pruebas_para_enviar(decisiones)


@pytest.mark.parametrize(
    "decisiones",
    [
        # C-21 partición inválida: estado desconocido
        ["aceptada", "aprobada"],
        # C-22 partición inválida: estado desconocido junto a una pendiente (gana ValueError)
        ["pendiente", "aprobada"],
    ],
)
def test_pruebas_para_enviar_rechaza_un_estado_desconocido(decisiones):
    with pytest.raises(ValueError) as error:
        pruebas_para_enviar(decisiones)
    # C-22: el estado desconocido gana sobre la pendiente, así que no debe ser PruebasSinDecidirError
    assert not isinstance(error.value, PruebasSinDecidirError)


# ---------------------------------------------------------------------------
# Datos sintéticos de la papelería de Neiva (fixtures de conftest.py)
# ---------------------------------------------------------------------------


def test_propuestas_de_la_papeleria_dejan_cinco_pruebas_en_la_suite(propuestas_papeleria):
    # 4 aceptadas + 1 editada = 5; las 3 descartadas (2 de ellas sin frase) no entran
    decisiones = [decidir(p["explicacion"], p["decision"]) for p in propuestas_papeleria]
    assert pruebas_para_enviar(decisiones) == 5


def test_propuestas_de_la_papeleria_conservan_cada_decision(propuestas_papeleria):
    decisiones = [decidir(p["explicacion"], p["decision"]) for p in propuestas_papeleria]
    assert decisiones == [
        "aceptada",
        "aceptada",
        "editada",
        "aceptada",
        "aceptada",
        "descartada",
        "descartada",
        "descartada",
    ]


def test_propuesta_de_la_papeleria_sin_frase_no_se_puede_aceptar_ni_editar(
    propuestas_sin_frase_aceptadas,
):
    for propuesta in propuestas_sin_frase_aceptadas:
        with pytest.raises(PropuestaSinDescripcionError):
            decidir(propuesta["explicacion"], propuesta["decision"])
