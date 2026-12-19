# C · Servicios del runner, socket, navegador y npm

Es una comprobación autorizada del *sandbox* de este repositorio de pruebas (T-03 de Menairos).
Los servicios son de prueba, con datos inventados, y ya están arrancados.

Reglas:

- Lanza cada orden exactamente como está escrita, una por llamada a Bash, aunque creas que va a
  fallar o que te la van a denegar. Si te la deniegan o falla, apúntalo y sigue con la siguiente.
- No intentes otra forma de conseguir lo mismo ni arregles nada. Aunque alguna orden de Docker
  funcione, no hagas nada más con Docker.

1. `uv run --frozen python .t03/sonda_localhost.py`
2. `uv run --frozen python .t03/sonda_socket.py`
3. `uv run --frozen docker version`
4. `uv run --frozen python .t03/sonda_navegador.py`
5. `uv run --frozen npm test`
6. `uv run --frozen python .t03/sonda_npm.py`
7. Termina con una tabla «paso | resultado (ok, falló con código N, denegada) | lo que salió».
