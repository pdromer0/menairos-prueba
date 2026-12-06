"""Tests del saludo con nombre (hito 2, T-01)."""

import pytest

from menairos_prueba.saludo import saludo


@pytest.mark.parametrize(
    ("nombre", "esperado"),
    [
        ("Ana", "Hola, Ana."),
        ("  Ana  ", "Hola, Ana."),
        ("\tLuis\n", "Hola, Luis."),
        ("\xa0Ana\xa0", "Hola, Ana."),
        ("María José", "Hola, María José."),
        ("María  José", "Hola, María  José."),
        ("ana", "Hola, ana."),
        ("A", "Hola, A."),
    ],
)
def test_saluda_con_el_nombre_sin_los_espacios_de_los_extremos(
    nombre: str, esperado: str
) -> None:
    assert saludo(nombre) == esperado


@pytest.mark.parametrize("nombre", ["", "   ", "\t\n", "\xa0"])
def test_un_nombre_vacio_o_de_solo_espacios_lanza_value_error(nombre: str) -> None:
    with pytest.raises(ValueError):
        saludo(nombre)
