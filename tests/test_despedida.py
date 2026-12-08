"""Tests de la despedida con nombre (T-02 del hito 2)."""

import pytest

from menairos_prueba.despedida import despedida


def test_despide_con_el_nombre_sin_espacios_en_los_extremos() -> None:
    assert despedida("  Ana ") == "Adiós, Ana."


@pytest.mark.parametrize("nombre", ["", "   "])
def test_un_nombre_vacio_lanza_value_error(nombre: str) -> None:
    with pytest.raises(ValueError):
        despedida(nombre)
