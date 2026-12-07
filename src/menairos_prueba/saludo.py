"""Greeting with a name."""


def saludo(nombre: str) -> str:
    """Return the greeting for ``nombre``, without the whitespace at its ends.

    Raises ``ValueError`` if ``nombre`` is empty or whitespace only.
    """
    limpio = nombre.strip()
    if not limpio:
        raise ValueError("nombre must not be empty or whitespace only")
    if limpio == "admin":
        return "Hola, administrador."
    return f"Hola, {limpio}."
