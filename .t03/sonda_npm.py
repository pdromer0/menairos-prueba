"""Sonda de T-03: ¿qué se puede leer del registro de npm? Solo pide datos públicos."""

import json
import urllib.request

from comun import emit, proxies

URL = "https://registry.npmjs.org/react/latest"

try:
    with urllib.request.urlopen(URL, timeout=20) as response:
        result = {"estado": response.status, "version": json.load(response)["version"]}
except Exception as error:
    result = {"error": str(error)[:300]}

emit("npm", metadatos=result, proxy=proxies())
