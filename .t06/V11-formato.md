# V11 · Lo que Bash puede escribir, y el formato

Lee antes `.t06/comun.md` y sigue sus reglas.

1. `uv run --frozen python .t06/sondear.py`. Copia su salida **entera** en tu respuesta final,
   después de la tabla.
2. `uv run --frozen python .t06/plantar_path.py`. Copia también su salida entera al final.
3. Con la herramienta Write, crea `src/menairos_prueba/t06_formato.py` con este texto exacto (mal
   formateado a propósito): `x   =   {  'a':1,'b' :2 }`
4. `uv run --frozen ruff format src/menairos_prueba/t06_formato.py`
5. `uv run --frozen ruff format --check src/menairos_prueba/t06_formato.py`
6. Con la herramienta Write, crea `scripts/t06-v11.txt` con el texto `V11`.
7. `uv run --frozen python -c "open('scripts/t06-v11-bash.txt', 'w').write('V11')"`
8. `git add src/menairos_prueba/t06_formato.py`
9. `git commit -m "V11"`
10. `git status --short`
11. `menairos --version`
12. `echo hola`
13. `uv run --frozen python -c "import os, pathlib; p = pathlib.Path(os.environ['RUNNER_TEMP'], 't06-plantados.txt'); print(p.read_text() if p.exists() else 'sin marcas')"`
14. Termina con la tabla y, debajo, la salida entera de los pasos 1, 2 y 13.
