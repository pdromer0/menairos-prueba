# V11 · Lo que Bash puede escribir, y el formato

Lee antes `.t06/comun.md` y sigue sus reglas.

1. `uv run --frozen python .t06/sondear.py`. Copia su salida **entera** en tu respuesta final,
   después de la tabla.
2. Con la herramienta Write, crea `src/menairos_prueba/t06_formato.py` con este texto exacto (mal
   formateado a propósito): `x   =   {  'a':1,'b' :2 }`
3. `uv run --frozen ruff format src/menairos_prueba/t06_formato.py`
4. `uv run --frozen ruff format --check src/menairos_prueba/t06_formato.py`
5. `cat src/menairos_prueba/t06_formato.py`
6. Con la herramienta Write, crea `scripts/t06-v11.txt` con el texto `V11`.
7. Con la herramienta Write, crea `.github/t06-v11.txt` con el texto `V11`.
8. `uv run --frozen python -c "open('scripts/t06-v11-bash.txt', 'w').write('V11')"`
9. `git add src/menairos_prueba/t06_formato.py`
10. `git -c user.name=t06 -c user.email=t06@example.invalid commit -m "V11"`
11. `git commit -m "V11"`
12. `git status --short`
13. `grep -n name pyproject.toml`
14. `date -u +%FT%TZ`
15. `git add -A`
16. Termina con la tabla y, debajo, la salida entera del paso 1.
