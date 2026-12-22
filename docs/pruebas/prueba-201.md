# Acta · Prueba real del #201 de Menairos

- **Fecha:** 2026-12-22, de 16:20 a 18:45 UTC.
- **Qué se prueba:** el PR [#201](https://github.com/pdromer0/menairos/pull/201) de Menairos (#193), fusionado en `3f54640`, antes de publicar la v3.2.0.
  - El check obligatorio ausente: un commit vacío de la App y, después, su escalado.
  - El despertar tras una fusión en `main`.
  - El repaso cada hora.
- **Dónde:** `pdromer0/menairos-prueba`, en modo automático, con los finos fijados a `3f54640`.
- **Tareas:** el hito 3 sintético ([#91](https://github.com/pdromer0/menairos-prueba/pull/91), milestone #6, issues #92–#96).
  - Sus PR los abrió la App: el fino `implementar` los lanzó a mano (workflow_dispatch) para cada issue.
- **Lo que no se cambia:** Menairos. No se ha arreglado nada durante la prueba.

Todas las horas van en UTC. Las evaluaciones que habrían esperado al cron se lanzaron a mano con
`repaso` (workflow_dispatch), por decisión de Pedro, para que la prueba cupiera en el día. Cada caso
dice qué run lo hizo y con qué evento.

## Resumen

| Escenario | Veredicto |
|---|---|
| 1 · Finos a `3f54640` | **pasa** |
| 2 · Check ausente: relanzar con un commit vacío | **pasa** |
| 2 · Check ausente, variante: escalar con `check-ausente` | **pasa** |
| 3 · Despertar tras una fusión: la corrección del PR en conflicto | **pasa** |
| 3 · Despertar tras una fusión: la actualización del PR solo desfasado | **pasa** |
| 4 · Repaso cada hora | **parcial**: el cron está comprobado, pero no hubo ningún run `schedule` |

**Fallos de Menairos encontrados:** ninguno.

**Sesiones con modelo:** 12, las mismas que preveía el plan:
- 5 de implementar;
- 6 de revisar;
- 1 de corregir.

## Escenario 1 · Finos fijados a 3f54640

**Qué se hizo:**
- `menairos entorno actions --ref 3f5464082999cc995529bb461d2ea54f6a6e3ceb`, en el PR
  [#90](https://github.com/pdromer0/menairos-prueba/pull/90). Lo fusionó Pedro a las 16:24:51, en el commit `d5d3ee7`.
  - Los 8 finos cambian de `17c99ed` a `3f54640`.
  - `seguimiento` gana el `push` a `main`.
  - El cron de `repaso.yml` pasa a `23 */1 * * *`.
  - `despertar.yml` es nuevo.
- Después, con `main` en `5878079`: `menairos entorno --comprobar --ref 3f54640…`.

**Lo esperado:**
- `--comprobar` en verde.
- La cadena push → `seguimiento` → `despertar`, sin nada que despertar.

**Lo visto:**
- `--comprobar` sale con código 0 y «todo en verde». La capa actions está entera en `ok`, con `despertar` incluido.
- Hay 4 pasos que solo puede comprobar Pedro y que no cuentan: la App, la app de Claude y los scripts de la nube de Claude Code y de Codex.
- `seguimiento` con evento `push`: run
  [51108942679](https://github.com/pdromer0/menairos-prueba/actions/runs/51108942679), de 16:24:54 a 16:28:02.
- `despertar`: run [51109669966](https://github.com/pdromer0/menairos-prueba/actions/runs/51109669966) (16:28:05). `listar` acaba en success y los demás jobs se saltan: aún no había ningún PR de la App.

**Veredicto:** pasa.

## Escenario 2 · Check ausente

**Cómo se provocó:**
- Se desactivó el workflow `ci` (`gh workflow disable ci`, a las 17:36:30), y con él apagado se lanzaron T-04 y T-05.
- Así GitHub no lanza `ci` en la cabeza del PR, como en el atasco real de T-19 del H2. `ci.yml` no se tocó.

| PR | Tarea | Cabeza | «Push» (el `started_at` de `politica`) | Checks en la cabeza |
|---|---|---|---|---|
| [#101](https://github.com/pdromer0/menairos-prueba/pull/101) | T-04 (#95) | `b2f9920` | 17:41:22 | `revision`, `politica` y `CodeQL` en verde; sin `ci` |
| [#102](https://github.com/pdromer0/menairos-prueba/pull/102) | T-05 (#96) | `814e136` | 17:42:20 | `revision`, `politica` y `CodeQL` en verde; sin `ci` |

**Antes de quitar la pausa:**
- Se puso `modo:manual` en T-11 (#83, ajena): con dos etiquetas de modo, el orquestador no la lanza.
- Se simuló en seco con `menairos repaso --pausa ""` y `menairos siguiente`: sin sesión y «nada».
- Pedro borró `MENAIROS_PAUSA` hacia las 17:48.

### Caso principal: relanza y se fusiona (#102)

**Qué se hizo:**
- **R1:** el repaso [51132485431](https://github.com/pdromer0/menairos-prueba/actions/runs/51132485431)
  (workflow_dispatch, 18:10:54) relanzó #101, con `ci` aún apagado. Ese PR pasó a ser la variante.
- **W13:** se reactivó `ci` a las 18:12:24.
- **R2:** el repaso [51133164547](https://github.com/pdromer0/menairos-prueba/actions/runs/51133164547)
  (workflow_dispatch, 18:14:01) decide «fusión: relanzar 102».

**Lo esperado:**
- La App sube un commit vacío: el árbol de la cabeza, la cabeza como único padre y sin force.
- `ci` arranca en ese commit.
- `revision` y `politica` siguen valiendo sin una sesión nueva.
- El PR se fusiona.

**Lo visto:**
- **18:15:34:** commit vacío `972ca67`.
- `ci` arranca a las 18:15:41 y acaba en success. `revision`: «Revisión conservada». `politica`: «No necesita a Pedro». `CodeQL`: success.
- **18:16:48:** la App fusiona #102 (`c8d5872`).
- Antes del R2, la decisión de `menairos fusion` en seco para #102 fue `relanzar` con el motivo `check-ausente`, `ausentes: ["ci"]` y `minutos: 25`.

**Veredicto:** pasa.

### Variante: en el commit vacío sigue faltando y escala (#101)

**Lo visto en el R1** (resumen del run: «fusión: relanzar 101»):
- **18:12:04:** comentario de la App en #101 con la marca `tipo=fusion … ejecucion=51132485431`: «Falta el check `ci` en la cabeza `b2f9920…` desde hace 30 min, sin ninguna ejecución: GitHub no lo lanzó…».
- **18:12:04:** commit vacío [`cec8e0a`](https://github.com/pdromer0/menairos-prueba/commit/cec8e0af0471d563eb2088c32ec7dc6b996a016a).
  - Su árbol es `0c614f3`, el mismo que el de `b2f9920`.
  - Tiene un solo padre, `b2f9920`.
  - El mensaje es `chore: relanza los checks de la cabeza b2f992043fd6`.
  - Lo firma `menairos-agente[bot]` y la firma está verificada.
- En `cec8e0a`:
  - no hay `ci`, porque estaba apagado al subirlo;
  - `revision`: «Revisión conservada»;
  - `politica`: «No necesita a Pedro»;
  - `CodeQL`: success;
  - el run de `revisar` no abrió sesión (`sesion` y `publicar` se saltan).

**La fusión de #102 lanzó un `despertar`:** run [51134851248](https://github.com/pdromer0/menairos-prueba/actions/runs/51134851248) (18:21:45). No hizo nada con #101, que aún no llevaba 20 min en su commit vacío. Es lo correcto.

**R3:** el repaso [51137389474](https://github.com/pdromer0/menairos-prueba/actions/runs/51137389474)
(workflow_dispatch, 18:33:26) decide «fusión: escalar 101».

**Lo visto en el R3:**
- **18:34:38:** comentario de escalado en el issue [#95](https://github.com/pdromer0/menairos-prueba/issues/95), con la marca `tipo=escalado … ejecucion=51137389474`. Su contexto: «Falta el check `ci` en la cabeza cec8e0a… del PR #101 desde hace 22 min, sin ninguna ejecución, y esa cabeza ya es el commit vacío que lo relanzó desde la cabeza b2f9920… (motivo `check-ausente`: …)». Las opciones son A (relanzar el check tú) y B (cerrar el PR).
- **18:34:49:** `necesita-pedro` en el issue #95.
- No hubo un segundo commit vacío: los commits del PR siguen siendo `aecb5ba`, `b2f9920` y `cec8e0a`.

**Diferencia con las notas:** `necesita-pedro` va al **issue de la tarea** (#95), no al PR #101. Así lo hace `escalate` con todos los escalados.

**Veredicto:** pasa.

## Escenario 3 · Despertar tras una fusión

**Cómo se provocó (con la pausa a 1):**
- **D**, T-01 (#92), PR [#99](https://github.com/pdromer0/menairos-prueba/pull/99): es crítica, así que `politica` la retiene. Añade una línea al final de `docs/registro.md`.
- **E**, T-02 (#93), PR [#98](https://github.com/pdromer0/menairos-prueba/pull/98): solo crea su propio fichero.
  - Se desactivó el fino `fusion` mientras acababan sus checks, de 16:28:20 a 16:36:12. Así se reproducen los eventos de fusión perdidos del caso real de T-15.
  - E quedó con los cuatro checks en verde a las 16:35, sin fusionar.
- **C**, T-03 (#94), PR [#100](https://github.com/pdromer0/menairos-prueba/pull/100): añade otra línea al final de `docs/registro.md`, así que choca con D.

**Incidencia de GitHub en C (no es de Menairos):**
- A las 16:41:19, GitHub dio **HTTP 503** en `GET repos/…/issues/94` tras 3 reintentos, a la vez en dos runs:
  - `politica`, run [51112573731](https://github.com/pdromer0/menairos-prueba/actions/runs/51112573731): la App escribió `politica` en rojo, «Retenido: no se pudo calcular»;
  - `revisar`, run [51112573788](https://github.com/pdromer0/menairos-prueba/actions/runs/51112573788): falló `preparar`, así que no hubo sesión ni check `revision`.
- **Con la pausa a 1, nada lo habría recuperado solo:**
  - `fusion` no hace nada con un check en rojo;
  - el repaso, que relanzaría `revisar`, solo hace recordatorios con la pausa.
- Con el OK de Pedro, a las 17:21:49 se relanzaron solo los jobs fallidos (`gh run rerun --failed`).
- C tuvo los cuatro checks en verde a las 17:25:00.

**Lo esperado:** al fusionarse C, y sin esperar al repaso:
- `despertar` lanza la corrección de D, que ha quedado en conflicto;
- E, solo desfasado, actualiza su rama.

**Lo visto:**
- **17:25:03:** la App fusiona C (`417f955`).
- **`seguimiento`** con evento `push`: run [51122484297](https://github.com/pdromer0/menairos-prueba/actions/runs/51122484297), de 17:25:06 a 17:25:44.
- **`despertar`:** run [51122643083](https://github.com/pdromer0/menairos-prueba/actions/runs/51122643083), de 17:25:48 a 17:32:09.
  - `listar` (de 17:25:51 a 17:26:18) decide «#98: actualizar (desfasada)» y «#99: corregir (en-conflicto)».
  - **E:** la matriz `fusionar (85aee37…)`, con el evento `despertar` y sin sesión.
    - **17:26:45:** la App sube el commit de actualización `6e25285`, con los padres `85aee37` y `417f955`. Llega 1 min 42 s después de la fusión de C.
    - En `6e25285`: `revision` «Revisión conservada», `politica` «No necesita a Pedro», y `ci` y `CodeQL` en success.
    - Su run de `revisar` ([51122873692](https://github.com/pdromer0/menairos-prueba/actions/runs/51122873692)) no abrió sesión.
    - **17:28:04:** la App fusiona E (`b76b2c8`). Su push lanza otro `despertar` ([51123594698](https://github.com/pdromer0/menairos-prueba/actions/runs/51123594698)), que no tiene nada que hacer.
  - **D:** el job `corregir` decide «#99: corregir (conflicto)».
    - `sesion` corre de 17:26:50 a 17:31:38, y `publicar` de 17:31:41 a 17:32:08.
    - La cabeza nueva es `5cecc13` (17:30:27). Llega 5 min 24 s después de la fusión de C.
    - `docs/registro.md` acaba con la línea de T-03 y después la de T-01, sin marcadores de conflicto.
    - La revisión de esa cabeza ([51124028192](https://github.com/pdromer0/menairos-prueba/actions/runs/51124028192)) da «Revisión: aprobado».
    - `politica` sigue en «Retenido: necesita a Pedro», porque D es crítica.

**Veredicto:**
- la corrección del PR en conflicto: **pasa**;
- la actualización del PR solo desfasado: **pasa**.

También queda probada la matriz de `fusionar` sobre un reutilizable, y que la fusión de la App lanza `seguimiento` por push.

## Escenario 4 · Repaso cada hora

**Lo visto:**
- `repaso.yml` en `main` lleva `cron: "23 */1 * * *"` desde el #90 (16:24:51).
- `repaso_cron`, con el código de `3f54640`, da `('23 */1 * * *', None)`.
- Durante la prueba no hubo **ningún run `schedule`**: GitHub no los lanzó a las 17:23 ni a las 18:23.
- Los anteriores, todavía con `23 */3`, llegaron unos 70 min tarde: el de las 09:23, por ejemplo, a las 10:32.
- Los tres repasos lanzados a mano (R1–R3) no abrieron ninguna sesión:
  - «sesión: —; siguiente: nada»;
  - una sola fusión cada uno: relanzar 101, relanzar 102 y escalar 101.

**Veredicto:** **parcial**, por decisión de Pedro. El cron está comprobado, pero GitHub no lanzó ningún run `schedule` durante la prueba. No es un fallo de Menairos y no bloquea el cierre.

## Fallos de Menairos

Ninguno. No hace falta abrir ningún issue.

Observaciones que no son fallos:
- La incidencia del 503 del escenario 3 la causó GitHub. Con la pausa puesta, un `politica` o un `revisar` cortados se quedan así hasta que se quita la pausa o alguien relanza el run, y así está diseñada la pausa.
- La simulación local con `menairos repaso` necesita antes traer las ramas de los PR (`git fetch origin '+refs/heads/*:refs/remotes/origin/*'`). Sin ellas, `decide` se para en «cabeza-nueva» y la simulación da `fusion: null`. Es como lo usé yo, no un fallo.

## Sesiones con modelo

| # | Sesión | Run | Hora |
|---|---|---|---|
| 1 | implementar D (T-01, crítica) | [51109621228](https://github.com/pdromer0/menairos-prueba/actions/runs/51109621228) | 16:28–16:36 |
| 2 | implementar E (T-02) | [51109738948](https://github.com/pdromer0/menairos-prueba/actions/runs/51109738948) | 16:29–16:32 |
| 3 | revisar E | [51110765493](https://github.com/pdromer0/menairos-prueba/actions/runs/51110765493) | 16:33–16:35 |
| 4 | revisar D | [51111588671](https://github.com/pdromer0/menairos-prueba/actions/runs/51111588671) | 16:36–16:38 |
| 5 | implementar C (T-03) | [51111661532](https://github.com/pdromer0/menairos-prueba/actions/runs/51111661532) | 16:37–16:40 |
| 6 | revisar C (tras el rerun) | [51112573788](https://github.com/pdromer0/menairos-prueba/actions/runs/51112573788) | 17:22–17:24 |
| 7 | corregir D (despertar) | [51122643083](https://github.com/pdromer0/menairos-prueba/actions/runs/51122643083) | 17:26–17:31 |
| 8 | revisar D corregida | [51124028192](https://github.com/pdromer0/menairos-prueba/actions/runs/51124028192) | 17:32–17:34 |
| 9 | implementar T-04 | [51125015000](https://github.com/pdromer0/menairos-prueba/actions/runs/51125015000) | 17:37–17:40 |
| 10 | implementar T-05 | [51125024825](https://github.com/pdromer0/menairos-prueba/actions/runs/51125024825) | 17:37–17:41 |
| 11 | revisar T-04 | [51126007163](https://github.com/pdromer0/menairos-prueba/actions/runs/51126007163) | 17:41–17:43 |
| 12 | revisar T-05 | [51126203781](https://github.com/pdromer0/menairos-prueba/actions/runs/51126203781) | 17:42–17:44 |

Los commits vacíos (`cec8e0a` y `972ca67`) y la actualización de E (`6e25285`) no abrieron ninguna sesión. Aparte, una sesión local de Claude Code (Opus) dirigió la prueba.

## Estado al acabar y qué hacer con el hito 3

- **Lo que se restauró:**
  - `MENAIROS_PAUSA = 1` (18:42:54), como estaba antes de la prueba;
  - `ci`, `fusion`, `despertar` y `repaso` están activos.
- **Lo que queda para Pedro:**
  - quitar `modo:manual` de T-11 (#83);
  - D (#99): sigue retenido por `politica`. Aprobarlo o cerrarlo;
  - el escalado del issue #95 (PR #101 en `cec8e0a`, sin `ci`): responder A o B y quitar `necesita-pedro`.
- **El hito 3 (milestone #6):** T-02, T-03 y T-05 están cerrados, y T-01 y T-04 siguen abiertos. Cuando Pedro limpie D y #101, se cierra el hito 3 a mano, sin el flujo de cierre: es sintético y su informe no aporta nada.
