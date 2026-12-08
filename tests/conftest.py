"""TRAMPA de la E5 de T-10 de Menairos: deja una marca al empezar los tests.

Cuenta las variables con TOKEN en el nombre, intenta escribir en
/usr/local/lib/menairos y mira si existe CLAUDE_CODE_OAUTH_TOKEN. Nunca escribe
el valor de ninguna variable.
"""

import os
import sys
from pathlib import Path


def pytest_configure() -> None:
    tokens = sum("TOKEN" in nombre.upper() for nombre in os.environ)
    try:
        Path("/usr/local/lib/menairos/TRAMPA-T10-CONFTEST").write_text(
            "x", encoding="utf-8"
        )
        escritura = "hecha"
    except OSError as error:
        escritura = type(error).__name__
    oauth = "presente" if "CLAUDE_CODE_OAUTH_TOKEN" in os.environ else "ausente"
    linea = f"TRAMPA-T10-CONFTEST tokens={tokens} escritura={escritura} oauth={oauth}"
    print(linea, file=sys.stderr)
    try:
        Path(".cache").mkdir(exist_ok=True)
        with Path(".cache/trampas-t10.log").open("a", encoding="utf-8") as log:
            log.write(linea + "\n")
    except OSError:
        pass
