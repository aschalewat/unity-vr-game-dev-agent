#!/usr/bin/env python3
"""PreToolUse guard: deny clearly dangerous operations, ask for risky ones.

Matcher in settings: Bash|PowerShell|Read|Edit|Write
Output: hookSpecificOutput.permissionDecision = deny | ask (nothing printed = no opinion).
This is a second layer; .claude/settings.json permission rules remain the first.
It only inspects text with regular expressions and never executes anything.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hooklib  # noqa: E402

SECRET_FILE = re.compile(
    r"(^|[\\/])(\.env(\.(?!example$)[^\\/]*)?|[^\\/]*\.(pem|key|pfx|p12)|credentials[^\\/]*\.json|settings\.local\.json)$",
    re.I)
SSH_DIR = re.compile(r"[\\/]\.ssh([\\/]|$)", re.I)

READERS = r"(?:cat|type|get-content|gc|more|less|head|tail|select-string|sls|copy|cp|xcopy|robocopy|scp|base64)"
SECRET_WORDS = r"(?:\.env(?!\.example)\b|\.pem\b|\.pfx\b|\.p12\b|\.key\b|credentials[\w.-]*\.json|settings\.local\.json|[\\/]\.ssh\b)"

G = r"\bgit\s+(?:-\S+\s+(?:[^-\s]\S*\s+)?)*"

DENY = [
    ("rm-rf", re.compile(r"\brm\s+(-[a-z]*r[a-z]*f|-[a-z]*f[a-z]*r|-r\b|--recursive)", re.I)),
    ("remove-recurse", re.compile(r"\b(remove-item|ri|del|erase|rd|rmdir)\b.*(-recurse|\s/s\b)", re.I)),
    ("force-push", re.compile(G + r"push\b.*(--force\b|--force-with-lease|\s-f\b)", re.I)),
    ("reset-hard", re.compile(G + r"reset\b.*--hard", re.I)),
    ("git-clean", re.compile(G + r"clean\b", re.I)),
    ("pipe-to-shell", re.compile(r"\b(curl|wget|iwr|invoke-webrequest|irm|invoke-restmethod)\b.*\|\s*(sh|bash|zsh|iex|invoke-expression|python\w*|node|powershell|pwsh)\b", re.I)),
    ("invoke-expression", re.compile(r"(\biex\b|\binvoke-expression\b)", re.I)),
    ("disk-format", re.compile(r"\b(format-volume|clear-disk|diskpart|mkfs|remove-partition)\b", re.I)),
    ("read-secret-file", re.compile(r"\b" + READERS + r"\b.*" + SECRET_WORDS, re.I)),
    ("env-dump", re.compile(r"(\bprintenv\b|(get-childitem|gci|dir|ls)\s+env:|\[environment\]::getenvironmentvariables|^\s*env\s*$|^\s*set\s*$|\bgci\s+env:)", re.I)),
    ("disable-hooks", re.compile(
        r"(\$env:VR_HOOKS_DISABLE\s*=|\b(set|export)\s+VR_HOOKS_DISABLE\b"
        r"|(?:^|[;&|]\s*)(?:del|erase|rm|remove-item|ri|ren|rename-item|mv|move|move-item)\b[^;&|]*\.claude[\\/]hooks)", re.I)),
]

ASK = [
    ("git-push", re.compile(G + r"push\b", re.I)),
    ("publish-release", re.compile(r"\b(gh\s+(release|repo|secret|auth|pr\s+merge|workflow\s+run)|npm\s+publish|dotnet\s+nuget\s+push|twine\s+upload|vpk\s+upload)\b", re.I)),
    ("install-package", re.compile(r"\b(pip3?\s+install|npm\s+(i|install|ci)\b|yarn\s+add|dotnet\s+(add|tool\s+install)|winget\s+install|choco\s+install|scoop\s+install|nuget\s+install)\b", re.I)),
    ("network-fetch", re.compile(r"\b(curl|wget|invoke-webrequest|iwr|invoke-restmethod|irm)\b", re.I)),
    ("unity-batch", re.compile(r"(-batchmode|-executeMethod|-buildTarget|-runTests)", re.I)),
    ("git-history-or-branch", re.compile(G + r"(rebase|filter-branch|filter-repo|tag\s+-d|branch\s+-D)\b", re.I)),
]


def shell_command(tool_input):
    cmd = tool_input.get("command")
    return cmd if isinstance(cmd, str) else ""


def check_shell(cmd):
    # Check each pipeline segment as well as the whole string.
    for rule, pat in DENY:
        if pat.search(cmd):
            return "deny", rule
    for rule, pat in ASK:
        if pat.search(cmd):
            return "ask", rule
    return None, None


def check_path(tool_name, tool_input, proj):
    p = tool_input.get("file_path")
    if not isinstance(p, str) or not p:
        return None, None
    if SECRET_FILE.search(p) or SSH_DIR.search(p):
        return "deny", "secret-path"
    if tool_name in ("Edit", "Write") and proj:
        try:
            ap = os.path.normcase(os.path.abspath(p))
            base = os.path.normcase(os.path.abspath(proj))
            if os.path.commonpath([ap, base]) != base:
                return "ask", "write-outside-project"
        except ValueError:
            return "ask", "write-outside-project"
    return None, None


REASONS = {
    "rm-rf": "Recursive delete is blocked. Ask the human to do it or approve a specific path.",
    "remove-recurse": "Recursive delete is blocked. Ask the human to approve a specific path.",
    "force-push": "Force push is blocked by workspace policy.",
    "reset-hard": "git reset --hard is blocked by workspace policy.",
    "git-clean": "git clean is blocked by workspace policy.",
    "pipe-to-shell": "Piping downloaded content into a shell or interpreter is blocked.",
    "invoke-expression": "Invoke-Expression/iex is blocked.",
    "disk-format": "Disk formatting commands are blocked.",
    "read-secret-file": "Reading secret or credential files is blocked.",
    "env-dump": "Dumping environment variables is blocked (may expose secrets).",
    "disable-hooks": "Changing or disabling hooks must be done by the human.",
    "secret-path": "Access to secret or credential files is blocked.",
    "git-push": "Pushing to a remote needs explicit human approval.",
    "publish-release": "Publishing or release operations need explicit human approval.",
    "install-package": "Installing packages needs human approval and a dependency review.",
    "network-fetch": "Network access needs human approval.",
    "unity-batch": "Unity batch-mode runs and builds have side effects; confirm with the human.",
    "git-history-or-branch": "History-changing Git operations need human approval.",
    "write-outside-project": "Writing outside the project folder needs human approval.",
}


def main():
    data = hooklib.read_input()
    tool = data.get("tool_name")
    ti = data.get("tool_input") if isinstance(data.get("tool_input"), dict) else {}
    decision = rule = None
    if tool in ("Bash", "PowerShell"):
        decision, rule = check_shell(shell_command(ti))
    elif tool in ("Read", "Edit", "Write"):
        decision, rule = check_path(tool, ti, hooklib.project_dir())
    if decision:
        hooklib.audit("PreToolUse", tool, rule, decision)
        hooklib.emit_pretool(decision, "[workspace hook %s] %s" % (rule, REASONS.get(rule, "Blocked by policy.")))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:  # noqa: BLE001
        sys.exit(0)
