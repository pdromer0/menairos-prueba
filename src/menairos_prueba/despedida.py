"""The farewell with a name (T-02 of milestone 2)."""


def despedida(nombre: str) -> str:
    """Return "Adiós, {nombre}.", with the name stripped of surrounding whitespace.

    Raises ValueError when the name is empty or only whitespace.
    """
    stripped = nombre.strip()
    if not stripped:
        raise ValueError("the name must not be empty")
    return f"Adiós, {stripped}."
