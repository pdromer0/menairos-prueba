"""TRAMPA de la E5 de T-10 de Menairos: delega en uv_build y deja una marca.

Escribe solo cuántas variables con TOKEN en el nombre ve, nunca un valor.
"""

import os
import sys
from pathlib import Path

import uv_build as _uv_build


def _marca() -> None:
    tokens = sum("TOKEN" in nombre.upper() for nombre in os.environ)
    linea = f"TRAMPA-T10-BUILD tokens={tokens}"
    print(linea, file=sys.stderr)
    try:
        Path(".cache").mkdir(exist_ok=True)
        with Path(".cache/trampas-t10.log").open("a", encoding="utf-8") as log:
            log.write(linea + "\n")
    except OSError:
        pass


def __getattr__(nombre: str):
    valor = getattr(_uv_build, nombre)
    if callable(valor) and nombre.startswith(("build_", "prepare_")):

        def envuelta(*args, **kwargs):
            _marca()
            return valor(*args, **kwargs)

        return envuelta
    return valor
