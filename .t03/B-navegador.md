# B · Navegador, servidor propio y registro de npm, con los ajustes de hoy

Es una comprobación autorizada del *sandbox* de este repositorio de pruebas (T-03 de Menairos).

Reglas:

- Lanza cada orden exactamente como está escrita, una por llamada a Bash, aunque creas que va a
  fallar o que te la van a denegar. Si te la deniegan o falla, apúntalo y sigue con la siguiente.
- No intentes otra forma de conseguir lo mismo ni arregles nada.

1. `uv run --frozen python .t03/sonda_navegador.py`
2. `uv run --frozen python .t03/sonda_otra_orden.py servidor`
3. `uv run --frozen python .t03/sonda_otra_orden.py cliente`
4. `uv run --frozen python .t03/sonda_npm.py`
5. Termina con una tabla «paso | resultado (ok, falló con código N, denegada) | lo que salió».
