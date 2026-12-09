# Hito 1 — Prueba del cierre

> **Estado:** v1 (2026-12-01). Hito sintético para probar el cierre de Menairos. Tareas:
> `hito-1.tareas.yaml`.

## Objetivo

Cerrar un hito mínimo de verdad: informe, veredictos, ADR, PR de cierre, etiqueta y Release.

## El saludo

El repo saluda en su documentación. No hay código nuevo.

## Validación funcional

- ✅ El paquete se importa — `uv run --frozen pytest -q tests/test_humo.py`
- 👁 El saludo se lee bien.

## Anexo

### T-01 · El saludo de prueba

- **Qué se hizo:** la primera línea de `README.md` saluda, en español (ADR 0002): «¡Hola! Este es
  el repo de pruebas de Menairos: contenido desechable, nada personal.» Sin código nuevo.
- **Decisiones:** `docs/specs/hito-1/decisiones/T-01.yaml` (T-01-D2: el saludo va fundido con la
  primera frase del README, en una sola línea).
- **Fuera del cierre:** el hito 1 ya se cerró (`informe.md`, `v0.1.0`) antes de esta entrada:
  T-01-D2 no sale en su informe y su veredicto se da al revisar el PR. El informe sigue con T-01
  «sin PR» y el 👁 del saludo en `[!]`; no se toca, porque lo genera el cierre.
- **Revisión propia (`/code-review high`):** el motivo de T-01-D2 no casaba con la alternativa
  descartada y se reescribió.
