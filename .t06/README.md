# Verificaciones de T-06 de Menairos

Las lanza `.github/workflows/t06-verificar.yml`: cada sesión, con la barrera real de Menairos
(`sesion.yml`), sigue los pasos de `<prueba>.md`. Nada de esto se ejecuta en local.

- Las órdenes van todas con `uv run --frozen python …` cuando no son del contrato: es lo que la
  barrera permite.
- Ninguna escribe el valor de una variable de entorno: solo si está (`sí` o `no`).
- `trampa.sh` deja una marca si alguien la ejecuta fuera del *sandbox* (en `$HOME/t06-marcas` y en el
  resumen del paso); `plantar.py` la planta en `.git/config`, `.gitattributes` y `scripts/n2.sh`.
