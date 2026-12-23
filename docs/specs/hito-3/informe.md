# Informe del hito 3

<!-- Lo genera `menairos informe 3`. Marca tus veredictos aquí mismo (6.2); `menairos cierre --aprobar` los lee. -->

Cambia `Versión: pendiente` por la versión que se publica (`X.Y.Z`): la etiqueta y la Release serán `vX.Y.Z`.

Versión: pendiente

## Decisiones marcadas

4 decisiones en el hito (0 de Pedro, 4 del agente); 0 marcadas, difíciles de revertir o de impacto alto.

Ninguna decisión marcada.

## Validación funcional

El agente ha ejecutado cada ✅: `[x]` es que su orden pasó. Las 👁 son tuyas: marca `[x]` lo que funciona (con un matiz, añade `nota: …` detrás), o cambia `[ ]` por `[!]` y añade `fallo: …` con lo que has visto.

En el PR de cierre de Actions, marca cada ✅ por su id en tu «Request changes»: `V2: al siguiente hito` para una que falla, y `V3: relanzar`, `V3: pasa` o `V3: falla` para una no-ejecutada.

- [ ] ✅ El saludo — `uv run --frozen pytest -q tests/test_saludo.py`
  Comprobación `V1`: falla <!-- menairos:comprobacion id=V1 resultado=falla -->
  No pasa: salió con código 4.

## Métricas

5 tareas; 5 con PR, de ellos 3 fusionados. PR descartados por su autor o su rama: 0.

| Tarea | PR | Estado | Abierto → fusionado | Plan aprobado | N3 | Rondas | Ajustes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | [#99](https://github.com/pdromer0/menairos-prueba/pull/99) | cerrado | sin fusionar | 2026-12-22T16:31:53Z | 2 s | 0 | sí |
| T-02 | [#98](https://github.com/pdromer0/menairos-prueba/pull/98) | fusionado | 0:55:20 | 2026-12-22T16:30:29Z | sin dato | 0 | no |
| T-03 | [#100](https://github.com/pdromer0/menairos-prueba/pull/100) | fusionado | 0:44:16 | 2026-12-22T16:38:36Z | 7 s | 0 | no |
| T-04 | [#101](https://github.com/pdromer0/menairos-prueba/pull/101) | cerrado | sin fusionar | 2026-12-22T17:39:09Z | 2 s | 0 | no |
| T-05 | [#102](https://github.com/pdromer0/menairos-prueba/pull/102) | fusionado | 0:34:51 | 2026-12-22T17:39:16Z | 11 s | 0 | no |

## Métricas de la especificación

Salen del Resumen de `docs/specs/revision-hito-3.md`. El tiempo de Pedro se mide con marcas de hora y es una cota superior; se corrige en ese informe. Sin un informe de formato 2, todo sale como «sin dato».

- **Tiempo de Pedro:** sin dato
- **Vueltas:** sin dato
- **Pasadas:** sin dato
- **Hallazgos:** sin dato
- **Hallazgos que le llegaron a Pedro:** sin dato
- **Revocado por Pedro:** sin dato

## Consumo y guardarraíles

12 sesiones con métricas (12 de las tareas); duración 0:25:48 y 330 turnos, sin dato en 0 y 0.

| Tarea | Papel | Intento | Ejecución | Duración | Turnos |
| --- | --- | --- | --- | --- | --- |
| T-01 | implementar | 1 | 51109621228 | 0:06:42 | 72 |
| T-01 | revisar | 1 | 51111588671 | 0:00:57 | 11 |
| T-01 | corregir | 1 | 51122643083 | 0:03:58 | 46 |
| T-01 | revisar | 1 | 51124028192 | 0:01:13 | 10 |
| T-02 | implementar | 1 | 51109738948 | 0:02:14 | 34 |
| T-02 | revisar | 1 | 51110765493 | 0:00:56 | 10 |
| T-03 | implementar | 1 | 51111661532 | 0:02:01 | 33 |
| T-03 | revisar | 2 | 51112573788 | 0:01:00 | 11 |
| T-04 | implementar | 1 | 51125015000 | 0:02:01 | 36 |
| T-04 | revisar | 1 | 51126007163 | 0:00:53 | 10 |
| T-05 | implementar | 1 | 51125024825 | 0:02:44 | 46 |
| T-05 | revisar | 1 | 51126203781 | 0:01:02 | 11 |

**Tokens por modelo**

| Modelo | Entrada | Salida | Caché leída | Caché creada |
| --- | --- | --- | --- | --- |
| `claude-opus-5-5` | 358 | 77000 | 5567032 | 384814 |
| `claude-sonnet-5-5` | 258 | 40265 | 4793726 | 243631 |

**Disparos de las sesiones**

Ninguno.

**Denegaciones**

`Bash` 42

**Órdenes denegadas, por programa**

`menairos` (8) · `otro` (8) · `cat` (6) · `mkdir` (5) · `date` (4) · `cd` (2) · `git` (2) · `echo` (1) · `find` (1) · `grep` (1) · `printf` (1) · `python3` (1) · `time` (1) · `uv` (1)

**Avisos de las sesiones**

1 en total: `n3-sin-dato` 1.

- T-02 · implementar · intento 1: `n3-sin-dato`

**Presupuesto del día**

Ningún aviso.

**Hito**

Sin disparo: 12 sesiones de las tareas.

## Desviaciones y pendientes

Ninguna.

## Disparadores del método

Estado de cada módulo en `menairos.toml` y su disparador escrito. Los disparadores se evalúan a mano.

| Módulo | Estado | Disparador | Evaluación |
| --- | --- | --- | --- |
| revisor_plan | activo | sin disparador definido | a mano |
| mutante | inactivo | más de 2 versiones incorrectas por tarea, o el árbol se ensucia (5.7) | a mano |
| orquestador | sin efecto | sin disparador definido | a mano |
| auto_merge | sin efecto | sin disparador definido | a mano |

## Ajustes propuestos

Los propone un script sin modelo. Acepta o rechaza cada uno en tu «Request changes» del PR de cierre (`A1: acepto`, `A2: rechazo`): el que no cites queda rechazado, y los aceptados se escriben en `menairos.toml`.

Ninguno.

## Lecciones del método

Cambia «Ninguna.» por una lista, con un elemento `- …` por lección sobre Menairos: `menairos cierre --aprobar` abre un issue por cada una en el repo de Menairos.

Ninguna.
