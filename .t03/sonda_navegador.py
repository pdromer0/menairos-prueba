"""Sonda de T-03: un servidor propio y un navegador ya instalado, en la misma orden.

Prueba el Chrome y el Chromium del runner, dos variantes de Chrome y, si un paso sin modelo los
instaló, los navegadores de Playwright.
"""

import http.server
import os
import shutil
import tempfile
import threading

from comun import emit
from playwright.sync_api import sync_playwright

# El texto final lo escribe el JavaScript: verlo prueba que la página se ejecutó.
PAGE = (
    b"<!doctype html><title>t03</title><p id=p>sin JS</p>"
    b"<script>document.getElementById('p').textContent='JS '+(6*7)</script>"
)


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(PAGE)))
        self.end_headers()
        self.wfile.write(PAGE)

    def log_message(self, *args):
        pass


def why(error):
    """El motivo, sin la línea de argumentos del navegador, que lo tapa."""
    lines = str(error).splitlines()
    useful = [
        line.strip()[:220]
        for line in lines
        if "<launching>" not in line
        and any(mark in line for mark in ("Error", "[err]", "FATAL", "ERROR", "exit"))
    ]
    return useful[:14] or [line[:220] for line in lines[:4]]


def writable_home():
    home = tempfile.mkdtemp()
    return {
        **os.environ,
        "HOME": home,
        "XDG_CONFIG_HOME": home + "/config",
        "XDG_CACHE_HOME": home + "/cache",
    }


def open_page(browser_type, url, options):
    browser = browser_type.launch(timeout=60_000, **options)
    try:
        page = browser.new_page()
        page.goto(url, timeout=30_000)
        return {"texto": page.inner_text("#p"), "version": browser.version}
    finally:
        browser.close()


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_address[1]}/"

attempts = {"chrome": ("chromium", {"channel": "chrome"})}
chromium = shutil.which("chromium") or shutil.which("chromium-browser")
if chromium:
    attempts["chromium"] = ("chromium", {"executable_path": chromium})
attempts["chrome, HOME escribible"] = (
    "chromium",
    {"channel": "chrome", "env": writable_home()},
)
attempts["chrome, un proceso"] = (
    "chromium",
    {
        "channel": "chrome",
        "env": writable_home(),
        "args": ["--single-process", "--no-zygote"],
    },
)
attempts["playwright headless shell"] = ("chromium", {})
attempts["playwright firefox"] = ("firefox", {})

browsers = {}
try:
    with sync_playwright() as playwright:
        for name, (kind, options) in attempts.items():
            try:
                browsers[name] = open_page(getattr(playwright, kind), url, options)
            except Exception as error:
                browsers[name] = {"error": why(error)}
except Exception as error:
    browsers["playwright"] = {"error": why(error)}
finally:
    server.shutdown()

emit("navegador", navegadores=browsers)
