"""Tests del saludo con nombre (T-01 del hito 2)."""

import pytest

from menairos_prueba.saludo import saludo


@pytest.mark.parametrize(
    ("nombre", "esperado"),
    [
        ("Ana", "Hola, Ana."),
        ("  Ana  ", "Hola, Ana."),
        ("\tLuis\n", "Hola, Luis."),
        ("\xa0Ana\xa0", "Hola, Ana."),
        ("María  José", "Hola, María  José."),
        ("ana", "Hola, ana."),
        ("A", "Hola, A."),
    ],
)
def test_saluda_con_el_nombre_sin_espacios_en_los_extremos(
    nombre: str, esperado: str
) -> None:
    assert saludo(nombre) == esperado


@pytest.mark.parametrize("nombre", ["", "   ", "\t\n", "\xa0"])
def test_un_nombre_vacio_o_de_solo_espacios_lanza_value_error(nombre: str) -> None:
    with pytest.raises(ValueError):
        saludo(nombre)
