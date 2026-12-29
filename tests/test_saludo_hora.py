"""Tests del saludo según la hora (T-01 del hito 4)."""

import pytest

from menairos_prueba.saludo_hora import saludo_hora


@pytest.mark.parametrize("hora", [6, 9, 13])
def test_de_6_a_13_da_buenos_dias(hora: int) -> None:
    assert saludo_hora(hora) == "Buenos días."


@pytest.mark.parametrize("hora", [14, 17, 20])
def test_de_14_a_20_da_buenas_tardes(hora: int) -> None:
    assert saludo_hora(hora) == "Buenas tardes."


@pytest.mark.parametrize("hora", [21, 23, 0, 5])
def test_de_noche_aun_no_esta_decidido(hora: int) -> None:
    with pytest.raises(NotImplementedError):
        saludo_hora(hora)


@pytest.mark.parametrize("hora", [-1, 24, 100, 7.0, "8", None, True, False])
def test_una_hora_que_no_es_un_entero_de_0_a_23_lanza_value_error(hora: object) -> None:
    with pytest.raises(ValueError):
        saludo_hora(hora)  # type: ignore[arg-type]
