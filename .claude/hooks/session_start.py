#!/usr/bin/env python3
"""SessionStart: print a short workspace status and the key safety reminders.

Plain stdout is added as context (documented behaviour for SessionStart).
Reads only docs/implementation-status.md and the current Git branch name.
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hooklib  # noqa: E402


def phase_lines(proj):
    p = os.path.join(proj, "docs", "implementation-status.md")
    out = []
    try:
        with open(p, "r", encoding="utf-8") as f:
            for line in f:
                m = re.match(r"^\|\s*(\d) ([^|]+)\|\s*([^|]+)\|", line)
                if m:
                    out.append("Phase %s %s: %s" % (m.group(1), m.group(2).strip(), m.group(3).strip()))
    except OSError:
        out.append("docs/implementation-status.md not found")
    return out


def branch(proj):
    try:
        r = subprocess.run(["git", "-C", proj, "branch", "--show-current"],
                           capture_output=True, text=True, timeout=5)
        return r.stdout.strip() or "(none)"
    except Exception:  # noqa: BLE001
        return "(unknown)"


def main():
    if hooklib.disabled():
        return 0
    hooklib.read_input()
    proj = hooklib.project_dir()
    lines = ["Unity VR workspace status (from docs/implementation-status.md):"]
    lines += ["  " + l for l in phase_lines(proj)]
    lines.append("Git branch: " + branch(proj))
    lines += [
        "Reminders: headset tests are NOT RUN unless a real Rift session is recorded; "
        "no secrets or absolute paths in commits; publishing, pushes and new dependencies need human approval; "
        "mark unverified facts UNVERIFIED. Run /vr-status for detail.",
    ]
    print("\n".join(lines))
    hooklib.audit("SessionStart", None, "status", "context")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:  # noqa: BLE001
        sys.exit(0)
