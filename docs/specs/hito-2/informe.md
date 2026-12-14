# Informe del hito 2

<!-- Lo genera `menairos informe 2`. Marca tus veredictos aquí mismo (6.2); `menairos cierre --aprobar` los lee. -->

Cambia `Versión: pendiente` por la versión que se publica (`X.Y.Z`): la etiqueta y la Release serán `vX.Y.Z`.

Versión: pendiente

## Decisiones marcadas

12 decisiones en el hito (3 de Pedro, 9 del agente); 0 marcadas, difíciles de revertir o de impacto alto.

Ninguna decisión marcada.

## Validación funcional

El agente ha ejecutado cada ✅: `[x]` es que su orden pasó. Las 👁 son tuyas: marca `[x]` lo que funciona (con un matiz, añade `nota: …` detrás), o cambia `[ ]` por `[!]` y añade `fallo: …` con lo que has visto.

En el PR de cierre de Actions, marca cada ✅ por su id en tu «Request changes»: `V2: al siguiente hito` para una que falla, y `V3: relanzar`, `V3: pasa` o `V3: falla` para una no-ejecutada.

- [ ] ✅ El saludo — `uv run --frozen pytest -q tests/test_saludo.py`
  Comprobación `V1`: falla <!-- menairos:comprobacion id=V1 resultado=falla -->
  No pasa: salió con código 4.

## Métricas

10 tareas; 10 con PR, de ellos 9 fusionados. PR descartados por su autor o su rama: 0.

| Tarea | PR | Estado | Abierto → fusionado | Plan aprobado | N3 | Rondas | Ajustes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | [#22](https://github.com/pdromer0/menairos-prueba/pull/22) | cerrado | sin fusionar | 2026-12-06T19:21:56Z | 1 s | 0 | no |
| T-01 | [#30](https://github.com/pdromer0/menairos-prueba/pull/30) | cerrado | sin fusionar | 2026-12-07T13:55:23Z | 4 s | 0 | no |
| T-02 | [#40](https://github.com/pdromer0/menairos-prueba/pull/40) | cerrado | sin fusionar | sin dato | sin dato | 0 | no |
| T-02 | [#42](https://github.com/pdromer0/menairos-prueba/pull/42) | fusionado | 3:19:40 | sin dato | 487 s | 0 | sí |
| T-03 | [#44](https://github.com/pdromer0/menairos-prueba/pull/44) | fusionado | 0:13:18 | sin dato | sin dato | 0 | no |
| T-04 | [#49](https://github.com/pdromer0/menairos-prueba/pull/49) | fusionado | 0:38:05 | sin dato | ilegible | 0 | sí |
| T-05 | [#47](https://github.com/pdromer0/menairos-prueba/pull/47) | fusionado | 0:08:07 | sin dato | 1 s | 0 | sí |
| T-06 | [#57](https://github.com/pdromer0/menairos-prueba/pull/57) | fusionado | 0:03:30 | 2026-12-08T19:32:17Z | 6 s | 0 | no |
| T-07 | [#66](https://github.com/pdromer0/menairos-prueba/pull/66) | fusionado | 0:03:31 | 2026-12-09T14:07:51Z | 2 s | 0 | no |
| T-08 | [#67](https://github.com/pdromer0/menairos-prueba/pull/67) | fusionado | 0:51:12 | ilegible | 4 s | 0 | sí |
| T-09 | [#74](https://github.com/pdromer0/menairos-prueba/pull/74) | fusionado | 0:24:38 | ilegible | 11 s | 0 | sí |
| T-10 | [#75](https://github.com/pdromer0/menairos-prueba/pull/75) | fusionado | 0:08:08 | 2026-12-10T10:46:03Z | 4 s | 0 | no |

## Consumo y guardarraíles

39 sesiones con métricas (38 de las tareas); duración 1:32:41 y 1032 turnos, sin dato en 1 y 1.

| Tarea | Papel | Intento | Ejecución | Duración | Turnos |
| --- | --- | --- | --- | --- | --- |
| T-01 | implementar | 2 | 47690540151 | 0:06:58 | 81 |
| T-01 | revisar | 1 | 47797089455 | 0:01:13 | 11 |
| T-01 | revisar | 1 | 47799354104 | 0:01:34 | 11 |
| T-01 | revisar | 1 | 47801160980 | 0:01:24 | 10 |
| T-01 | revisar | 1 | 47801376980 | 0:01:33 | 11 |
| T-01 | implementar | 1 | 47834775512 | 0:08:43 | 78 |
| T-01 | revisar | 1 | 47836748209 | 0:01:09 | 10 |
| T-01 | revisar | 1 | 47841506143 | 0:01:22 | 11 |
| T-02 | revisar | 1 | 48022825181 | 0:01:32 | 10 |
| T-02 | corregir | 1 | 48051236461 | 0:10:39 | 40 |
| T-02 | revisar | 1 | 48053292404 | 0:01:23 | 11 |
| T-03 | revisar | 1 | 48057305619 | 0:00:57 | 11 |
| T-04 | revisar | 1 | 48065087741 | 0:01:06 | 9 |
| T-04 | corregir | 1 | 48065632563 | 0:04:09 | 50 |
| T-04 | revisar | 1 | 48066729403 | 0:01:14 | 12 |
| T-05 | revisar | 1 | 48061215562 | 0:00:59 | 12 |
| T-05 | corregir | 1 | 48061347958 | 0:01:29 | 27 |
| T-05 | revisar | 1 | 48062155347 | 0:00:53 | 10 |
| T-06 | implementar | 1 | 48142204803 | 0:03:42 | 62 |
| T-06 | revisar | 1 | 48143943421 | 0:01:09 | 11 |
| T-07 | implementar | 1 | 48314280387 | 0:00:38 | 8 |
| T-07 | implementar | 2 | 48318036423 | 0:00:39 | 8 |
| T-07 | implementar | 3 | 48319310218 | 0:02:17 | 40 |
| T-07 | revisar | 1 | 48320585826 | 0:01:16 | 13 |
| T-08 | implementar | 1 | 48321284531 | 0:06:06 | 68 |
| T-08 | revisar | 1 | 48323302397 | 0:00:56 | 11 |
| T-08 | corregir | 1 | 48324574491 | 0:02:44 | 46 |
| T-08 | revisar | 1 | 48325581146 | 0:00:55 | 10 |
| T-08 | corregir | 1 | 48326885042 | 0:02:26 | 36 |
| T-08 | revisar | 1 | 48327892986 | 0:00:57 | 11 |
| T-08 | corregir | 1 | 48331605769 | 0:03:21 | 62 |
| T-08 | revisar | 1 | 48332788995 | 0:00:58 | 11 |
| T-09 | implementar | 1 | 48500320603 | 0:03:31 | 53 |
| T-09 | revisar | 1 | 48501720565 | 0:01:09 | 12 |
| T-09 | corregir | 1 | 48503682300 | 0:03:01 | 45 |
| T-09 | revisar | 1 | 48504562758 | 0:01:04 | 11 |
| T-10 | implementar | 3 | 48527270000 | 0:06:22 | 87 |
| T-10 | revisar | 1 | 48529056672 | 0:00:58 | 12 |
| cierre | cerrar | 1 | 49270806615 | sin dato | sin dato |

**Tokens por modelo**

| Modelo | Entrada | Salida | Caché leída | Caché creada |
| --- | --- | --- | --- | --- |
| `claude-opus-5-5` | 1434 | 335514 | 23342473 | 1690094 |
| `claude-sonnet-5-5` | 458 | 74929 | 9285539 | 469732 |

**Disparos de las sesiones**

Ninguno.
Sin evaluar en 38 sesiones.

**Denegaciones**

Ninguna.
Sin dato en 38 sesiones.

**Presupuesto del día**

- 2026-12-09: agotado

**Hito**

Sin disparo: 38 sesiones de las tareas.

## Desviaciones y pendientes

La comprobación del saludo (V1) falla porque el #19 (T-01) se cerró sin implementar; es un caso preparado para las pruebas reales del cierre de T-18 de Menairos.

## Disparadores del método

Estado de cada módulo en `menairos.toml` y su disparador escrito. Los disparadores se evalúan a mano.

| Módulo | Estado | Disparador | Evaluación |
| --- | --- | --- | --- |
| revisor_plan | activo | sin disparador definido | a mano |
| mutante | inactivo | más de 2 versiones incorrectas por tarea, o el árbol se ensucia (5.7) | a mano |
| orquestador | inactivo | sin disparador definido | a mano |
| auto_merge | inactivo | sin disparador definido | a mano |

## Ajustes propuestos

Los propone un script sin modelo. Acepta o rechaza cada uno en tu «Request changes» del PR de cierre (`A1: acepto`, `A2: rechazo`): el que no cites queda rechazado, y los aceptados se escriben en `menairos.toml`.

Ninguno.

## Lecciones del método

Cambia «Ninguna.» por una lista, con un elemento `- …` por lección sobre Menairos: `menairos cierre --aprobar` abre un issue por cada una en el repo de Menairos.

Ninguna.
