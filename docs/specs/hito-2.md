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

## Anexo de implementación

### T-01 · El saludo con nombre

- **Código:** `src/menairos_prueba/saludo.py`, con `saludo(nombre)`, que recorta `nombre` con
  `str.strip()` y lanza `ValueError` si queda vacío. No se reexporta desde el paquete.
- **Tests:** `tests/test_saludo.py`, parametrizados: 7 nombres válidos (con espacios, tabuladores,
  saltos y NBSP en los extremos, dos espacios internos, minúsculas y un solo carácter) y 4 vacíos
  (`""`, espacios, `"\t\n"` y `"\xa0"`).
- **Decisiones:** [T-01.yaml](hito-2/decisiones/T-01.yaml). D1: los extremos se recortan con
  `strip()` (todo el espacio en blanco Unicode; U+200B y U+FEFF no cuentan). D2: sin comprobación
  de tipo. D3: el mensaje del error en inglés.
- **Versiones incorrectas probadas:** sin `strip`, `strip(" ")`, comprobar el vacío antes de
  recortar, sin punto final, `TypeError`, normalizar el interior, `.title()` y `.capitalize()`.
  Todas hacen fallar algún test.
