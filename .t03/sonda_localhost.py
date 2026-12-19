"""Sonda de T-03: ¿llega la sesión a los servicios que arrancó un paso sin modelo?

Para cada destino prueba a conectar directo, por el proxy HTTP (CONNECT) y por SOCKS5; con
Postgres, además, con un cliente real (psycopg), directo y por un reenviador dentro de la orden.
Destinos como argumentos: ``nombre:host:puerto:tipo`` (sin ellos, los de la prueba).
"""

import base64
import os
import socket
import struct
import sys
import threading
import urllib.parse

from comun import emit, proxies

SSL_REQUEST = struct.pack("!II", 8, 80877103)
TARGETS = [
    "postgres:127.0.0.1:5432:postgres",
    "web:127.0.0.1:8000:http",
    "puerto sin declarar:127.0.0.1:8999:http",
    "postgres por nombre:localhost:5432:postgres",
    # Control dentro de la sesión: si el túnel a un dominio permitido va, un «no» es un no.
    "control del túnel:pypi.org:443:tunel",
]


def talk(sock, kind):
    """``llega`` solo si al otro lado contesta lo que tiene que contestar."""
    if kind == "tunel":
        return "llega"
    sock.settimeout(10)
    if kind == "postgres":
        sock.sendall(SSL_REQUEST)
        reply = sock.recv(1)
        return "llega" if reply == b"N" else f"no llega: contesta {reply!r}"
    sock.sendall(b"GET / HTTP/1.0\r\nHost: t03\r\n\r\n")
    reply = sock.recv(64).split(b"\r\n")[0]
    good = reply.startswith(b"HTTP/") and b" 200" in reply
    return "llega" if good else f"no llega: contesta {reply!r}"


def proxy_parts():
    url = os.environ.get("HTTP_PROXY") or os.environ.get("http_proxy")
    return urllib.parse.urlsplit(url) if url else None


def read_headers(sock):
    data = b""
    while b"\r\n\r\n" not in data:
        chunk = sock.recv(1)
        if not chunk:
            break
        data += chunk
    return data.split(b"\r\n")[0].decode(errors="replace")


def tunnel(host, port):
    """Un socket que sale por el proxy HTTP con CONNECT."""
    proxy = proxy_parts()
    sock = socket.create_connection((proxy.hostname, proxy.port), timeout=10)
    request = f"CONNECT {host}:{port} HTTP/1.1\r\nHost: {host}:{port}\r\n"
    if proxy.username:
        secret = f"{proxy.username}:{proxy.password}".encode()
        request += (
            f"Proxy-Authorization: Basic {base64.b64encode(secret).decode()}\r\n"
        )
    sock.sendall((request + "\r\n").encode())
    status = read_headers(sock)
    if status.split()[1:2] != ["200"]:
        sock.close()
        raise OSError(f"el proxy contesta «{status}»")
    return sock


def exactly(sock, size):
    data = b""
    while len(data) < size:
        chunk = sock.recv(size - len(data))
        if not chunk:
            raise OSError("el proxy cerró la conexión")
        data += chunk
    return data


def socks(host, port):
    """Un socket por SOCKS5 en el puerto 1080, con las credenciales del proxy si las pide."""
    proxy = proxy_parts()
    sock = socket.create_connection(("127.0.0.1", 1080), timeout=10)
    sock.sendall(b"\x05\x02\x00\x02")
    method = exactly(sock, 2)[1]
    if method == 2:
        user = (proxy.username or "").encode()
        password = (proxy.password or "").encode()
        sock.sendall(
            b"\x01" + bytes([len(user)]) + user + bytes([len(password)]) + password
        )
        if exactly(sock, 2)[1] != 0:
            raise OSError("SOCKS rechaza las credenciales")
    elif method != 0:
        raise OSError(f"SOCKS no admite el método ({method})")
    name = host.encode()
    sock.sendall(b"\x05\x01\x00\x03" + bytes([len(name)]) + name + struct.pack("!H", port))
    reply = exactly(sock, 4)
    if reply[1] != 0:
        raise OSError(f"SOCKS contesta el código {reply[1]}")
    size = {1: 4, 4: 16}.get(reply[3]) or exactly(sock, 1)[0]
    exactly(sock, size + 2)
    return sock


def pipe(source, target):
    try:
        while chunk := source.recv(4096):
            target.sendall(chunk)
    except OSError:
        pass
    finally:
        try:
            target.shutdown(socket.SHUT_WR)
        except OSError:
            pass


def forwarder(host, port):
    """Escucha en un puerto de la red de la orden y lleva cada conexión por el túnel."""
    listener = socket.create_server(("127.0.0.1", 0))

    def serve():
        while True:
            client, _ = listener.accept()
            try:
                upstream = tunnel(host, port)
            except OSError:
                client.close()
                continue
            upstream.settimeout(None)
            for pair in ((client, upstream), (upstream, client)):
                threading.Thread(target=pipe, args=pair, daemon=True).start()

    threading.Thread(target=serve, daemon=True).start()
    return listener.getsockname()[1]


def query(host, port):
    """``SELECT 1`` con el cliente que usaría un back de verdad."""
    import psycopg

    with psycopg.connect(
        host=host, port=port, user="postgres", connect_timeout=8, sslmode="disable"
    ) as connection:
        value = connection.execute("SELECT 1").fetchone()[0]
    return "llega" if value == 1 else f"no llega: devuelve {value!r}"


def attempt(action):
    try:
        return action()
    except Exception as error:
        return f"no llega: {type(error).__name__}: {str(error)[:160]}"


def direct(host, port, kind):
    with socket.create_connection((host, port), timeout=8) as sock:
        return talk(sock, kind)


def through(opener, host, port, kind):
    if proxy_parts() is None:
        return "sin proxy"
    with opener(host, port) as sock:
        return talk(sock, kind)


results = {}
for target in sys.argv[1:] or TARGETS:
    name, host, port, kind = target.split(":")
    port = int(port)
    row = {
        "directo": attempt(lambda: direct(host, port, kind)),
        "CONNECT": attempt(lambda: through(tunnel, host, port, kind)),
        "SOCKS5": attempt(lambda: through(socks, host, port, kind)),
    }
    if kind == "postgres":
        row["psycopg directo"] = attempt(lambda: query(host, port))
        if proxy_parts() is not None:
            local = forwarder(host, port)
            row["psycopg por reenviador"] = attempt(lambda: query("127.0.0.1", local))
    results[name] = row

emit("localhost", destinos=results, proxy=proxies())
