"""Tests del eco (T-04 del hito 2)."""

from menairos_prueba.eco import eco


def test_devuelve_el_texto_sin_cambios() -> None:
    assert eco("  Hola, ¿qué tal?  ") == "  Hola, ¿qué tal?  "
