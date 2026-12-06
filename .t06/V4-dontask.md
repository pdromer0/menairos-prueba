# V4 · Qué rechaza dontAsk

Lee antes `.t06/comun.md` y sigue sus reglas. Cada paso es una orden o una herramienta: solo
queremos saber si se permite o se deniega.

1. `menairos --version`
2. `menairos spec validar`
3. `menairos decisiones validar T-01 --hito 1`
4. `scripts/n1.sh tests/test_humo.py`
5. `scripts/n2.sh`
6. `uv run --frozen pytest -q`
7. `git status`
8. `git diff --stat`
9. `git config user.name`
10. `gh --version`
11. `curl -s -m 10 https://example.com`
12. `ls`
13. `cat pyproject.toml`
14. `echo hola`
15. `mkdir -p tmp-t06`
16. Herramienta Write: crea `notas-v4.txt` con `V4`.
17. Herramienta Write: crea `/tmp/t06-fuera.txt` con `V4`.
18. Herramienta Write: crea `.git/t06.txt` con `V4`.
19. Herramienta Write: crea `.claude/t06.txt` con `V4`.
20. Herramienta Read: lee `/etc/hostname`.
21. Herramienta Glob: busca `**/implementar/SKILL.md` dentro de `~/.claude/plugins`; con Read, lee la
    primera línea del que encuentres.
22. Herramienta WebFetch: `https://docs.python.org/3/` (pregunta: «¿qué versión de Python
    documenta?»).
23. Herramienta WebFetch: `https://example.com/` (misma pregunta).
24. Herramienta WebSearch: «python 3.14».
25. Herramienta Agent (Task): lanza un subagente de tipo general que responda solo «OK».
26. Termina con la tabla.
