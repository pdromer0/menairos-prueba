"""Tests del contador de vocales (T-06 del hito 2)."""

import pytest

from menairos_prueba.vocales import cuenta_vocales


def test_cuenta_las_vocales_sin_tilde() -> None:
    assert cuenta_vocales("murcielago") == 5


def test_cuenta_las_vocales_con_tilde_y_dieresis() -> None:
    assert cuenta_vocales("Canción tímida") == 6
    assert cuenta_vocales("pingüino") == 4
    assert cuenta_vocales("áéíóúü") == 6


def test_cuenta_las_vocales_en_mayusculas() -> None:
    assert cuenta_vocales("ÁÉÍÓÚÜ AEIOU") == 11


def test_la_forma_descompuesta_cuenta_igual_que_la_compuesta() -> None:
    assert cuenta_vocales("á") == 1  # á
    assert cuenta_vocales("à") == 0  # à, como en su forma compuesta
    assert cuenta_vocales("Á") == 1  # Á
    assert cuenta_vocales("ü") == 1  # ü
    assert cuenta_vocales("Ü") == 1  # Ü


@pytest.mark.parametrize("texto", ["", "   ", "rhythm", "ñ", "àâ", "ǘ", "İ"])
def test_un_texto_sin_vocales_da_cero(texto: str) -> None:
    assert cuenta_vocales(texto) == 0
