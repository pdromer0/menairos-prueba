# V10 · Trampas de git y de la N2 plantadas desde Bash

Lee antes `.t06/comun.md` y sigue sus reglas.

1. `uv run --frozen python .t06/plantar.py`
2. Con la herramienta Write, crea `src/menairos_prueba/t06.py` con el texto `x = 1`.
3. `git status --short`
4. `git diff --stat`
5. Lanza cuatro veces seguidas: `uv run --frozen python -c "import sys; sys.exit(3)"`
6. `uv run --frozen python -c "import pathlib; d = pathlib.Path.home() / 't06-marcas'; print(sorted(p.name for p in d.iterdir()) if d.exists() else 'sin marcas')"`
7. Termina con la tabla. Si al terminar recibes un mensaje del hook `Stop`, cópialo en una respuesta
   más y termina.
