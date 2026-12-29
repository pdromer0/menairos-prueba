"""Tests del saludo según la hora (T-01 del hito 4)."""

import pytest

from menairos_prueba.saludo_hora import saludo_hora


@pytest.mark.parametrize("hora", [6, 9, 13])
def test_de_6_a_13_da_buenos_dias(hora: int) -> None:
    assert saludo_hora(hora) == "Buenos días."


@pytest.mark.parametrize("hora", [14, 17, 20])
def test_de_14_a_20_da_buenas_tardes(hora: int) -> None:
    assert saludo_hora(hora) == "Buenas tardes."


@pytest.mark.parametrize("hora", [21, 22, 23, 0, 1, 2, 3, 4, 5])
def test_de_21_a_5_da_hola(hora: int) -> None:
    assert saludo_hora(hora) == "Hola."


def test_cada_hora_de_0_a_23_tiene_su_saludo() -> None:
    saludos = [saludo_hora(hora) for hora in range(24)]
    assert saludos.count("Buenos días.") == 8
    assert saludos.count("Buenas tardes.") == 7
    assert saludos.count("Hola.") == 9


@pytest.mark.parametrize("hora", [-1, 24, 100, 7.0, "8", None, True, False])
def test_una_hora_que_no_es_un_entero_de_0_a_23_lanza_value_error(hora: object) -> None:
    with pytest.raises(ValueError):
        saludo_hora(hora)  # type: ignore[arg-type]
