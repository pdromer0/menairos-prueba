"""T-26: turn Codex's review of a pull request into the check ``codex-review``.

It fails closed: ``success`` needs a recognised clean signal of the current head.
Only metadata is printed, never the text that anyone wrote.
"""

import os
import re
import sys

from api import expect, pages, request, show

CODEX = {"login": "chatgpt-codex-connector[bot]", "id": 199175422, "type": "Bot"}
CHECK = "codex-review"
CLEAN = re.compile(r"Didn.t find any major issues", re.IGNORECASE)
BADGE = re.compile(r"\bP([0-3]) Badge\b")
SHA = re.compile(r"\b[0-9a-f]{7,40}\b")


def is_codex(user):
    """The whole account: login, id and type."""
    return bool(user) and all(user.get(key) == value for key, value in CODEX.items())


def marks_of(text, head):
    """Facts about a text, without the text."""
    text = text or ""
    return {
        "length": len(text),
        "badges": sorted({f"P{n}" for n in BADGE.findall(text)}),
        "clean_phrase": bool(CLEAN.search(text)),
        "names_head": any(head.startswith(found) for found in SHA.findall(text)),
    }


def facts_of(kind, item, head):
    user = item["user"]
    facts = {
        "kind": kind,
        "id": item["id"],
        "user": {key: user.get(key) for key in ("login", "id", "type")},
        **marks_of(item.get("body"), head),
    }
    for key in (
        "state",
        "commit_id",
        "original_commit_id",
        "content",
        "submitted_at",
        "created_at",
        "updated_at",
    ):
        if key in item:
            facts[key] = item[key]
    app = item.get("performed_via_github_app")
    if app:
        facts["app"] = {"id": app.get("id"), "slug": app.get("slug")}
    return facts


def verdict(facts, head):
    """``(conclusion, summary)`` for ``head`` from the facts of Codex's activity."""
    findings = [
        f
        for f in facts
        if f["kind"] == "review_comment" and f.get("original_commit_id") == head
    ]
    if findings:
        return "failure", f"Codex dejó {len(findings)} comentarios en este commit."
    clean = [
        f
        for f in facts
        if f["kind"] == "comment" and f["clean_phrase"] and f["names_head"]
    ]
    if clean:
        return "success", "Codex dice que no encontró problemas en este commit."
    return "failure", "No hay una señal limpia reconocible de Codex para este commit."


def collect(token, repo, number, head, call=request):
    """The facts of everything Codex left on the pull request."""
    base = f"repos/{repo}"
    sources = (
        ("review", f"{base}/pulls/{number}/reviews"),
        ("review_comment", f"{base}/pulls/{number}/comments"),
        ("comment", f"{base}/issues/{number}/comments"),
        ("reaction", f"{base}/issues/{number}/reactions"),
    )
    facts = []
    for kind, path in sources:
        items = pages(path, token, f"leer {kind}", call)
        mine = [item for item in items if is_codex(item.get("user"))]
        print(f"{kind}: {len(items)} en total, {len(mine)} de Codex")
        facts.extend(facts_of(kind, item, head) for item in mine)
    return facts


def run(token, repo, number, call=request):
    if not (number.isascii() and number.isdigit()):
        sys.exit("ERROR · falta el número del PR")
    status, pull = call("GET", f"repos/{repo}/pulls/{number}", token)
    pull = expect(status, pull, 200, "leer el PR")
    source = (pull["head"].get("repo") or {}).get("full_name")
    if source != repo:
        sys.exit("ERROR · el PR viene de otro repo: no se crea ningún check")
    head = pull["head"]["sha"]
    show("cabeza", head)
    facts = collect(token, repo, number, head, call)
    for item in facts:
        show("codex", item)
    conclusion, summary = verdict(facts, head)
    body = {
        "name": CHECK,
        "head_sha": head,
        "status": "completed",
        "conclusion": conclusion,
        "output": {"title": summary, "summary": summary},
    }
    status, data = call("POST", f"repos/{repo}/check-runs", token, body)
    data = expect(status, data, 201, "crear el check")
    app = data.get("app") or {}
    show(
        "check",
        {
            "id": data["id"],
            "head_sha": data["head_sha"],
            "conclusion": data["conclusion"],
            "summary": summary,
            "app": {"id": app.get("id"), "slug": app.get("slug")},
        },
    )
    return 0


def main():
    return run(
        os.environ["GH_TOKEN"],
        os.environ["GITHUB_REPOSITORY"],
        os.environ.get("PR_NUMBER", ""),
    )


if __name__ == "__main__":
    sys.exit(main())
