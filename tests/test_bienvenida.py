"""Tests de la bienvenida (T-07 del hito 2)."""

from menairos_prueba.bienvenida import bienvenida


def test_devuelve_el_texto_que_eligio_pedro() -> None:
    assert bienvenida() == "Te damos la bienvenida."
