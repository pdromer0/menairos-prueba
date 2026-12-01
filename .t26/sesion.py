"""T-26: what a claude-code-action session left behind. Prints numbers and names."""

import json
import os
import re
import sys
from pathlib import Path

from api import show

STEPS = 14
STEP_SECONDS = 100
MINIMUM_SPAN = 1200
HOLA = re.compile(
    r"menairos 3\.0\.0\.dev0 · cargado desde: "
    r"/home/runner/\.claude/plugins/cache/menairos/\S+"
)
TOKEN_KEYS = (
    "input_tokens",
    "output_tokens",
    "cache_creation_input_tokens",
    "cache_read_input_tokens",
)
MODEL_KEYS = (
    "inputTokens",
    "outputTokens",
    "cacheCreationInputTokens",
    "cacheReadInputTokens",
    "costUSD",
)


def result_of(messages):
    """The final ``result`` message, which holds the session's totals."""
    results = [m for m in messages if m.get("type") == "result"]
    return results[-1] if results else None


def usage_of(result):
    """The consumption, read only from the final ``result`` message."""
    usage = result.get("usage") or {}
    models = result.get("modelUsage") or {}
    return {
        "usage": {key: usage.get(key) for key in TOKEN_KEYS},
        "modelUsage": {
            name: {key: data.get(key) for key in MODEL_KEYS}
            for name, data in models.items()
        },
        "total_cost_usd": result.get("total_cost_usd"),
        "num_turns": result.get("num_turns"),
        "duration_ms": result.get("duration_ms"),
        "duration_api_ms": result.get("duration_api_ms"),
    }


def loaded_of(messages):
    """Which model, plugins and skills the session started with."""
    for message in messages:
        if message.get("type") == "system" and message.get("subtype") == "init":
            commands = (message.get("slash_commands") or []) + (
                message.get("skills") or []
            )
            return {
                "model": message.get("model"),
                "claude_code_version": message.get("claude_code_version"),
                "permissionMode": message.get("permissionMode"),
                "plugins": message.get("plugins"),
                "hola": sorted({c for c in commands if "hola" in str(c)}),
            }
    return None


def commands_of(messages):
    """The Bash commands the session asked to run, in order."""
    found = []
    for message in messages:
        if message.get("type") != "assistant":
            continue
        for block in message.get("message", {}).get("content", []):
            if block.get("type") == "tool_use" and block.get("name") == "Bash":
                asked = block.get("input", {})
                found.append(
                    {
                        "command": asked.get("command"),
                        "background": bool(asked.get("run_in_background")),
                    }
                )
    return found


def marks_problems(text, answer):
    """Why the long task does not prove a long session (empty if it does)."""
    rows = [line.split() for line in text.splitlines() if line.strip()]
    numbers = [int(row[0]) for row in rows]
    if numbers != list(range(1, STEPS + 1)):
        return [f"los pasos anotados son {numbers} y se esperan del 1 al {STEPS}"]
    problems = []
    times = [int(row[1]) for row in rows]
    span = times[-1] - times[0]
    if span < MINIMUM_SPAN:
        problems.append(
            f"entre la primera y la última marca hay {span} s (< {MINIMUM_SPAN})"
        )
    total = sum(int(row[2]) for row in rows)
    said = re.findall(r"SUMA=([0-9]+)", answer)
    if not said or int(said[-1]) != total:
        problems.append(f"la respuesta no acaba con SUMA={total}")
    return problems


def report(task, messages, marks):
    """Print the facts of the session and return the exit code."""
    show("arranque", loaded_of(messages))
    result = result_of(messages)
    if result is None:
        print("ERROR · el fichero de ejecución no tiene mensaje «result»")
        return 1
    show(
        "resultado",
        {
            "subtype": result.get("subtype"),
            "is_error": result.get("is_error"),
            "permission_denials": len(result.get("permission_denials") or []),
        },
    )
    show("consumo", usage_of(result))
    show("ordenes", commands_of(messages))
    answer = str(result.get("result") or "")
    failed = result.get("subtype") != "success" or bool(result.get("is_error"))
    show("respuesta", answer[-300:])
    if task == "hola-sin-entradas":
        print(f"hola cargó desde el plugin: {bool(HOLA.search(answer))}")
        return 0
    if failed:
        return 1
    if task == "hola":
        if HOLA.search(answer):
            print("OK · hola responde desde la caché del plugin")
            return 0
        print("FALLO · la respuesta no es la de hola cargada desde el plugin")
        return 1
    if marks is None:
        print("FALLO · no hay fichero de marcas")
        return 1
    show("marcas", marks.splitlines())
    problems = marks_problems(marks, answer)
    for problem in problems:
        print(f"FALLO · {problem}")
    if not problems:
        print("OK · 14 pasos en orden, 1200 s o más entre ellos y la suma correcta")
    return 1 if problems else 0


def main(argv):
    task, execution = argv[1], argv[2]
    path = Path(execution) if execution else None
    if path is None or not path.is_file():
        print("ERROR · no hay fichero de ejecución")
        return 1
    messages = json.loads(path.read_text(encoding="utf-8"))
    marks_path = Path(os.environ.get("RUNNER_TEMP", "."), "t26-marcas.txt")
    marks = marks_path.read_text(encoding="utf-8") if marks_path.is_file() else None
    return report(task, messages, marks)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
