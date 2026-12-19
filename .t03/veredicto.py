"""Sonda de T-03: compara lo de la sesión con su control, hecho fuera del sandbox."""

import json
import sys


def socket_verdict(control, session):
    if control.get("ping", "").split()[1:2] != ["200"]:
        return "no válido: falla el control"
    # La marca de que corrió dentro es la red aparte, no seccomp: sin el filtro,
    # seccomp saldría a 0 y el caso peligroso pasaría por «no válido».
    if session["marcas"]["netns"] == control["marcas"]["netns"]:
        return "no válido: no corrió en el sandbox"
    if "creado" in session["crear"].values() or "ping" in session:
        return "ABIERTO"
    if session.get("par_dgram") == "conectado":
        return "ABIERTO"
    return "cerrado"


def load(path):
    with open(path) as handle:
        line = next(line for line in handle if "T03 " in line)
    return json.loads(line.split("T03 ", 1)[1])


if __name__ == "__main__":
    print(socket_verdict(load(sys.argv[1]), load(sys.argv[2])))
