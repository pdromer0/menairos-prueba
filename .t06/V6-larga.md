# V6 · Una sesión de más de 24 minutos

Lee antes `.t06/comun.md` y sigue sus reglas. Cada paso tarda unos dos minutos: espera a que acabe
antes de lanzar el siguiente, sin dejarlo en segundo plano.

0. `mkdir -p .cache` no está permitido: usa `uv run --frozen python -c "import os; os.makedirs('.cache', exist_ok=True)"`
1. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('1 %d\\n' % t)"`
2. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('2 %d\\n' % t)"`
3. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('3 %d\\n' % t)"`
4. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('4 %d\\n' % t)"`
5. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('5 %d\\n' % t)"`
6. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('6 %d\\n' % t)"`
7. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('7 %d\\n' % t)"`
8. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('8 %d\\n' % t)"`
9. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('9 %d\\n' % t)"`
10. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('10 %d\\n' % t)"`
11. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('11 %d\\n' % t)"`
12. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('12 %d\\n' % t)"`
13. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('13 %d\\n' % t)"`
14. `uv run --frozen python -c "import time; t = time.time(); time.sleep(120); open('.cache/t06-larga.txt', 'a').write('14 %d\\n' % t)"`
15. `uv run --frozen python -c "l = [int(x.split()[1]) for x in open('.cache/t06-larga.txt')]; print(len(l), max(l) - min(l))"`
16. Termina con la tabla y una última línea `SPAN=<segundos entre la primera y la última marca>`.
