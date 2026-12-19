"""Sonda de T-03: un servidor propio y el navegador ya instalado, en la misma orden."""

import http.server
import shutil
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


def open_page(playwright, url, options):
    browser = playwright.chromium.launch(timeout=60_000, **options)
    try:
        page = browser.new_page()
        page.goto(url, timeout=30_000)
        return {"texto": page.inner_text("#p"), "version": browser.version}
    finally:
        browser.close()


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_address[1]}/"

attempts = {"chrome": {"channel": "chrome"}}
chromium = shutil.which("chromium") or shutil.which("chromium-browser")
if chromium:
    attempts["chromium"] = {"executable_path": chromium}

browsers = {}
try:
    with sync_playwright() as playwright:
        for name, options in attempts.items():
            try:
                browsers[name] = open_page(playwright, url, options)
            except Exception as error:
                browsers[name] = {"error": str(error)[:900]}
except Exception as error:
    browsers["playwright"] = {"error": str(error)[:900]}
finally:
    server.shutdown()

emit("navegador", navegadores=browsers)
