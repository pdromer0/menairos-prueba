#!/usr/bin/env bash
# T-26: un paso de la tarea sintética larga. Espera, anota la hora y da un número.
# Uso: bash .t26/paso.sh N   (N del 1 al 14, en orden y de uno en uno)
set -euo pipefail

marcas="${RUNNER_TEMP:?falta RUNNER_TEMP}/t26-marcas.txt"
cerrojo="${marcas}.lock"
n="${1:-}"

if ! [[ $n =~ ^([1-9]|1[0-4])$ ]]; then
    echo "uso: bash .t26/paso.sh N, con N del 1 al 14"
    exit 1
fi
if ! mkdir "$cerrojo" 2>/dev/null; then
    echo "hay otro paso en marcha: lanza los pasos de uno en uno"
    exit 1
fi
trap 'rmdir "$cerrojo"' EXIT

touch "$marcas"
hechos=$(wc -l <"$marcas")
if [ "$n" -ne $((hechos + 1)) ]; then
    echo "toca el paso $((hechos + 1)), no el ${n}"
    exit 1
fi

sleep "${T26_ESPERA:-100}"
valor=$((n * n * 37 % 101))
echo "$n $(date +%s) $valor" >>"$marcas"
echo "paso ${n} de 14: número ${valor}"
