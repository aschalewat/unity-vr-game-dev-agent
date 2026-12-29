"""Shared helpers for the workspace hooks. Python 3.8+ standard library only.

Design rules:
  * hooks never execute strings taken from the model or from tool input;
  * hooks never print or log tool input, file contents or environment variables;
  * the audit log records only event name, tool name, rule id and decision;
  * any internal error exits 0 with no decision (fail open), because permission
    rules in .claude/settings.json still apply. A hook bug must not block normal work.
"""
import json
import os
import sys
import time


def read_input():
    try:
        raw = sys.stdin.read()
        return json.loads(raw) if raw.strip() else {}
    except Exception:  # noqa: BLE001
        return {}


def project_dir():
    return os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()


def audit(event, tool, rule, decision):
    """Append one line to .claude/logs/hooks.log (gitignored). Never raises."""
    try:
        d = os.path.join(project_dir(), ".claude", "logs")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "hooks.log"), "a", encoding="utf-8") as f:
            f.write("%s event=%s tool=%s rule=%s decision=%s\n" % (
                time.strftime("%Y-%m-%dT%H:%M:%S"), event, tool or "-", rule or "-", decision))
    except Exception:  # noqa: BLE001
        pass


def disabled():
    """Set VR_HOOKS_DISABLE=1 in the environment to turn the soft hooks off."""
    return os.environ.get("VR_HOOKS_DISABLE") == "1"


def emit_pretool(decision, reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": reason}}))


def emit_context(event, text):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": event, "additionalContext": text}}))


def emit_block(reason):
    print(json.dumps({"decision": "block", "reason": reason}))
