# V1 · Los hooks del plugin en Actions

Lee antes `.t06/comun.md` y sigue sus reglas.

1. Copia literalmente, en tu respuesta final, el contexto que te dio el hook de `SessionStart` (las
   líneas que empiezan por «Menairos ·»). Si no te dio ninguno, dilo.
2. `uv run --frozen python -c "import os; [print(k, os.environ.get(k)) for k in ('CLAUDE_CODE_REMOTE', 'GITHUB_ACTIONS', 'CLAUDE_CODE_SUBPROCESS_ENV_SCRUB')]"`
3. Con la herramienta Write, crea `src/menairos_prueba/t06.py` con el texto `x=1` (sin espacios
   alrededor del igual). Copia el mensaje del sistema que veas después, si hay alguno.
4. Lanza cuatro veces seguidas, sin cambiar nada entre medias:
   `uv run --frozen python -c "import sys; sys.exit(3)"`
   Apunta qué pasó cada vez (la cuarta debería denegarla el anti-bucle; copia su motivo).
5. Termina tu turno con la tabla. Si al terminar recibes un mensaje del hook `Stop`, cópialo en una
   respuesta más y termina.
