# Hito 5 — La página del saludo

> **Estado:** v1 (2026-12-30). Escrita a mano por el director, sin `/crear-spec` ni `/validar-spec`: este repo no
> nació con `menairos spec nuevo`. Tareas: `hito-5.tareas.yaml`. No toca el hito 4, el issue #83 ni el PR #104.

## Objetivo

Una página web local donde Pedro escribe una hora y ve el saludo que ya calcula `saludo_hora`. Si la hora no vale,
la página lo dice con un texto que elige Pedro.

**Fuera:** cambiar `saludo_hora` o sus textos; servir la página fuera de la máquina; coger la hora del reloj sin
escribirla; usarla desde otro dispositivo.

**Stack:** solo la biblioteca estándar de Python (`http.server`, `urllib.parse`, `html`). Sin dependencias nuevas
y sin JavaScript.

## La página del saludo

`src/menairos_prueba/pagina.py` sirve la página.

- **Arranque:** `uv run python -m menairos_prueba.pagina` escucha solo en `127.0.0.1`, en el puerto 8000, y
  escribe en la terminal la dirección (`http://127.0.0.1:8000/`). `--puerto N` cambia el puerto. Se para con
  Ctrl+C, sin traza de error.
- **`GET /`:** una página HTML en UTF-8, con `lang="es"`, que tiene un formulario (`method="get"`, `action="/"`)
  con un campo de texto `hora` y un botón «Saludar». El campo no lleva `required`, `pattern`, `min`, `max` ni
  `type="number"`: el navegador no comprueba nada, para que el único aviso sea el de la página.
- **`GET /?hora=H` con una hora válida:** la misma página, con el saludo que da `saludo_hora` para esa hora
  (`?hora=9` → «Buenos días.»). El campo enseña la hora como número (`08` → `8`). La página no repite los tramos
  de horas: llama a `saludo_hora`.
- **Hora válida:** quitados los espacios de los lados, 1 o 2 cifras del 0 al 9 (ASCII) cuyo valor va de 0 a 23.
  `0`, `08`, ` 23 ` valen. No valen: vacío, letras, decimales (`7.5`), signos (`+8`, `-1`), `24`, `008`, cifras
  de otros alfabetos (`٨`), ni el parámetro repetido (`?hora=9&hora=10`).
- **Hora no válida, mientras no esté la tarea siguiente:** la página no se rompe (responde 200): vuelve a enseñar
  el formulario vacío, sin saludo y **sin mensaje**. Es lo acordado con Pedro y no es un fallo.
- **Otras rutas:** 404.
- **Nada de lo que escribe el usuario se copia sin escapar** en el HTML; una hora no válida no se copia nunca.

Los tests arrancan el servidor en un hilo, en el puerto 0 (el que dé el sistema), y le piden las páginas con
`urllib.request`; nunca usan el puerto 8000.

## La hora que no vale

Con una hora no válida (la regla de arriba), la página enseña el formulario vacío y un aviso, sin saludo. El texto
del aviso **lo decide Pedro, no el agente:**

1. Lo primero que hace la sesión de esta tarea es acabar con `escalado`, antes de escribir código: pregunta a Pedro
   qué texto da la página cuando la hora no vale, con 2 o 3 textos propuestos y su recomendación. Pedro elige uno
   o escribe el suyo.
2. La sesión no elige el texto ni deja uno provisional en el código.
3. Con la respuesta de Pedro, la sesión siguiente escribe el texto elegido, tal cual, con sus tests.

El aviso va escapado en el HTML (`html.escape`) y no repite lo que escribió el usuario. La página sigue
respondiendo 200, y con una hora válida no enseña el aviso.

## Validación funcional

- ✅ La página del saludo — `uv run --frozen pytest -q tests/test_pagina.py`
- 👁 La página en el navegador — con `uv run python -m menairos_prueba.pagina`, abrir `http://127.0.0.1:8000/`,
  escribir `9` y ver «Buenos días.»; escribir `25` y ver el aviso que eligió Pedro, con el formulario vacío.

## Anexo
