"""The greeting page: a local web page that shows the greeting for an hour.

T-01 of milestone 5. Run it with ``uv run python -m menairos_prueba.pagina
[--puerto N]``. It only listens on 127.0.0.1.
"""

import argparse
import html
import re
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

from menairos_prueba.saludo_hora import saludo_hora

HOST = "127.0.0.1"
DEFAULT_PORT = 8000

_HOUR_RE = re.compile(r"[0-9]{1,2}")

# The text Pedro chose for an invalid hour (T-02, option A of the escalation).
# It is shown as it is, only escaped, and never repeats what the user typed.
WARNING_TEXT = "La hora no vale. Escribe un número del 0 al 23."

_PAGE = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>El saludo</title>
</head>
<body>
<form method="get" action="/">
<label for="hora">Hora</label>
<input type="text" id="hora" name="hora" value="{value}">
<button type="submit">Saludar</button>
</form>
{message}</body>
</html>
"""


def parse_hour(raw: str) -> int | None:
    """Return the hour in ``raw`` (0 to 23), or None when it is not valid.

    Spaces at both sides are removed; what is left must be 1 or 2 ASCII digits.
    """
    text = raw.strip(" ")
    if _HOUR_RE.fullmatch(text) is None:
        return None
    hour = int(text)
    return hour if hour <= 23 else None


def render_page(hour: int | None, typed: bool = False) -> str:
    """Return the HTML page.

    ``hour`` None gives the empty form, with no greeting. ``typed`` says that an
    hour was sent: with an invalid one (``hour`` None) the page adds the warning.
    The warning is a fixed text; what the user typed is never copied.
    """
    if hour is None:
        warning = ""
        if typed:
            warning = f'<p class="aviso">{html.escape(WARNING_TEXT)}</p>\n'
        return _PAGE.format(value="", message=warning)
    greeting = f"<p>{html.escape(saludo_hora(hour))}</p>\n"
    return _PAGE.format(value=html.escape(str(hour), quote=True), message=greeting)


def hour_from_query(query: str) -> int | None:
    """Return the valid hour of a query string, or None (missing, repeated, invalid)."""
    values = parse_qs(query, keep_blank_values=True).get("hora", [])
    if len(values) != 1:
        return None
    return parse_hour(values[0])


def hour_typed(query: str) -> bool:
    """Return True when the query string sends the ``hora`` parameter (even empty)."""
    return "hora" in parse_qs(query, keep_blank_values=True)


class Handler(BaseHTTPRequestHandler):
    """Serves ``GET /``; any other path is a 404."""

    def do_GET(self) -> None:
        path, _, query = self.path.partition("?")
        if path != "/":
            self.send_error(404)
            return
        page = render_page(hour_from_query(query), hour_typed(query))
        body = page.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def make_server(port: int = DEFAULT_PORT) -> ThreadingHTTPServer:
    """Return a server bound to 127.0.0.1 on ``port`` (0 lets the system choose)."""
    return ThreadingHTTPServer((HOST, port), Handler)


def _port(text: str) -> int:
    try:
        port = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"puerto no válido: {text!r}") from None
    if not 0 <= port <= 65535:
        raise argparse.ArgumentTypeError(f"puerto fuera de 0 a 65535: {port}")
    return port


def main(argv: list[str] | None = None) -> int:
    """Serve the page until Ctrl+C. Return the exit code."""
    parser = argparse.ArgumentParser(prog="python -m menairos_prueba.pagina")
    parser.add_argument("--puerto", type=_port, default=DEFAULT_PORT)
    args = parser.parse_args(argv)
    try:
        server = make_server(args.puerto)
    except OSError as error:
        print(
            f"No se pudo abrir el puerto {args.puerto}: {error.strerror or error}",
            file=sys.stderr,
        )
        return 1
    with server:
        print(f"http://{HOST}:{server.server_address[1]}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
