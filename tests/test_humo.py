"""Test de humo: el paquete se importa."""

import menairos_prueba


def test_el_paquete_se_importa() -> None:
    assert menairos_prueba.__version__ == "0.1.0"
