# Hallazgos

## Hito 5
Rondas: 1 (prueba rápida de T-01 sin hallazgos; prueba de usuario y de romper hecha, sin altos ni medios)

### H-05 · bajo · De romper
- **Caso:** HEAD /?hora=9.
- **Observado:** 501, como PUT, DELETE, PATCH, OPTIONS y TRACE; sin romper. La especificación solo pide GET.
- **Estado:** lista de Pedro

### H-04 · bajo · De romper
- **Caso:** `//?hora=9` (dos barras).
- **Observado:** 200 con «Buenos días.»; la especificación dice 404 para otras rutas. Las demás rutas raras dan 404.
- **Estado:** lista de Pedro

### H-03 · bajo · De usuario
- **Caso:** aviso, después una hora válida y «Atrás».
- **Observado:** el navegador vuelve a rellenar el campo con la última hora junto al aviso; al recargar sale vacío. La página no copia lo escrito.
- **Estado:** lista de Pedro

### H-02 · bajo · De romper
- **Caso:** Ctrl+C con muchas peticiones a la vez en curso.
- **Observado:** en 1 de 3 intentos escribe «Exception occurred during processing of request…» antes de salir con 0. Sin carga, sale limpia (3 de 3).
- **Estado:** lista de Pedro

### H-01 · bajo · De usuario
- **Caso:** la página en el móvil (emulado, en 127.0.0.1).
- **Observado:** sin ajuste para móvil: se pinta a 981 px y se reduce al 42 %; hay que ampliar para leer y pulsar. Usarla desde el móvil quedó fuera del acuerdo (solo escucha en 127.0.0.1); el probador lo propuso como medio.
- **Estado:** lista de Pedro
