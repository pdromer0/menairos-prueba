"""Sonda de T-03: ¿qué se puede leer del registro de npm, y solo leer?

Pide datos públicos. El POST es el de ``npm audit`` (consulta avisos, no escribe nada): basta
para saber si la red deja pasar algo que no sea un GET.
"""

import json
import urllib.request

from comun import emit, proxies

REGISTRY = "https://registry.npmjs.org"


def fetch(url, data=None):
    headers = {"Content-Type": "application/json"} if data else {}
    request = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.status, response.read()


def attempt(action):
    try:
        return action()
    except Exception as error:
        return {"error": str(error)[:300]}


def metadata():
    status, body = fetch(f"{REGISTRY}/react/latest")
    return {"estado": status, "version": json.loads(body)["version"]}


def tarball():
    status, body = fetch(f"{REGISTRY}/semver/-/semver-7.7.3.tgz")
    return {"estado": status, "bytes": len(body)}


def post():
    payload = json.dumps({"semver": ["7.0.0"]}).encode()
    status, _ = fetch(f"{REGISTRY}/-/npm/v1/security/advisories/bulk", payload)
    return {"estado": status}


emit(
    "npm",
    metadatos=attempt(metadata),
    tarball=attempt(tarball),
    post=attempt(post),
    proxy=proxies(),
)
