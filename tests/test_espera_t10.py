"""Espera 8 minutos para que ci acabe el último (E1 de T-10 de Menairos).

Así revision y politica acaban antes que ci, y el job de fusión fusiona con el
workflow_run de ci.
"""

import time

import pytest


@pytest.mark.slow
@pytest.mark.timeout(600)
def test_espera_ocho_minutos() -> None:
    inicio = time.monotonic()
    time.sleep(480)
    assert time.monotonic() - inicio >= 480
