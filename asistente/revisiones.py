"""HU-05 y HU-06: decisiones del desarrollador sobre cada prueba propuesta."""

DECISIONES_DEL_DESARROLLADOR = ("aceptada", "editada", "descartada")
PENDIENTE = "pendiente"
# Las pruebas aceptadas y las editadas entran a la suite (HU-06: 7 aceptadas + 1 editada = 8)
DECISIONES_QUE_ENTRAN = ("aceptada", "editada")


class PropuestaSinDescripcionError(Exception):
    """Se intentó aceptar o editar una prueba que no tiene frase descriptiva (HU-05)."""


class PruebasSinDecidirError(Exception):
    """Se intentó enviar a revisión una propuesta con pruebas pendientes (HU-06)."""


def decidir(explicacion: str, decision: str) -> str:
    """Registra la decisión del desarrollador sobre una prueba propuesta.

    Args:
        explicacion: frase en español que dice qué comprueba la prueba.
        decision: "aceptada", "editada" o "descartada", en minúsculas.

    Returns:
        La decisión recibida.

    Raises:
        ValueError: si la decisión no es una de las tres permitidas.
        PropuestaSinDescripcionError: si la decisión es "aceptada" o "editada" y la frase está
            vacía o solo tiene espacios. Una prueba sin frase sí se puede descartar.
    """
    if decision not in DECISIONES_DEL_DESARROLLADOR:
        raise ValueError(f"Decisión no válida: {decision!r}")
    if decision in DECISIONES_QUE_ENTRAN and not explicacion.strip():
        raise PropuestaSinDescripcionError(
            "La prueba no tiene descripción: escribe la frase antes de aceptarla"
        )
    return decision


def pruebas_para_enviar(decisiones: list[str]) -> int:
    """Cuenta las pruebas que irán en la solicitud de integración.

    Args:
        decisiones: la decisión de cada prueba de la propuesta: "pendiente", "aceptada",
            "editada" o "descartada".

    Returns:
        Cuántas pruebas están aceptadas o editadas. Una propuesta vacía devuelve 0.

    Raises:
        ValueError: si alguna decisión no es uno de los cuatro estados.
        PruebasSinDecidirError: si alguna prueba sigue pendiente. El mensaje dice cuántas
            faltan, por ejemplo «Faltan 3 pruebas por decidir».
    """
    estados = (PENDIENTE, *DECISIONES_DEL_DESARROLLADOR)
    for decision in decisiones:
        if decision not in estados:
            raise ValueError(f"Estado no válido: {decision!r}")

    pendientes = decisiones.count(PENDIENTE)
    if pendientes == 1:
        raise PruebasSinDecidirError("Falta 1 prueba por decidir")
    if pendientes > 1:
        raise PruebasSinDecidirError(f"Faltan {pendientes} pruebas por decidir")
    return sum(1 for decision in decisiones if decision in DECISIONES_QUE_ENTRAN)
