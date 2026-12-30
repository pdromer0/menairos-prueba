# Informe del hito 5

<!-- Lo genera `menairos informe 5`. Marca tus veredictos aquí mismo (6.2); `menairos cierre --aprobar` los lee. -->

Cambia `Versión: pendiente` por la versión que se publica (`X.Y.Z`): la etiqueta y la Release serán `vX.Y.Z`.

Versión: pendiente

## Decisiones marcadas

6 decisiones en el hito (1 de Pedro, 5 del agente); 0 marcadas, difíciles de revertir o de impacto alto.

Ninguna decisión marcada.

## Validación funcional

El agente ha ejecutado cada ✅: `[x]` es que su orden pasó. Las 👁 son tuyas: marca `[x]` lo que funciona (con un matiz, añade `nota: …` detrás), o cambia `[ ]` por `[!]` y añade `fallo: …` con lo que has visto.

En el PR de cierre de Actions, marca cada ✅ por su id en tu «Request changes»: `V2: al siguiente hito` para una que falla, y `V3: relanzar`, `V3: pasa` o `V3: falla` para una no-ejecutada.

- [x] ✅ La página del saludo — `uv run --frozen pytest -q tests/test_pagina.py`
  Comprobación `V1`: pasa <!-- menairos:comprobacion id=V1 resultado=pasa -->
- [ ] 👁 La página en el navegador — con `uv run python -m menairos_prueba.pagina`, abrir `http://127.0.0.1:8000/`, escribir `9` y ver «Buenos días.»; escribir `25` y ver el aviso que eligió Pedro, con el formulario vacío.

## Métricas

3 tareas; 2 con PR, de ellos 2 fusionados. PR descartados por su autor o su rama: 0.

| Tarea | PR | Estado | Abierto → fusionado | Plan aprobado | N3 | Rondas | Ajustes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | [#118](https://github.com/pdromer0/menairos-prueba/pull/118) | fusionado | 0:04:02 | 2026-12-30T12:13:06Z | 8 s | 0 | no |
| T-02 | [#119](https://github.com/pdromer0/menairos-prueba/pull/119) | fusionado | 0:04:12 | sin dato | sin dato | 0 | no |
| T-03 | sin PR | — | — | — | — | — | — |

## Métricas de la especificación

Salen del Resumen de `docs/specs/revision-hito-5.md`. El tiempo de Pedro se mide con marcas de hora y es una cota superior; se corrige en ese informe. Sin un informe de formato 2, todo sale como «sin dato».

- **Tiempo de Pedro:** sin dato
- **Vueltas:** sin dato
- **Pasadas:** sin dato
- **Hallazgos:** sin dato
- **Hallazgos que le llegaron a Pedro:** sin dato
- **Revocado por Pedro:** sin dato

## Consumo y guardarraíles

5 sesiones con métricas (5 de las tareas); duración 0:16:18 y 159 turnos, sin dato en 0 y 0.

| Tarea | Papel | Intento | Ejecución | Duración | Turnos |
| --- | --- | --- | --- | --- | --- |
| T-01 | implementar | 1 | 52746968681 | 0:07:55 | 79 |
| T-01 | revisar | 1 | 52748828067 | 0:01:55 | 11 |
| T-02 | implementar | 1 | 52749465792 | 0:00:34 | 11 |
| T-02 | implementar | 2 | 52751337919 | 0:04:02 | 45 |
| T-02 | revisar | 1 | 52752514352 | 0:01:51 | 13 |

**Tokens por modelo**

| Modelo | Entrada | Salida | Caché leída | Caché creada |
| --- | --- | --- | --- | --- |
| `claude-opus-5-5` | 62 | 21478 | 624029 | 113920 |
| `claude-sonnet-5-5` | 200 | 55217 | 5454776 | 228012 |

**Disparos de las sesiones**

Ninguno.

**Denegaciones**

`Bash` 15

**Órdenes denegadas, por programa**

`otro` (3) · `menairos` (2) · `mkdir` (2) · `sed` (2) · `cat` (1) · `cd` (1) · `cp` (1) · `date` (1) · `ls` (1) · `python3` (1)

**Avisos de las sesiones**

2 en total: `n3-sin-dato` 1, `plan-sin-dato` 1.

- T-02 · implementar · intento 2: `plan-sin-dato`
- T-02 · implementar · intento 2: `n3-sin-dato`

**Presupuesto del día**

Ningún aviso.

**Hito**

Sin disparo: 5 sesiones de las tareas.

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
