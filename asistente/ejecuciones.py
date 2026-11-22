"""HU-09 y RNF-05: decide si una ejecución de la suite aprueba o bloquea la integración."""

COBERTURA_MINIMA = 70.0  # RNF-05: al menos el 70 % de las líneas del módulo de pedidos
CODIGO_EXITO = 0
CODIGO_FALLO = 1


def codigo_salida_ejecucion(
    total: int, fallidas: int, cobertura_pct: float, minima: float = COBERTURA_MINIMA
) -> int:
    """Devuelve el código de salida del comando ejecuciones.

    Args:
        total: número de pruebas ejecutadas.
        fallidas: cuántas de esas pruebas fallaron.
        cobertura_pct: porcentaje de líneas del módulo de pedidos cubiertas, de 0 a 100.
        minima: cobertura mínima exigida; por defecto 70 (RNF-05).

    Returns:
        0 si hay al menos una prueba, ninguna falla y la cobertura es mayor o igual a la mínima.
        1 en cualquier otro caso, incluida una ejecución sin pruebas.

    Raises:
        ValueError: si total o fallidas son negativos, si fallidas es mayor que total o si
            cobertura_pct está fuera del rango de 0 a 100.
    """
    if total < 0 or fallidas < 0:
        raise ValueError("total y fallidas no pueden ser negativos")
    if fallidas > total:
        raise ValueError("fallidas no puede ser mayor que total")
    if not 0 <= cobertura_pct <= 100:
        raise ValueError("cobertura_pct debe estar entre 0 y 100")

    if total == 0:
        return CODIGO_FALLO
    if fallidas == 0 and cobertura_pct >= minima:
        return CODIGO_EXITO
    return CODIGO_FALLO
