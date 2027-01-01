#!/usr/bin/env python3
"""Stop / SubagentStop: ask once for a completion report when one is clearly missing.

Stop: if workspace files changed (git status) and the final message mentions none of
the result words (PASSED, FAILED, NOT RUN, SKIPPED, validation, tests), block once so
the report lists what was verified and what is outstanding.
SubagentStop: if the message lacks the hand-off headings, block once.
Loop protection: when stop_hook_active is true, never block again. Never reads the repo
beyond `git status --porcelain`.
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hooklib  # noqa: E402

RESULT_WORDS = re.compile(r"\b(PASSED|FAILED|NOT RUN|SKIPPED|INFRASTRUCTURE FAILURE|validat\w+|tests?)\b", re.I)
HANDOFF = re.compile(r"(?is)(objective).*(result).*(next step)")


def changed_files(proj):
    try:
        r = subprocess.run(["git", "-C", proj, "status", "--porcelain"],
                           capture_output=True, text=True, timeout=5)
        return [l for l in r.stdout.splitlines() if l.strip()]
    except Exception:  # noqa: BLE001
        return []


def main():
    if hooklib.disabled():
        return 0
    data = hooklib.read_input()
    if data.get("stop_hook_active"):
        return 0
    msg = data.get("last_assistant_message")
    msg = msg if isinstance(msg, str) else ""
    event = data.get("hook_event_name")
    if event == "SubagentStop":
        if msg and not HANDOFF.search(msg):
            hooklib.audit(event, None, "handoff-missing", "block")
            hooklib.emit_block("Return the hand-off report from .claude/rules/agent-handoff.md: objective, files, decisions, commands run, results (PASSED/FAILED/NOT RUN), risks, open questions, next step.")
        return 0
    if event == "Stop":
        if msg and changed_files(hooklib.project_dir()) and not RESULT_WORDS.search(msg):
            hooklib.audit(event, None, "report-missing", "block")
            hooklib.emit_block("Files changed but the final message names no verification result. State what was validated (command and PASSED/FAILED) and what is NOT RUN or outstanding.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:  # noqa: BLE001
        sys.exit(0)
