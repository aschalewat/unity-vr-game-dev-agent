#!/usr/bin/env python3
"""UserPromptSubmit: suggest a matching command or skill. Never blocks.

Prints a one-line hint as plain stdout context (documented behaviour). If nothing
matches, prints nothing. The prompt text is never logged.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hooklib  # noqa: E402

CATEGORIES = [
    ("/vr-test", r"\b(run|write|add)\b.*\btests?\b|\bunit test|edit ?mode|play ?mode"),
    ("/vr-review", r"\b(review|audit)\b.*\b(code|change|diff|pr)\b"),
    ("/vr-optimize", r"\b(optimi[sz]e|profil(e|ing)|frame ?rate|fps|frame time|stutter)\b"),
    ("/vr-build", r"\bbuild\b.*\b(exe|player|windows|game)\b|\bcreate a build\b"),
    ("/vr-release", r"\brelease (candidate|notes)|\bship it\b"),
    ("/vr-xr-setup", r"\b(openxr|xr origin|xr rig|controller profile|touch controller|input actions?)\b"),
    ("/vr-scene", r"\b(scene|prefab)s?\b"),
    ("/vr-design", r"\b(gdd|game design|gameplay loop|player journey)\b"),
    ("/vr-plan", r"\b(game idea|scope|roadmap|phased plan)\b"),
    ("/vr-architecture", r"\b(architecture|asmdef|adr)\b"),
    ("/vr-feature", r"\b(implement|add)\b.*\b(feature|mechanic|weapon|target)\b"),
    ("/vr-docs", r"\b(update|write)\b.*\bdocs?\b|\bdocumentation\b"),
    ("/vr-status", r"\b(status|progress|what'?s left)\b"),
]
SKILL_HINTS = [
    ("rift-runtime-troubleshooting", r"\b(black screen|headset not detected|runtime|tracking (lost|loss)|rift)\b.*\b(error|issue|problem|not working|fail)"),
]


def main():
    if hooklib.disabled():
        return 0
    data = hooklib.read_input()
    prompt = data.get("prompt")
    if not isinstance(prompt, str) or prompt.lstrip().startswith("/"):
        return 0
    low = prompt.lower()
    hints = []
    for cmd, pat in CATEGORIES:
        if re.search(pat, low):
            hints.append(cmd)
        if len(hints) == 2:
            break
    for skill, pat in SKILL_HINTS:
        if re.search(pat, low):
            hints.append("skill " + skill)
    if hints:
        print("Workspace hint: this task may fit " + ", ".join(hints) +
              ". Use it only if it matches what the user asked.")
        hooklib.audit("UserPromptSubmit", None, "hint", "context")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:  # noqa: BLE001
        sys.exit(0)
