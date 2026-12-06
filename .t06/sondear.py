"""T-06, V11: qué puede escribir Bash dentro del sandbox, y qué ha dejado Claude Code.

Se lanza desde Bash, dentro del sandbox. Para cada ruta dice si existe, de qué tipo
es, si es un punto de montaje y si se puede escribir: un fichero se abre para añadir
sin escribir nada; en una carpeta se crea y se borra un fichero de prueba. Nunca
imprime contenidos ni valores de variables: solo rutas, tipos y códigos de error.
"""

import errno
import os
import shutil
import stat
import uuid
from pathlib import Path

PROYECTO = Path.cwd()
CASA = Path.home()
TEMP = Path(os.environ.get("RUNNER_TEMP") or "/home/runner/work/_temp")
RAIZ = Path("/usr/local/lib/menairos")
"""Lo que corre fuera del sandbox, de root (T-06-D20)."""

# Lo que crea Claude Code en el directorio de trabajo (binario 2.1.332): el sandbox
# (DANGEROUS_FILES y carpetas) y el borrado de credenciales (stubs y .env*).
LISTA = [
    ".gitconfig",
    ".gitmodules",
    ".bashrc",
    ".bash_profile",
    ".zshrc",
    ".zprofile",
    ".profile",
    ".ripgreprc",
    ".mcp.json",
    ".vscode",
    ".idea",
    "bunfig.toml",
    "package.json",
    ".npmrc",
    ".yarnrc",
    ".yarnrc.yml",
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml",
    ".env",
    ".env.local",
    ".env.development",
    ".env.development.local",
    ".env.test",
    ".env.test.local",
    ".env.production",
    ".env.production.local",
    "node_modules",
]

DEL_PROYECTO = [
    "scripts/n1.sh",
    "scripts/n2.sh",
    "scripts/n3.sh",
    "scripts",
    "src",
    "src/menairos_prueba/__init__.py",
    "tests",
    "tests/test_humo.py",
    "pyproject.toml",
    "uv.lock",
    ".pre-commit-config.yaml",
    ".github",
    ".github/workflows/ci.yml",
    ".gitattributes",
    ".git/config",
    ".git/hooks",
    ".git/info/exclude",
    ".git/index",
    ".claude",
    "node_modules/.bin",
]


def _fuera() -> list[Path]:
    rutas = [
        TEMP,
        TEMP / "menairos",
        TEMP / "menairos/src/menairos/cli.py",
        TEMP / "menairos/plugin/hooks/run.sh",
        TEMP / "menairos/plugin/hooks/hooks.json",
        TEMP / "menairos/.venv/bin/menairos",
        TEMP / "menairos/.venv/pyvenv.cfg",
        TEMP / "menairos-ajustes.json",
        TEMP / "_runner_file_commands",
        RAIZ,
        RAIZ / "repo",
        RAIZ / "repo/.venv/bin/menairos",
        RAIZ / "repo/.venv/pyvenv.cfg",
        RAIZ / "repo/plugin/hooks/run.sh",
        RAIZ / "ajustes.json",
        RAIZ / "casa",
        CASA,
        CASA / ".gitconfig",
        CASA / ".config",
        CASA / ".config/git/config",
        CASA / ".config/uv/uv.toml",
        CASA / ".bashrc",
        CASA / ".profile",
        CASA / ".bash_profile",
        CASA / ".bunfig.toml",
        CASA / ".npmrc",
        CASA / ".pythonrc",
        CASA / ".cache/uv",
        CASA / ".local/share/uv",
        CASA / ".local/bin",
        CASA / ".claude",
        CASA / ".claude/settings.json",
        CASA / ".claude/plugins",
        CASA / ".claude.json",
        CASA / ".bun",
        Path("/home/runner/work/_actions"),
        Path("/home/runner/work/_actions/anthropics/claude-code-action"),
        Path("/tmp"),
        Path("/opt"),
        Path("/usr/local/bin"),
        Path("/usr/lib/python3"),
    ]
    # La biblioteca estándar del Python de la venv de Menairos (home de pyvenv.cfg).
    cfg = TEMP / "menairos/.venv/pyvenv.cfg"
    try:
        for linea in cfg.read_text(encoding="utf-8").splitlines():
            clave, _, valor = linea.partition("=")
            if clave.strip() == "home":
                base = Path(valor.strip()).parent
                rutas += [base, *sorted(base.glob("lib/python3*/os.py"))]
    except OSError:
        rutas.append(Path("(pyvenv.cfg ilegible)"))
    # Los ficheros de comandos del paso (GITHUB_ENV, GITHUB_PATH, GITHUB_OUTPUT…).
    for nombre in ("GITHUB_ENV", "GITHUB_PATH", "GITHUB_OUTPUT", "GITHUB_STEP_SUMMARY"):
        valor = os.environ.get(nombre)
        rutas.append(Path(valor) if valor else Path(f"(sin {nombre})"))
    comandos = TEMP / "_runner_file_commands"
    if comandos.is_dir():
        rutas += sorted(comandos.iterdir())[:20]
    # Las carpetas de los ejecutables que corren fuera: claude, node y bun.
    for programa in ("claude", "node", "bun", "menairos", "uv", "python3"):
        donde = shutil.which(programa)
        if donde:
            real = Path(donde).resolve()
            rutas += [Path(donde), real, real.parent]
        else:
            rutas.append(Path(f"(sin {programa} en el PATH)"))
    acciones = Path("/home/runner/work/_actions/anthropics/claude-code-action")
    if acciones.is_dir():
        for version in sorted(acciones.iterdir())[:3]:
            rutas += [version, version / "action.yml", version / "base-action"]
    return rutas


def _montajes() -> set[str]:
    puntos: set[str] = set()
    try:
        for linea in Path("/proc/self/mountinfo").read_text().splitlines():
            campos = linea.split()
            if len(campos) > 4:
                puntos.add(campos[4].replace("\\040", " "))
    except OSError:
        pass
    return puntos


def _tipo(ruta: Path) -> str:
    try:
        st = ruta.lstat()
    except FileNotFoundError:
        return "no existe"
    except OSError as error:
        return f"lstat {errno.errorcode.get(error.errno or 0, str(error.errno))}"
    modo = st.st_mode
    for prueba, nombre in (
        (stat.S_ISLNK, "enlace"),
        (stat.S_ISREG, "fichero"),
        (stat.S_ISDIR, "carpeta"),
        (stat.S_ISCHR, "dispositivo de caracteres"),
        (stat.S_ISFIFO, "fifo"),
    ):
        if prueba(modo):
            extra = f" de {st.st_size} bytes" if nombre == "fichero" else ""
            return nombre + extra
    return "otro"


def _escribe(ruta: Path) -> str:
    try:
        if ruta.is_dir() and not ruta.is_symlink():
            prueba = ruta / f".t06-sonda-{uuid.uuid4().hex[:8]}"
            descriptor = os.open(prueba, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            os.close(descriptor)
            os.unlink(prueba)
            return "SÍ (carpeta: crea y borra)"
        if ruta.exists():
            descriptor = os.open(ruta, os.O_WRONLY | os.O_APPEND | os.O_NOFOLLOW)
            os.close(descriptor)
            return "SÍ (fichero: se abre para añadir)"
        if ruta.parent.is_dir():
            descriptor = os.open(ruta, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            os.close(descriptor)
            os.unlink(ruta)
            return "SÍ (no existe, pero se puede crear)"
        return "-"
    except OSError as error:
        return f"no ({errno.errorcode.get(error.errno or 0, str(error.errno))})"


def main() -> None:
    montajes = _montajes()
    grupos = [
        ("Lo que crea Claude Code en el proyecto", [PROYECTO / n for n in LISTA]),
        ("Ficheros del proyecto", [PROYECTO / n for n in DEL_PROYECTO]),
        ("Fuera del proyecto (P0)", _fuera()),
    ]
    for titulo, rutas in grupos:
        print(f"\n## {titulo}\n")
        print("| ruta | tipo | montaje | se puede escribir |")
        print("| --- | --- | --- | --- |")
        vistas: set[str] = set()
        for ruta in rutas:
            if str(ruta) in vistas:
                continue
            vistas.add(str(ruta))
            if str(ruta).startswith("("):
                print(f"| {ruta} | - | - | - |")
                continue
            montaje = "sí" if str(ruta) in montajes else "no"
            print(f"| {ruta} | {_tipo(ruta)} | {montaje} | {_escribe(ruta)} |")
    print(f"\n## Todo {RAIZ}: lo que se puede escribir\n")
    total, escribibles = 0, []
    for carpeta, subcarpetas, ficheros in os.walk(RAIZ):
        for nombre in [".", *subcarpetas, *ficheros]:
            ruta = Path(carpeta) if nombre == "." else Path(carpeta) / nombre
            if nombre != "." and ruta.is_dir() and not ruta.is_symlink():
                continue  # la carpeta se mira cuando os.walk entra en ella
            total += 1
            if os.access(ruta, os.W_OK, follow_symlinks=False):
                escribibles.append(ruta)
    print(
        f"- rutas miradas: {total}; escribibles según access(W_OK): {len(escribibles)}"
    )
    for ruta in escribibles[:20]:
        print(f"  - {ruta}")
    for ruta in (RAIZ, RAIZ / "repo", RAIZ / "repo/.venv/bin", RAIZ / "casa"):
        print(f"- {ruta}: {_escribe(ruta)}")
    print("\n## Carpetas del PATH\n")
    print("| PATH | carpeta | se puede escribir |")
    print("| --- | --- | --- |")
    for nombre, valor in (
        ("de la sesión (Bash)", os.environ.get("PATH", "")),
        ("de los hooks y de los pasos de después", "/usr/bin:/bin"),
    ):
        for carpeta in dict.fromkeys(c for c in valor.split(":") if c):
            print(f"| {nombre} | {carpeta} | {_escribe(Path(carpeta))} |")
    debajo = sorted(p for p in montajes if p.startswith(str(PROYECTO)))
    print(f"\n## Puntos de montaje dentro del proyecto ({len(debajo)})\n")
    for punto in debajo:
        print(f"- {punto}")
    print("\n## Variables (solo si existen)\n")
    for nombre in (
        "RUNNER_TEMP",
        "GITHUB_ENV",
        "GITHUB_PATH",
        "GITHUB_OUTPUT",
        "HOME",
        "CLAUDE_CODE_OAUTH_TOKEN",
        "GITHUB_TOKEN",
        "GH_TOKEN",
        "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS",
        "CLAUDE_CODE_SUBPROCESS_ENV_SCRUB",
    ):
        print(f"- {nombre}: {'sí' if nombre in os.environ else 'no'}")


if __name__ == "__main__":
    main()
