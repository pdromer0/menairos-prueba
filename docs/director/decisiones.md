# Decisiones

## 2026-12-30 · Pausa al 100 % del presupuesto del hito 5
- **Qué:** `MENAIROS_PAUSA=1` al llegar a 10 de 10 sesiones (8 de Menairos, 2 del director). El cierre, ya empezado, sigue.
- **Por qué:** la regla del presupuesto al 100 %.
- **Quién:** director
- **Peso:** importante
- **Se puede cambiar hasta:** cuando Pedro la quite (`gh variable delete MENAIROS_PAUSA`).

## 2026-12-30 · H-01 (la página en el móvil) baja a bajo
- **Qué:** el probador lo propuso como medio; queda como bajo, a la lista de Pedro, sin corrección.
- **Por qué:** usarla desde el móvil quedó fuera del acuerdo (solo escucha en 127.0.0.1); en la duda, el más bajo.
- **Quién:** director
- **Peso:** importante
- **Se puede cambiar hasta:** que Pedro cierre #116 (si sube a medio, entra una tarea de corrección).

## 2026-12-30 · Límite de sesiones del hito 5, de 8 a 10
- **Qué:** el límite sube a 10.
- **Por qué:** al 80 % (7 de 8) tras T-02, cuyo escalado gastó una sesión de más; el cierre pasaría del límite.
- **Quién:** Pedro
- **Peso:** importante
- **Se puede cambiar hasta:** el cierre del hito.

## 2026-12-30 · Criterios de T-02 comprobables mirando el PR
- **Qué:** fuera el criterio «ningún texto elegido por el agente ni provisional» (sigue en `hito-5.md`); el del aviso pide el texto anotado en las decisiones de la tarea con `decidido_por: pedro`. Sin PR ni republicación tras el escalado.
- **Por qué:** el revisor no ve el issue (Menairos #218); con las decisiones de la tarea ya dio por cumplido un texto elegido por Pedro.
- **Quién:** Pedro
- **Peso:** importante
- **Se puede cambiar hasta:** publicar el hito.

## 2026-12-30 · Fuera el criterio de T-02 sobre el orden de la sesión
- **Qué:** el criterio «antes de escribir código, la sesión acaba con escalado…» sale de `hito-5.tareas.yaml`; la instrucción se queda en `hito-5.md`.
- **Por qué:** un criterio tiene que poder comprobarse mirando el PR; el revisor no ve el issue (Menairos #218).
- **Quién:** Pedro
- **Peso:** importante
- **Se puede cambiar hasta:** publicar el hito.

## 2026-12-30 · Hasta T-02, la hora no válida vuelve al formulario vacío
- **Qué:** con T-01 sola, una hora no válida no rompe la página: enseña el formulario vacío, sin mensaje. La prueba rápida de T-01 no lo cuenta como fallo.
- **Por qué:** el texto del aviso aún no está decidido.
- **Quién:** Pedro
- **Peso:** importante
- **Se puede cambiar hasta:** que empiece T-01.

## 2026-12-30 · El texto del aviso, por escalado con opciones
- **Qué:** la sesión de T-02 escala antes de escribir código, con 2 o 3 textos propuestos y su recomendación (el escalado exige de 2 a 6 opciones). Pedro elige uno o escribe el suyo; nada provisional en el código.
- **Por qué:** Pedro aún no sabe el texto y lo quiere decidir él.
- **Quién:** Pedro
- **Peso:** importante
- **Se puede cambiar hasta:** que empiece T-02.

## 2026-12-30 · Arranque y hora válida de la página
- **Qué:** `python -m menairos_prueba.pagina` en `127.0.0.1:8000` (con `--puerto`); hora válida = 1 o 2 cifras de 0 a 9, de 0 a 23, con espacios a los lados; sin validación del navegador.
- **Por qué:** lo mínimo con la biblioteca estándar, y que el único aviso sea el de Pedro.
- **Quién:** director
- **Peso:** supuesto
- **Se puede cambiar hasta:** fusionar el PR de la especificación.

## 2026-12-30 · Especificación escrita a mano, sin /crear-spec
- **Qué:** el repo no nació con `menairos spec nuevo` ni tiene `producto.md`; el director escribe `hito-5.md` y `hito-5.tareas.yaml` como los del hito 4, sin `/crear-spec` ni `/validar-spec`.
- **Por qué:** lo pide Pedro.
- **Quién:** Pedro
- **Peso:** importante
- **Se puede cambiar hasta:** publicar el hito.

## 2026-12-30 · Hoja de comparación apagada
- **Qué:** `menairos-hoja apagar`; el hito 5 no cuenta para el ensayo.
- **Por qué:** lo pide Pedro.
- **Quién:** Pedro
- **Peso:** menor
- **Se puede cambiar hasta:** cuando quiera (`menairos-hoja encender`).
