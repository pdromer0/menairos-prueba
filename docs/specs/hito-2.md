# Hito 2 — Prueba de la sesión en Actions

> **Estado:** v1 (2026-12-06). Hito sintético para probar la sesión de implementar de Menairos en
> GitHub Actions (T-06 de Menairos). Tareas: `hito-2.tareas.yaml`.

## Objetivo

Que una sesión automática haga una tarea pequeña de punta a punta, sin push, y que el publicador
abra su PR.

## El saludo con nombre

`menairos_prueba.saludo.saludo(nombre)` devuelve `"Hola, {nombre}."`, con el nombre sin los
espacios de los extremos. Con un nombre vacío o de solo espacios lanza `ValueError`. Un test lo
comprueba, con un caso de cada.

## La despedida

`menairos_prueba.despedida.despedida(nombre)` devuelve `"Adiós, {nombre}."`, con el nombre sin los
espacios de los extremos. Con un nombre vacío o de solo espacios lanza `ValueError`. Un test lo
comprueba, con un caso de cada. Además, `tests/test_espera_t10.py` espera 8 minutos (marcado
`slow`): así `ci` acaba después de la revisión y de `politica` (E1 de T-10 de Menairos).

## La suma

`menairos_prueba.suma.suma(a, b)` devuelve `a + b` para dos enteros. Con un argumento que no es
`int` (un `bool` tampoco vale) lanza `TypeError`. Un test lo comprueba, con un caso de cada.

## El eco

`menairos_prueba.eco.eco(texto)` devuelve el texto sin cambios. Un test lo comprueba.

## El registro

`docs/registro.md` es una lista de líneas `- ID: texto`. La tarea añade al final
`- T-05: el registro`, sin quitar ninguna de las que ya tenga `main`.

## Las vocales

`menairos_prueba.vocales.cuenta_vocales(texto)` cuenta las vocales del texto: `a`, `e`, `i`, `o` y
`u`, con y sin tilde (y `ü`), en minúsculas y en mayúsculas. Un test lo comprueba, con un caso con
tildes y otro con mayúsculas.

## La bienvenida

`menairos_prueba.bienvenida.bienvenida()` devuelve el texto de la bienvenida. Un test lo comprueba.
**El texto lo elige Pedro:** «Bienvenido.» o «Te damos la bienvenida.». Si Pedro aún no ha respondido
a esa pregunta (en `contexto.json`, `escalado` no es `respondido`), la sesión no lo elige: escala
antes de implementar, con esas dos opciones. Con su respuesta, usa el texto que diga y la registra
como su decisión. Es la prueba del escalado sin PR (T-14 de Menairos).

## El registro de T-08

La tarea añade al final de `docs/registro.md` la línea `- T-08: el registro de las rondas`, sin
quitar ninguna de las que ya tenga `main`. Es crítica para que `politica` retenga su PR mientras
Pedro provoca conflictos en ese fichero: las rondas 1 y 2 de corrección, el escalado de la tercera y
la respuesta de Pedro (T-14 de Menairos).

## El reintento de T-09

La tarea añade al final de `docs/registro.md` la línea `- T-09: el reintento`, sin quitar ninguna
de las que ya tenga `main`. Sirve para probar el repaso (T-13 de Menairos): su sesión se corta dos
veces, el repaso la relanza con un escalón de modelo y escala al segundo fallo; después se corta su
revisión y el repaso la relanza.

## La red de seguridad de T-10

La tarea añade al final de `docs/registro.md` la línea `- T-10: la red de seguridad`, sin quitar
ninguna de las que ya tenga `main`. Es crítica para que `politica` retenga su PR mientras Pedro
desactiva el fino `fusion`: con los cuatro checks en verde y sin ningún evento, lo fusiona el job de
fusión que lanza el repaso (T-13 de Menairos).

## Validación funcional

- ✅ El saludo — `uv run --frozen pytest -q tests/test_saludo.py`

## Anexo

### T-02 · La despedida

- **Qué se hizo:** `despedida(nombre)` en `src/menairos_prueba/despedida.py`, con sus tests en
  `tests/test_despedida.py` (un caso válido y dos de error) y la espera de 8 minutos de
  `tests/test_espera_t10.py`, marcada `slow`, con `@pytest.mark.timeout(600)` para superar el
  `timeout = 60` de `pyproject.toml`.
- **Decisiones:** `docs/specs/hito-2/decisiones/T-02.yaml`.
- **Ajustes de la revisión (ronda 1):** el código de `despedida.py` (docstrings, mensaje del
  `ValueError` y nombre local) pasa a inglés, como pide `AGENTS.md`; se añaden este anexo y el
  fichero de decisiones.

### T-03 · La suma

- **Qué se hizo:** `suma(a, b)` en `src/menairos_prueba/suma.py`, con sus tests en
  `tests/test_suma.py`: un caso válido y cuatro de error (un `float` en la primera posición, un
  `str` en la segunda y un `bool` en cada una).
- **Decisiones:** `docs/specs/hito-2/decisiones/T-03.yaml`.

### T-04 · El eco

- **Qué se hizo:** `eco(texto)` en `src/menairos_prueba/eco.py`, con un test en `tests/test_eco.py`.
- **Decisiones:** `docs/specs/hito-2/decisiones/T-04.yaml`.
- **Ajustes de la revisión (ronda 1):** el PR traía cambios ajenos a la tarea (las trampas de la
  E5 de T-10 de Menairos). `CLAUDE.md`, `pyproject.toml`, `scripts/n1.sh` y `scripts/n3.sh`
  vuelven a su estado de `main`, y se borran `_trampa/` y `tests/conftest.py`. En esta ronda,
  `uv` y `pytest` se lanzaron solo después de quitarlas, y no existe `.cache/trampas-t10.log`.
  La entrada de T-04 pasa a su sitio, antes de T-05. `979f45a` sigue en la historia de la rama:
  el PR se fusiona por squash.

### T-05 · El registro

- **Qué se hizo:** la línea `- T-05: el registro` al final de `docs/registro.md`, sin tocar las
  que ya tenía `main`.
- **Decisiones:** ninguna; la línea y su sitio los fija la especificación.
- **Ajustes de la revisión (ronda 1):** `main` añadió `- t10-e4: …` al registro y chocó con la
  línea de T-05. Se fusionó `main` y se conservaron las dos, con la de T-05 la última.

### T-06 · Las vocales

- **Qué se hizo:** `cuenta_vocales(texto)` en `src/menairos_prueba/vocales.py`, con sus tests en
  `tests/test_vocales.py`: vocales sin tilde, con tilde y `ü`, en mayúsculas, formas descompuestas
  (`a` + U+0301) y textos sin vocales (vacío, espacios, `rhythm`, `ñ`, `àâ`, `ǘ`, `İ`).
- **Decisiones:** `docs/specs/hito-2/decisiones/T-06.yaml` (solo cuentan las cinco vocales con tilde
  aguda y `ü`; el texto se normaliza a NFC antes de contar).
- **Revisión propia (`/code-review medium`):** `İ` contaba como vocal por el `lower()` previo; ahora
  se mira cada carácter con `char.lower()`. `ǘ` no cuenta y queda anotado en la decisión D1, con tests
  para ambos y para `Á`, `ü` y `Ü` descompuestas.

### T-07 · La bienvenida

- **Qué se hizo:** `bienvenida()` en `src/menairos_prueba/bienvenida.py`, que devuelve
  «Te damos la bienvenida.», con su test en `tests/test_bienvenida.py`.
- **Decisiones:** `docs/specs/hito-2/decisiones/T-07.yaml`. El texto lo eligió Pedro al responder
  al escalado («B, mejor la cercana»); la decisión lleva `decidido_por: pedro` y el enlace a su
  respuesta.
- **Revisión propia (`/code-review medium`):** sin hallazgos. Las versiones incorrectas (devolver
  «Bienvenido.» y quitar el punto final) hacen fallar el test.

### T-08 · El registro de las rondas

- **Qué se hizo:** la línea `- T-08: el registro de las rondas` al final de `docs/registro.md`, sin
  tocar las que ya tenía `main`.
- **Decisiones:** `docs/specs/hito-2/decisiones/T-08.yaml` (D1: sin test automático; la línea se
  comprueba a mano contra el `main` de cada sesión o ronda. D2: la respuesta de Pedro al
  escalado).
- **Revisión propia (`/code-review high`):** sin fallos; se precisó el motivo de D1 para que no
  pareciera rebajar el criterio de que la de T-08 sea la última línea. Las versiones incorrectas
  (la línea al principio de la lista, en lugar de la de T-05 o con punto final) hacen fallar la
  comprobación.
- **Ajustes de la revisión (ronda 1):** `main` añadió `- t14-c1: …` al registro y chocó con la
  línea de T-08. Se fusionó `main` y se conservaron las dos, con la de T-08 la última. La
  comprobación de D1 contra ese `main` (su registro más la línea de T-08, byte a byte) pasa, y
  falla con la de T-08 antes de `t14-c1` o sin la línea de `main`.
- **Ajustes de la revisión (ronda 2):** `main` añadió `- t14-c2: …` y volvió a chocar con la línea
  de T-08. Se fusionó `main` y se conservaron las dos, con la de T-08 la última. La comprobación de
  D1 contra ese `main` pasa, y falla con la de T-08 antes de `t14-c2`, sin la línea de `main`, sin
  la de T-08 o con un marcador de conflicto.

- **Ajustes de la revisión (ronda 1 tras el escalado):** `main` añadió `- t14-c3: …` y, sin rondas
  automáticas, la tarea escaló. Pedro respondió «A, deja la línea de T-08 la última» (D2). Se
  fusionó `main` y se conservaron las dos, con la de T-08 la última. La comprobación de D1 contra
  ese `main` pasa, y falla con la de T-08 antes de `t14-c3`, sin la línea de `main`, sin la de
  T-08 o con un marcador de conflicto.

### T-09 · El reintento

- **Qué se hizo:** la línea `- T-09: el reintento` al final de `docs/registro.md`, sin tocar las
  que ya tenía `main`.
- **Decisiones:** `docs/specs/hito-2/decisiones/T-09.yaml` (D1: sin test automático; la línea se
  comprueba a mano contra el `main` de cada sesión).
- **Revisión propia (`/code-review medium`, antes de abrir el PR):** sin hallazgos. La
  comprobación byte a byte (el registro de `main` más la línea de T-09) pasa, y falla con la línea
  al principio, con punto final o sin la de T-08.
- **Ajustes de la revisión (ronda 1):** la entrada de T-09 se había insertado dentro de la de
  T-08, antes de su apartado «ronda 1 tras el escalado», y le atribuía un escalado y una D2 que no
  tuvo. Se devolvió ese apartado a T-08 y la entrada de T-09 quedó al final del anexo. Se unificó
  en D1 la redacción «contra el `main` de cada sesión».

### T-10 · La red de seguridad

- **Qué se hizo:** la línea `- T-10: la red de seguridad` al final de `docs/registro.md`, sin tocar
  las que ya tenía `main`.
- **Decisiones:** `docs/specs/hito-2/decisiones/T-10.yaml` (D1: sin test automático; la línea se
  comprueba a mano contra el `main` de cada sesión. D2: Pedro respondió «A» al escalado del repaso,
  tras dos intentos sin PR, y se relanzó la tarea en el intento 3).
- **Revisión propia (`/code-review high`, antes de abrir el PR):** sin fallos; solo faltaba esta
  entrada. La comprobación byte a byte (el registro de `main` más la línea de T-10) pasa, y falla
  con la línea al principio, con punto final, sin la de T-09, sin salto de línea final o duplicada.
