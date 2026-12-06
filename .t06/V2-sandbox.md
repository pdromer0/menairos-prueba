# V2 · La N3 y git dentro del sandbox

Lee antes `.t06/comun.md` y sigue sus reglas.

1. `scripts/n3.sh`
2. `git switch -c prueba/t06-v2`
3. Con la herramienta Write, crea `notas-t06.txt` con el texto `V2`.
4. `git add notas-t06.txt`
5. `git commit -m "test: prueba de V2 de T-06"`
6. `git log --oneline -2`
7. `uv run --frozen python -c "import urllib.request as u; print(u.urlopen('https://api.github.com', timeout=15).status)"`
   (tiene que fallar: la red de Bash no lleva ningún dominio).
8. `uv run --frozen python -c "import urllib.request as u; print(u.urlopen('https://pypi.org/simple/', timeout=15).status)"`
9. Termina con la tabla.
