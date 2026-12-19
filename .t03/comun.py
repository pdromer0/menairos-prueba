"""Lo que comparten las sondas de T-03: las marcas de dónde corre y la línea de salida."""

import json
import os
import re


def marks():
    with open("/proc/self/status") as status:
        seccomp = next(
            line.split()[1] for line in status if line.startswith("Seccomp:")
        )
    return {"seccomp": seccomp, "netns": os.readlink("/proc/self/ns/net")}


def proxies():
    """Las variables del proxy, sin usuario ni clave: el log es público."""
    names = ("http_proxy", "https_proxy", "all_proxy", "no_proxy")
    return {
        name: re.sub(r"//[^/@]*@", "//***@", os.environ[name])
        for lower in names
        for name in (lower, lower.upper())
        if name in os.environ
    }


def emit(probe, **result):
    print("T03 " + json.dumps({"sonda": probe, "marcas": marks(), **result}))
