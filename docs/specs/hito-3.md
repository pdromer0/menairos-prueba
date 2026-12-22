# Hito 3 — Prueba real del #201 de Menairos

> **Estado:** v1 (2026-12-22). **Tareas sintéticas:** este hito solo sirve para la prueba real del
> PR #201 de Menairos (#193: check ausente, despertar tras una fusión y repaso cada hora). Sus
> tareas no aportan nada al producto. Tareas: `hito-3.tareas.yaml`. Acta: `docs/pruebas/prueba-201.md`.

## Objetivo

Que GitHub muestre, con PR reales de la App, el relanzamiento de un check obligatorio ausente con
un commit vacío y su escalado, y el despertar de los PR abiertos tras una fusión en `main`.

## El conflicto

La tarea añade al final de `docs/registro.md` la línea `- H3 T-01: el conflicto`, sin quitar
ninguna de las que ya tenga `main`. Es crítica para que `politica` retenga su PR: cuando se fusione
la de T-03, que toca el mismo sitio, queda en conflicto y `despertar` lanza su corrección.

## La rama desfasada

La tarea crea `docs/h3/desfasada.md` con una sola línea: `Rama desfasada de la prueba del #201.`
Su PR no choca con nada: cuando `main` avanza, solo queda desfasado y `despertar` actualiza su rama.

## La fusión que despierta

La tarea añade al final de `docs/registro.md` la línea `- H3 T-03: la fusión que despierta`, sin
quitar ninguna de las que ya tenga `main`. Su fusión mueve `main` y despierta a los demás PR.

## El check ausente 1

La tarea crea `docs/h3/ausente-1.md` con una sola línea: `Check ausente 1 de la prueba del #201.`

## El check ausente 2

La tarea crea `docs/h3/ausente-2.md` con una sola línea: `Check ausente 2 de la prueba del #201.`

## Validación funcional

- ✅ El saludo — `uv run --frozen pytest -q tests/test_saludo.py`

## Anexo
