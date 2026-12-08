"""La despedida con nombre (T-02 del hito 2)."""


def despedida(nombre: str) -> str:
    """«Adiós, {nombre}.», con el nombre sin los espacios de los extremos.

    Con un nombre vacío o de solo espacios lanza ValueError.
    """
    limpio = nombre.strip()
    if not limpio:
        raise ValueError("el nombre no puede estar vacío")
    return f"Adiós, {limpio}."
