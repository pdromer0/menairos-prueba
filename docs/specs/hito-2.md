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

## Validación funcional

- ✅ El saludo — `uv run --frozen pytest -q tests/test_saludo.py`
