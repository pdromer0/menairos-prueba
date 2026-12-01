"""Minimal GitHub REST client for the T-26 checks. It never prints tokens."""

import json
import sys
import urllib.error
import urllib.request

API = "https://api.github.com"


def request(method, path, token, body=None):
    """Send one request and return ``(status, data)``; a write is never repeated."""
    data = None if body is None else json.dumps(body).encode()
    sent = urllib.request.Request(f"{API}/{path}", data=data, method=method)
    sent.add_header("Authorization", f"Bearer {token}")
    sent.add_header("Accept", "application/vnd.github+json")
    sent.add_header("X-GitHub-Api-Version", "2022-11-28")
    try:
        with urllib.request.urlopen(sent, timeout=30) as answer:
            return answer.status, json.load(answer)
    except urllib.error.HTTPError as error:
        try:
            message = json.load(error).get("message", "")
        except ValueError:
            message = ""
        return error.code, {"message": message}


def expect(status, data, wanted, what):
    """Stop with the status and GitHub's message unless ``status`` is ``wanted``."""
    if status != wanted:
        message = data.get("message", "") if isinstance(data, dict) else ""
        sys.exit(f"ERROR · {what}: HTTP {status} {message}")
    return data


def pages(path, token, what, call=request, key=None):
    """Read every page of a list (``key`` names the list inside an object)."""
    found = []
    number = 1
    while True:
        joint = "&" if "?" in path else "?"
        status, data = call("GET", f"{path}{joint}per_page=100&page={number}", token)
        data = expect(status, data, 200, what)
        items = data[key] if key else data
        found.extend(items)
        if len(items) < 100:
            return found
        number += 1


def show(label, value):
    """Print one fact as ``label: JSON``."""
    print(f"{label}: {json.dumps(value, ensure_ascii=False, sort_keys=True)}")
