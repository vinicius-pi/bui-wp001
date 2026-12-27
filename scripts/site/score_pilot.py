"""Offline scoring for the BUI language pilot. No network, packages or API keys.

Keep pilot.json next to this file. Run python score_pilot.py to check the
prompts and print a blank response sheet. Save the completed JSON array in
UTF-8, then run python score_pilot.py responses.json. For each attempt enter
the exact response (empty string on failure) and its full USD cost as a
decimal string, including any billed input, output and cache charges.
Omit unattempted rows. Record model version, settings and rates separately.

Optional: python score_pilot.py --tokens verifies the prompt text counts
using tiktoken (tested with 0.12.0). This mode requires a cached encoding.
No instructions, chat wrappers or answer keys are added to the count.
"""
import json
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path


def load_tasks():
    tasks = json.loads(Path(__file__).with_name("pilot.json").read_text(encoding="utf-8"))
    if not tasks or len({task["id"] for task in tasks}) != len(tasks):
        raise ValueError("Missing or duplicate tasks")
    for task in tasks:
        if not all(task[field].strip() for field in ("id", "en", "pt-BR", "answer")):
            raise ValueError("Empty task field")
    return tasks


def score(tasks, attempts):
    key = {(task["id"], lang): task["answer"] for task in tasks for lang in ("en", "pt-BR")}
    totals = {lang: {"attempts": 0, "correct": 0, "usd": Decimal(0)} for lang in ("en", "pt-BR")}
    if not isinstance(attempts, list):
        raise ValueError("Expected a JSON array")
    for row in attempts:
        pair = row["id"], row["language"]
        if pair not in key:
            raise ValueError("Unknown or repeated task and language")
        if not isinstance(row["output"], str) or not isinstance(row["usd"], str):
            raise ValueError("Enter output and USD as strings")
        cost = Decimal(row["usd"])
        if not cost.is_finite() or cost < 0:
            raise ValueError("Cost must be finite and nonnegative")
        group = totals[row["language"]]
        group["attempts"] += 1
        group["correct"] += int(row["output"].strip() == key.pop(pair))
        group["usd"] += cost
    for group in totals.values():
        group["usd_per_correct"] = group["usd"] / group["correct"] if not key and group["correct"] else None
    return {"complete": not key, "by_language": totals}


def verify_tokens(tasks):
    import socket
    import tiktoken

    def offline(*args, **kwargs):
        raise ValueError("The o200k_base encoding must already be cached")

    # Keep the optional tokenizer from fetching an uncached vocabulary.
    from unittest.mock import patch
    with patch.object(socket, "getaddrinfo", offline), patch.object(socket.socket, "connect", offline):
        enc = tiktoken.get_encoding("o200k_base")
    counts = {"en": 0, "pt-BR": 0}
    for task in tasks:
        for lang in counts:
            n = len(enc.encode_ordinary(task[lang]))
            if n != task["o200k_base"][lang]:
                raise ValueError(f"Unexpected count for {task['id']} in {lang}")
            counts[lang] += n
    return counts


if __name__ == "__main__":
    try:
        tasks = load_tasks()
        if len(sys.argv) == 1:
            report = [{"id": t["id"], "language": lang, "output": None, "usd": None}
                      for t in tasks for lang in ("en", "pt-BR")]
        elif sys.argv[1:] == ["--tokens"]:
            report = verify_tokens(tasks)
        elif len(sys.argv) == 2:
            report = score(tasks, json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")))
        else:
            raise ValueError("Usage: python score_pilot.py [responses.json | --tokens]")
        print(json.dumps(report, default=str, indent=2))
    except (InvalidOperation, ValueError, KeyError, TypeError, OSError, ImportError) as error:
        sys.exit(f"Cannot score pilot: {error}")
