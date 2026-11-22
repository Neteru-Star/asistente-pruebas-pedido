"""Datos de prueba sintéticos: propuestas de pruebas para el módulo de pedidos de una papelería de Neiva.

Todos los datos son inventados. Los clientes son ficticios («Cliente Prueba N») y los teléfonos siguen el
patrón ficticio 300 000 000N. Los precios están en pesos colombianos (COP), sin decimales.
"""

import pytest

CLIENTES_FICTICIOS = [
    {"nombre": "Cliente Prueba 1", "telefono": "300 000 0001", "ciudad": "Neiva, Huila"},
    {"nombre": "Cliente Prueba 2", "telefono": "300 000 0002", "ciudad": "Neiva, Huila"},
]

PRODUCTOS_PAPELERIA = {
    "cuaderno de diseño": 8500,
    "lápiz HB": 1200,
    "caja de colores para niño": 15900,
    "resma de papel carta": 22000,
    "marcador borrable": 3800,
}

PROPUESTAS_PAPELERIA = [
    {
        "nombre_prueba": "test_rechaza_pedido_de_cuaderno_de_diseno_sin_stock",
        "explicacion": "rechaza el pedido de 5 «cuaderno de diseño» ($8.500 c/u) cuando solo hay 3",
        "decision": "aceptada",
    },
    {
        "nombre_prueba": "test_total_caja_de_colores_para_nino",
        "explicacion": "calcula $31.800 por 2 cajas de colores para niño de $15.900",
        "decision": "aceptada",
    },
    {
        "nombre_prueba": "test_descuento_por_volumen_en_resmas",
        "explicacion": "aplica el descuento por volumen a 10 resmas de $22.000 y luego el cupón",
        "decision": "editada",
    },
    {
        "nombre_prueba": "test_nombre_con_apostrofo",
        "explicacion": "acepta el pedido de la tienda D'Luna de Cliente Prueba 1 (300 000 0001)",
        "decision": "aceptada",
    },
    {
        "nombre_prueba": "test_pedido_de_cero_unidades",
        "explicacion": "rechaza un pedido de 0 unidades de lápiz HB ($1.200)",
        "decision": "aceptada",
    },
    {
        "nombre_prueba": "test_sin_frase_descartada",
        "explicacion": "",
        "decision": "descartada",
    },
    {
        "nombre_prueba": "test_solo_espacios_descartada",
        "explicacion": "   ",
        "decision": "descartada",
    },
    {
        "nombre_prueba": "test_redondeo_marcador_borrable",
        "explicacion": "verifica que el IVA de un marcador de $3.800 se redondea al peso",
        "decision": "descartada",
    },
]

# Propuestas que no se pueden aceptar porque no tienen frase (vacía o con solo espacios).
PROPUESTAS_SIN_FRASE_ACEPTADAS = [
    {"nombre_prueba": "test_sin_frase", "explicacion": "", "decision": "aceptada"},
    {"nombre_prueba": "test_solo_espacios", "explicacion": "   ", "decision": "editada"},
]


@pytest.fixture
def propuestas_papeleria():
    """Ocho propuestas válidas: 4 aceptadas, 1 editada y 3 descartadas (2 de ellas sin frase)."""
    return [dict(p) for p in PROPUESTAS_PAPELERIA]


@pytest.fixture
def propuestas_sin_frase_aceptadas():
    """Dos propuestas sin frase que intentan entrar a la suite (aceptada y editada)."""
    return [dict(p) for p in PROPUESTAS_SIN_FRASE_ACEPTADAS]


@pytest.fixture
def clientes_ficticios():
    return [dict(c) for c in CLIENTES_FICTICIOS]


@pytest.fixture
def productos_papeleria():
    return dict(PRODUCTOS_PAPELERIA)
