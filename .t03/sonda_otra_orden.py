"""Sonda de T-03: ¿llega una orden a un servidor que dejó arrancado la orden anterior?

``servidor`` lo arranca en segundo plano (90 s) y comprueba que responde; ``cliente`` lo busca.
"""

import socket
import subprocess
import sys
import time

from comun import emit

PORT = 8765
SERVER = f"""
import http.server, threading
server = http.server.HTTPServer(("127.0.0.1", {PORT}), http.server.BaseHTTPRequestHandler)
threading.Timer(90, server.shutdown).start()
server.serve_forever()
"""


def reach():
    try:
        with socket.create_connection(("127.0.0.1", PORT), timeout=5):
            return "llega"
    except OSError as error:
        return f"no llega: {error}"


if sys.argv[1] == "servidor":
    subprocess.Popen(
        [sys.executable, "-c", SERVER],
        start_new_session=True,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    result = reach()
    for _ in range(50):
        if result == "llega":
            break
        time.sleep(0.1)
        result = reach()
    emit("servidor", en_la_misma_orden=result)
else:
    emit("cliente", en_otra_orden=reach())
