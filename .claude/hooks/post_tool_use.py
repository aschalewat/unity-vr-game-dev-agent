#!/usr/bin/env python3
"""PostToolUse (Edit|Write): fast validation of the single file just changed.

Checks only that file: JSON parses; agent/skill front matter is present. On a problem it
adds a warning as additionalContext (the edit has already happened; this hook never
reverts or rewrites anything). It does not run builds or the full validator.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hooklib  # noqa: E402


def inside(path, proj):
    try:
        ap = os.path.normcase(os.path.abspath(path))
        base = os.path.normcase(os.path.abspath(proj))
        return os.path.commonpath([ap, base]) == base
    except ValueError:
        return False


def problems_for(path):
    probs = []
    low = path.lower().replace("\\", "/")
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError):
        return probs
    if low.endswith(".json") or low.endswith(".json.example"):
        try:
            json.loads(text)
        except ValueError as e:
            probs.append("invalid JSON: %s" % e)
    if "/.claude/agents/" in low or low.endswith("/skill.md"):
        if not text.startswith("---\n") or "\n---\n" not in text[4:]:
            probs.append("missing YAML front matter (--- block) at top of file")
        elif "\nname:" not in text[:text.find("\n---\n", 4)] and not text.startswith("---\nname:"):
            probs.append("front matter has no name:")
    return probs


def main():
    if hooklib.disabled():
        return 0
    data = hooklib.read_input()
    ti = data.get("tool_input") if isinstance(data.get("tool_input"), dict) else {}
    path = ti.get("file_path")
    if not isinstance(path, str) or not inside(path, hooklib.project_dir()):
        return 0
    probs = problems_for(path)
    if probs:
        rel = os.path.relpath(path, hooklib.project_dir()).replace("\\", "/")
        hooklib.audit("PostToolUse", data.get("tool_name"), "file-check", "warn")
        hooklib.emit_context("PostToolUse", "Workspace check failed for %s: %s. Fix it, then run python scripts/validate-workspace.py." % (rel, "; ".join(probs)))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:  # noqa: BLE001
        sys.exit(0)
