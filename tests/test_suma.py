"""Tests de la suma de dos enteros (T-03 del hito 2)."""

import pytest

from menairos_prueba.suma import suma


def test_suma_dos_enteros() -> None:
    assert suma(2, -5) == -3


@pytest.mark.parametrize(("a", "b"), [(1.5, 2), (1, "2"), (True, 2), (1, False)])
def test_un_argumento_que_no_es_int_lanza_type_error(a: object, b: object) -> None:
    with pytest.raises(TypeError):
        suma(a, b)  # type: ignore[arg-type]
