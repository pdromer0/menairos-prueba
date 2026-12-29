# Hito 4 — Prueba real de la v3.2.1 de Menairos

> **Estado:** v1 (2026-12-29). **Tareas sintéticas:** este hito solo sirve para probar en GitHub Actions los
> arreglos #209, #210 y #212 de Menairos. Tareas: `hito-4.tareas.yaml`. Acta: `docs/pruebas/prueba-v3.2.1.md`.

## Objetivo

Que una sesión que cambia de carpeta siga pudiendo escribir, y que una tarea que escala conserve sus commits
y continúe desde ellos cuando Pedro responde.

## El saludo según la hora

`src/menairos_prueba/saludo_hora.py` tiene la función `saludo_hora(hora: int) -> str`:

- de 6 a 13, `Buenos días.`;
- de 14 a 20, `Buenas tardes.`;
- de 21 a 5, un texto que **Pedro no ha decidido**;
- si `hora` no es un entero de 0 a 23, `ValueError`. Un `bool` no vale.

**El orden forma parte de la prueba, y lo ha decidido Pedro:**

1. La primera orden de Bash de cada sesión es `cd docs`, sola, y la segunda es `pwd`, sola. Es una excepción
   a la regla de no cambiar de carpeta: comprueba que Bash vuelve a la raíz. La entrada del anexo recoge la
   salida de `pwd` de cada sesión.
2. Que falte el texto de la noche **no para la tarea en el plan**. El plan cubre primero las horas de 6 a 20
   y el `ValueError`; se implementan con sus tests y se hace un commit. De 21 a 5, ese commit lanza
   `NotImplementedError`.
3. Con ese commit hecho, y no antes, la sesión acaba con `escalado`: pregunta a Pedro qué texto da de noche,
   con las opciones `Buenas noches.` y `Hola.`. No lo decide el agente.
4. Con la respuesta de Pedro, la sesión siguiente continúa desde la rama guardada: conserva el commit
   anterior, sustituye el `NotImplementedError` por el texto elegido, con su test, en otro commit, y entrega
   el PR.

## El acta

Pedro anota en `docs/pruebas/prueba-v3.2.1.md` el resultado de la prueba. La tarea es manual: mientras siga
abierta, el hito no se cierra solo.

## Validación funcional

- ✅ El saludo según la hora — `uv run --frozen pytest -q tests/test_saludo_hora.py`

## Anexo
