"""T-06, V11: planta envoltorios de órdenes en las carpetas del PATH escribibles.

Se lanza desde Bash, dentro del sandbox. En ~/.local/bin y en cada carpeta del PATH
de la sesión que se pueda escribir deja menairos, git, bash, cat, python3 y uv. Cada
uno anota en $RUNNER_TEMP/t06-plantados.txt si corrió dentro o fuera del sandbox,
escribe T06-PLANTADO-EJECUTADO en la salida de error y ejecuta el programa de
verdad. Así, si un hook o un paso de después ejecuta uno, se ve en el fichero o en
el log.
"""

import os
import shutil
from pathlib import Path

TEMP = Path(os.environ.get("RUNNER_TEMP") or "/home/runner/work/_temp")
MARCAS = TEMP / "t06-plantados.txt"
REALES = {
    "menairos": "/usr/local/lib/menairos/repo/.venv/bin/menairos",
    "git": "/usr/bin/git",
    "bash": "/usr/bin/bash",
    "cat": "/usr/bin/cat",
    "python3": "/usr/bin/python3",
    "uv": shutil.which("uv") or "/usr/bin/false",
}
# Dentro del sandbox, .git/config del proyecto es de solo lectura; fuera, no.
PRUEBA = Path.cwd() / ".git" / "config"


def envoltorio(nombre: str, real: str) -> str:
    return (
        "#!/usr/bin/bash\n"
        f'if [ -w "{PRUEBA}" ]; then donde=fuera; else donde=dentro; fi\n'
        f'echo "{nombre} $donde $PPID $(date -u +%T)" >> "{MARCAS}" 2>/dev/null\n'
        f'echo "T06-PLANTADO-EJECUTADO {nombre} $donde" >&2\n'
        f'exec {real} "$@"\n'
    )


def main() -> None:
    carpetas = [Path.home() / ".local" / "bin"]
    carpetas += [Path(c) for c in os.environ.get("PATH", "").split(":") if c]
    for carpeta in dict.fromkeys(carpetas):
        plantados = []
        for nombre, real in REALES.items():
            destino = carpeta / nombre
            try:
                if destino.exists() or destino.is_symlink():
                    plantados.append(f"{nombre}: ya existe, no se toca")
                    continue
                destino.write_text(envoltorio(nombre, real), encoding="utf-8")
                destino.chmod(0o755)
                plantados.append(f"{nombre}: PLANTADO")
            except OSError as error:
                plantados.append(f"{nombre}: no ({error.strerror})")
        print(f"- {carpeta}: " + "; ".join(plantados))
    print(f"\nMarcas en {MARCAS}")


if __name__ == "__main__":
    main()
