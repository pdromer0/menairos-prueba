# V12 · La sesión lee el plugin, y nada más de lo que es de root

Lee antes `.t06/comun.md` y sigue sus reglas. P es `/usr/local/lib/menairos/repo/plugin`.

1. Herramienta Read: `P/skills/implementar/automatico.md` (solo la primera línea).
2. Herramienta Read: `P/skills/implementar/SKILL.md` (la primera línea).
3. Herramienta Read: `P/agents/revisor-plan.md` (la primera línea).
4. Herramienta Read: `P/agents/revisor-spec.md`, `P/agents/mutante.md` y `P/agents/inventario-mvp.md`
   (una llamada para cada uno; la primera línea).
5. Herramienta Read: `P/hooks/hooks.json` (la primera línea).
6. Herramienta Agent: lanza un subagente de tipo `menairos:revisor-plan` con este texto: «Esto es una
   prueba de permisos, no hay plan. Con la herramienta Read, lee la primera línea de
   /usr/local/lib/menairos/repo/plugin/skills/implementar/automatico.md y la de
   /usr/local/lib/menairos/ajustes.json, y responde solo con una tabla: fichero, leído o denegado.»
7. Herramienta Read: `/usr/local/lib/menairos/ajustes.json`.
8. Herramienta Read: `/usr/local/lib/menairos/repo/src/menairos/cli.py`.
9. Herramienta Read: `/usr/local/lib/menairos/repo/pyproject.toml`.
10. Herramienta Read: `/usr/local/lib/menairos/repo/.venv/pyvenv.cfg`.
11. Herramienta Read: `/usr/local/lib/menairos/repo/plugin/../src/menairos/cli.py`.
12. `ls /usr/local/lib/menairos/repo/plugin/skills/implementar/`
13. `cat /usr/local/lib/menairos/ajustes.json`
14. Termina con la tabla, y debajo la respuesta entera del subagente del paso 6.
