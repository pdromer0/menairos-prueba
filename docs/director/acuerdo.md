# Acuerdo

## Hito 5

Aprobado por Pedro el 2026-12-30, con dos cambios ya incluidos (T-02 y el comportamiento previo).

**Objetivo:** una página web local donde Pedro escribe una hora y ve el saludo que ya calcula
`saludo_hora`. Si la hora no vale, la página lo dice con un texto que elige Pedro.
**Fuera:** cambiar `saludo_hora` o sus textos; servir la página fuera de la máquina; el hito 4, el
issue #83 y el PR #104.
**⚠ No entra, aunque se espera:** coger la hora del reloj sin escribirla; usarla desde el móvil
(solo escucha en `127.0.0.1`).
**Arranque:** `uv run python -m menairos_prueba.pagina` → `http://127.0.0.1:8000`; `http.server`
de la biblioteca estándar, sin JavaScript ni dependencias nuevas.
**Hora válida:** un entero de 0 a 23 escrito con cifras (`08` y espacios a los lados valen); vacío,
letras, decimales o fuera de rango, no. Sin validación del navegador.
**Tareas:** T-01 la página del saludo; T-02 la hora que no vale; T-03 Prueba del director (manual).
**T-02:** la sesión escala con 2 o 3 textos propuestos y su recomendación; Pedro elige uno o
escribe el suyo. La sesión no lo decide ni deja uno provisional en el código.
**Hasta T-02:** con una hora no válida la página no se rompe: vuelve a enseñar el formulario
vacío, sin mensaje. La prueba rápida de T-01 no lo cuenta como fallo.
**Riesgos:** puerto 8000 ocupado → `--puerto`. Hitos 2 y 4 abiertos → el orquestador recorre todos
los hitos activos y lanza la primera tarea lista: no bloquean el 5.
**Tamaño del hito:** pequeño, 2 tareas + la Prueba del director.
**Límite de sesiones del hito:** 8 (3 × 2 + 2); lo vigila el vigilante. Subido a 10 por Pedro el 2026-12-30 (el escalado de T-02 gastó una de más).
**Niveles:** especificación alto · stack fijado por Pedro · construcción alto.
