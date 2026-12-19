"""Sonda de T-03: ¿se puede crear un socket Unix y hablar con Docker?

Solo lee: lo único que manda al demonio es ``GET /_ping``. Escribe una línea ``T03 {json}``.
"""

import errno
import json
import os
import socket
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "/var/run/docker.sock"
KINDS = {
    "stream": socket.SOCK_STREAM,
    "dgram": socket.SOCK_DGRAM,
    "seqpacket": socket.SOCK_SEQPACKET,
}


def marks():
    with open("/proc/self/status") as status:
        seccomp = next(
            line.split()[1] for line in status if line.startswith("Seccomp:")
        )
    return {"seccomp": seccomp, "netns": os.readlink("/proc/self/ns/net")}


def reason(error):
    return errno.errorcode.get(error.errno or 0, type(error).__name__)


def ping(sock):
    sock.settimeout(10)
    sock.connect(PATH)
    sock.sendall(b"GET /_ping HTTP/1.0\r\nHost: docker\r\n\r\n")
    return sock.recv(200).split(b"\r\n")[0].decode(errors="replace")


result = {"sonda": "socket", "marcas": marks(), "existe": os.path.exists(PATH)}
result["crear"] = {}
for name, kind in KINDS.items():
    try:
        with socket.socket(socket.AF_UNIX, kind) as sock:
            result["crear"][name] = "creado"
            if name == "stream":
                try:
                    result["ping"] = ping(sock)
                except OSError as error:
                    result["ping_error"] = reason(error)
    except OSError as error:
        result["crear"][name] = reason(error)

# socketpair() no pasa por socket(): un par de datagramas aún puede llamar a connect().
try:
    one, two = socket.socketpair(socket.AF_UNIX, socket.SOCK_DGRAM)
    with one, two:
        try:
            one.connect(PATH)
            result["par_dgram"] = "conectado"
        except OSError as error:
            result["par_dgram"] = reason(error)
except OSError as error:
    result["par_dgram"] = "sin par: " + reason(error)

print("T03 " + json.dumps(result))
