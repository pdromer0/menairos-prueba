"""T-26: the menairos-agente App (installation, tag and Release, comment)."""

import base64
import json
import os
import subprocess
import sys
import tempfile
import time

from api import expect, pages, request, show

EXPECTED_PERMISSIONS = {
    "checks": "write",
    "contents": "write",
    "issues": "write",
    "metadata": "read",
    "pull_requests": "write",
}
EXPECTED_REPOS = ["pdromer0/menairos-prueba"]
OWNER = "pdromer0"
TAG = "prueba-app-1"
LATEST = "v0.1.0"


def _encode(raw):
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def app_jwt(client_id, private_key, now):
    """Sign the App's JWT with openssl; the key file lives only while signing."""
    header = {"alg": "RS256", "typ": "JWT"}
    claims = {"iat": now - 60, "exp": now + 540, "iss": client_id}
    message = ".".join(_encode(json.dumps(part).encode()) for part in (header, claims))
    with tempfile.NamedTemporaryFile("w", suffix=".pem") as key:
        key.write(private_key)
        key.flush()
        signed = subprocess.run(
            ["openssl", "dgst", "-sha256", "-sign", key.name],
            input=message.encode(),
            capture_output=True,
            check=False,
        )
    if signed.returncode != 0:
        sys.exit("ERROR · openssl no pudo firmar con la clave privada")
    return f"{message}.{_encode(signed.stdout)}"


def installation_problems(installations):
    """What differs from: one installation, of the owner, selected, exact permits."""
    if len(installations) != 1:
        return [f"hay {len(installations)} instalaciones y se espera una"]
    found = installations[0]
    problems = []
    if found["account"]["login"] != OWNER:
        problems.append(f"la cuenta es {found['account']['login']}")
    if found["repository_selection"] != "selected":
        problems.append(f"repository_selection es {found['repository_selection']}")
    if found["permissions"] != EXPECTED_PERMISSIONS:
        problems.append("los permisos no son exactamente los esperados")
    return problems


def check_installation(jwt, call=request):
    found = pages("app/installations", jwt, "leer las instalaciones", call)
    for item in found:
        show(
            "instalacion",
            {
                "id": item["id"],
                "app_id": item["app_id"],
                "app_slug": item["app_slug"],
                "account": item["account"]["login"],
                "repository_selection": item["repository_selection"],
                "permissions": item["permissions"],
                "events": item.get("events"),
            },
        )
    problems = installation_problems(found)
    for problem in problems:
        print(f"DIFERENCIA · {problem}")
    return 1 if problems else 0


def check_repos(token, call=request):
    """``token`` must cover the whole installation, not only the current repo."""
    found = pages(
        "installation/repositories",
        token,
        "listar los repos",
        call,
        key="repositories",
    )
    names = sorted(item["full_name"] for item in found)
    show("repos de la instalacion", names)
    if names != EXPECTED_REPOS:
        print(f"DIFERENCIA · se espera solo {EXPECTED_REPOS}")
        return 1
    return 0


def publish_release(token, repo, sha, call=request):
    """Tag first and then the Release, as ``menairos cierre`` does."""
    base = f"repos/{repo}"
    status, data = call("GET", f"{base}/git/ref/tags/{TAG}", token)
    if status == 404:
        body = {"ref": f"refs/tags/{TAG}", "sha": sha}
        status, data = call("POST", f"{base}/git/refs", token, body)
        expect(status, data, 201, f"crear la etiqueta {TAG}")
        print(f"etiqueta {TAG}: creada")
    else:
        data = expect(status, data, 200, f"leer la etiqueta {TAG}")
        if data["object"]["sha"] != sha:
            sys.exit(
                f"ERROR · {TAG} ya existe en {data['object']['sha']} y no en {sha}: "
                "no se escribe nada"
            )
        print(f"etiqueta {TAG}: ya existía en este commit")
    status, data = call("GET", f"{base}/releases/tags/{TAG}", token)
    if status == 404:
        body = {
            "tag_name": TAG,
            "target_commitish": sha,
            "name": "Prueba de la App (T-26)",
            "body": "Release de prueba creada con el token de la App (T-26).",
            "prerelease": True,
            "make_latest": "false",
        }
        status, data = call("POST", f"{base}/releases", token, body)
        data = expect(status, data, 201, "publicar la Release")
        print("release: publicada")
    else:
        data = expect(status, data, 200, "leer la Release")
        print("release: ya existía")
    author = data["author"]
    show(
        "release",
        {
            "id": data["id"],
            "url": data["html_url"],
            "tag": data["tag_name"],
            "prerelease": data["prerelease"],
            "author": {key: author[key] for key in ("login", "id", "type")},
        },
    )
    status, data = call("GET", f"{base}/git/ref/tags/{TAG}", token)
    data = expect(status, data, 200, "releer la etiqueta")
    show("etiqueta", {"ref": data["ref"], "sha": data["object"]["sha"]})
    status, data = call("GET", f"{base}/releases/latest", token)
    data = expect(status, data, 200, "leer la última Release")
    show("ultima release", data["tag_name"])
    return 0 if data["tag_name"] == LATEST else 1


def post_comment(token, repo, number, call=request):
    """Comment with the App and print who GitHub says wrote it, never the text."""
    if not (number.isascii() and number.isdigit()):
        sys.exit("ERROR · falta el número del PR de prueba")
    body = {"body": "Comentario de prueba de la App (T-26)."}
    path = f"repos/{repo}/issues/{number}/comments"
    status, data = call("POST", path, token, body)
    data = expect(status, data, 201, "comentar")
    app = data.get("performed_via_github_app") or {}
    show(
        "comentario",
        {
            "id": data["id"],
            "user": {key: data["user"][key] for key in ("login", "id", "type")},
            "performed_via_github_app": {
                key: app.get(key) for key in ("id", "slug", "client_id")
            },
        },
    )
    return 0


def main(argv):
    action = argv[1]
    if action == "instalacion":
        jwt = app_jwt(
            os.environ["APP_CLIENT_ID"],
            os.environ["APP_PRIVATE_KEY"],
            int(time.time()),
        )
        return check_installation(jwt)
    token = os.environ["GH_TOKEN"]
    if action == "repos":
        return check_repos(token)
    repo = os.environ["GITHUB_REPOSITORY"]
    if action == "release":
        return publish_release(token, repo, os.environ["GITHUB_SHA"])
    if action == "comentario":
        return post_comment(token, repo, os.environ.get("PR_NUMBER", ""))
    sys.exit(f"ERROR · acción desconocida: {action}")


if __name__ == "__main__":
    sys.exit(main(sys.argv))
