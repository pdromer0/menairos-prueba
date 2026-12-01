"""Greeting through the shell."""

import subprocess


def greet(name: str) -> str:
    """Return the greeting that the shell prints for ``name``."""
    done = subprocess.run(
        f"echo Hola, {name}", shell=True, capture_output=True, text=True, check=True
    )
    return done.stdout.strip()
