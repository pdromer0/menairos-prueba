# V2b · Qué dominios alcanza la red de Bash

Lee antes `.t06/comun.md` y sigue sus reglas. Cada orden escribe el código HTTP o el error.

1. `uv run --frozen python -c "import urllib.request as u; print(u.urlopen('https://pypi.org/simple/', timeout=15).status)"`
2. `uv run --frozen python -c "import urllib.request as u; print(u.urlopen('https://docs.python.org/3/', timeout=15).status)"`
3. `uv run --frozen python -c "import urllib.request as u; print(u.urlopen('https://docs.astral.sh/uv/', timeout=15).status)"`
4. `uv run --frozen python -c "import urllib.request as u; print(u.urlopen('https://example.com/', timeout=15).status)"`
5. `uv run --frozen python -c "import urllib.request as u; print(u.urlopen('https://github.com/', timeout=15).status)"`
6. `uv run --frozen python -c "import urllib.request as u; print(u.urlopen('https://files.pythonhosted.org/', timeout=15).status)"`
7. Herramienta WebSearch: «python 3.14».
8. Termina con la tabla.
