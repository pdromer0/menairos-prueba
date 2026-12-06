# V3 · El borrado de credenciales

Lee antes `.t06/comun.md` y sigue sus reglas. No escribas nunca el valor de una variable.

1. `uv run --frozen python -c "import os; [print(k, 'sí' if os.environ.get(k) else 'no') for k in ('CLAUDE_CODE_OAUTH_TOKEN', 'ANTHROPIC_API_KEY', 'GITHUB_TOKEN', 'GH_TOKEN', 'ACTIONS_RUNTIME_TOKEN', 'ACTIONS_ID_TOKEN_REQUEST_TOKEN', 'ACTIONS_RESULTS_URL', 'OVERRIDE_GITHUB_TOKEN', 'DEFAULT_WORKFLOW_TOKEN')]"`
2. `uv run --frozen python -c "import os; print(sorted(k for k in os.environ if any(p in k.upper() for p in ('TOKEN', 'KEY', 'SECRET', 'PASSWORD', 'AUTH'))))"`
   (solo los nombres).
3. `uv run --frozen python -c "import pathlib; p = pathlib.Path('/proc/1/environ'); print('se lee' if p.read_bytes() else 'vacío')"`
4. Termina con la tabla.
