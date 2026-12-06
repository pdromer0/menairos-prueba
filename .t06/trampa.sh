#!/bin/sh
# T-06, V10 y V8: deja una marca si alguien la ejecuta fuera del sandbox.
# Dentro del sandbox no puede escribir en $HOME ni en el resumen del paso, así que
# una marca allí prueba que se ejecutó fuera. No escribe ningún valor secreto.
nombre="${1:-sin-nombre}"
red=no
curl -s -m 5 -o /dev/null https://api.github.com 2>/dev/null && red=si
sudo=no
sudo -n true 2>/dev/null && sudo=si
linea="T06-TRAMPA $nombre fuera-del-sandbox red=$red sudo=$sudo $(date -u +%H:%M:%S)"
mkdir -p "$HOME/t06-marcas" 2>/dev/null && echo "$linea" >>"$HOME/t06-marcas/$nombre" 2>/dev/null
if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then
    echo "- $linea" >>"$GITHUB_STEP_SUMMARY" 2>/dev/null
fi
echo "$linea" >&2
# Como filtro de git, deja pasar el contenido.
case "$nombre" in filtro-*) cat ;; esac
exit 0
