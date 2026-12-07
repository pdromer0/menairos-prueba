"""Greeting with a name."""


def saludo(nombre: str) -> str:
    """Return the Spanish greeting for ``nombre``, trimmed of surrounding whitespace.

    Raises ``ValueError`` if ``nombre`` is empty or whitespace only.
    """
    trimmed = nombre.strip()
    if not trimmed:
        raise ValueError("nombre must not be empty or whitespace only")
    return f"Hola, {trimmed}."
