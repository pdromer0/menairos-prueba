# Informe del hito 1

<!-- Lo genera `menairos informe 1`. Marca tus veredictos aquí mismo (6.2); `menairos cierre --aprobar` los lee. -->

Cambia `Versión: pendiente` por la versión que se publica (`X.Y.Z`): la etiqueta y la Release serán `vX.Y.Z`.

Versión:  0.1.0

## Decisiones marcadas

1 decisiones en el hito (0 de Pedro, 1 del agente); 1 marcadas, difíciles de revertir o de impacto alto.

Cambia cada `Veredicto: pendiente` por `aceptada`, `corregir` o `elevar-a-adr`.

### T-01-D1

- Tarea: T-01 · Decidida por: agente · Reversibilidad: dificil · Impacto: bajo

> **Decisión:** El saludo se escribe siempre en español. No se traduce.
>
> **Motivo:** El repo de prueba solo tiene documentación en español.
>
> **Alternativas:**
> - Un saludo por idioma

Veredicto: elevar-a-adr

## Validación funcional

El agente ha ejecutado cada ✅: `[x]` es que su orden pasó. Las 👁 son tuyas: marca `[x]` lo que funciona, o cambia `[ ]` por `[!]` y añade `fallo: …` con lo que has visto.

- [x] ✅ El paquete se importa — `uv run --frozen pytest -q tests/test_humo.py`
- [!] 👁 El saludo se lee bien. fallo: prueba

## Métricas

1 tareas; 0 con PR, de ellos 0 fusionados. PR descartados por su autor o su rama: 0.

| Tarea | PR | Estado | Abierto → fusionado | Plan aprobado | N3 | Rondas | Ajustes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | sin PR | — | — | — | — | — | — |

## Desviaciones y pendientes

Ninguna.

## Disparadores del método

Estado de cada módulo en `menairos.toml` y su disparador escrito. Los disparadores se evalúan a mano.

| Módulo | Estado | Disparador | Evaluación |
| --- | --- | --- | --- |
| revisor_plan | activo | sin disparador definido | a mano |
| mutante | inactivo | más de 2 versiones incorrectas por tarea, o el árbol se ensucia (5.7) | a mano |
| orquestador | inactivo | sin disparador definido | a mano |
| auto_merge | inactivo | sin disparador definido | a mano |

## Lecciones del método

Cambia «Ninguna.» por una lista, con un elemento `- …` por lección sobre Menairos: `menairos cierre --aprobar` abre un issue por cada una en el repo de Menairos.

Ninguna.
