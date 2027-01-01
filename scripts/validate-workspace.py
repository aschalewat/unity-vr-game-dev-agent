#!/usr/bin/env python3
"""Deterministic validation of the Claude Code workspace.

Checks (stdlib only, Python 3.8+):
  * JSON files parse
  * agent / skill / rule front matter is present and well formed
  * agent tools are from the known tool list; skill and agent names match their location
  * `@imports` in CLAUDE.md resolve
  * relative Markdown links resolve
  * agent and skill names referenced in CLAUDE.md exist
  * no machine-specific absolute paths or obvious secrets in committed text files

It does NOT prove that Unity code compiles or that a headset works.
Exit code 0 = passed, 1 = failures.
"""
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
KNOWN_TOOLS = {"Read", "Glob", "Grep", "Write", "Edit", "Bash", "PowerShell",
               "WebFetch", "WebSearch", "NotebookEdit", "Agent"}
REQUIRED_AGENTS = [
    "vr-game-product-designer", "unity-vr-architect", "unity-gameplay-engineer",
    "unity-xr-interaction-engineer", "unity-ui-audio-engineer",
    "unity-art-technical-artist", "unity-test-automation-engineer",
    "vr-performance-engineer", "unity-code-reviewer",
    "vr-security-license-reviewer", "build-release-engineer",
    "documentation-engineer",
]
REQUIRED_COMMANDS = [
    "vr-plan", "vr-design", "vr-architecture", "vr-bootstrap", "vr-feature",
    "vr-xr-setup", "vr-scene", "vr-test", "vr-review", "vr-optimize",
    "vr-build", "vr-release", "vr-docs", "vr-status",
]
SKIP_DIRS = {".git", "node_modules", "__pycache__", "Library", "Temp", "Obj", "Builds"}
TEXT_EXT = {".md", ".json", ".py", ".yml", ".yaml", ".txt", ".ps1", ".cs", ".asmdef", ".gitignore"}
# Patterns assembled so this file does not match itself.
WIN_ABS = re.compile(r"\b[A-Za-z]:\\(?:Users|Program Files|Windows)\\")
SECRET_PATTERNS = [
    re.compile("-----BEGIN [A-Z ]*" + "PRIVATE KEY-----"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    re.compile(r"(?i)\b(api[_-]?key|secret|password|token)\b\s*[:=]\s*[\"'][^\"'<{$][^\"']{11,}[\"']"),
]

errors = []
checks = []


def err(msg):
    errors.append(msg)


def ok(msg):
    checks.append(msg)


def rel(p):
    return os.path.relpath(p, ROOT).replace("\\", "/")


def walk():
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for fn in fns:
            yield os.path.join(dp, fn)


def read(p):
    with open(p, "r", encoding="utf-8") as f:
        return f.read()


def parse_front_matter(text):
    """Minimal front matter parser: key: value, and '- item' lists. Returns dict or None."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    data, key = {}, None
    for line in text[4:end].split("\n"):
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*)$", line)
        if m:
            key = m.group(1)
            data[key] = m.group(2).strip().strip('"')
        elif line.lstrip().startswith("- ") and key:
            cur = data.get(key)
            if not isinstance(cur, list):
                cur = [] if cur in ("", None) else [cur]
            cur.append(line.lstrip()[2:].strip().strip('"'))
            data[key] = cur
        else:
            err("%s: unparseable front matter line: %r" % ("front matter", line))
    return data


def check_json():
    n = 0
    for p in walk():
        if p.endswith(".json") or p.endswith(".json.example"):
            n += 1
            try:
                json.loads(read(p))
            except Exception as e:  # noqa: BLE001
                err("%s: invalid JSON (%s)" % (rel(p), e))
    ok("JSON files parsed: %d" % n)


def check_agents():
    d = os.path.join(ROOT, ".claude", "agents")
    names = set()
    if not os.path.isdir(d):
        err(".claude/agents missing")
        return names
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".md"):
            continue
        p = os.path.join(d, fn)
        fm = parse_front_matter(read(p))
        if fm is None:
            err("%s: missing front matter" % rel(p))
            continue
        name = fm.get("name")
        if name != fn[:-3]:
            err("%s: name %r does not match file name" % (rel(p), name))
        if not fm.get("description"):
            err("%s: missing description" % rel(p))
        tools = [t.strip() for t in str(fm.get("tools", "")).split(",") if t.strip()]
        if not tools:
            err("%s: tools must be listed explicitly (least privilege)" % rel(p))
        for t in tools:
            if t not in KNOWN_TOOLS:
                err("%s: unknown tool %r" % (rel(p), t))
        names.add(name)
    for a in REQUIRED_AGENTS:
        if a not in names:
            err("required agent missing: %s" % a)
    ok("agents: %d found" % len(names))
    return names


def check_skills():
    d = os.path.join(ROOT, ".claude", "skills")
    names = set()
    if not os.path.isdir(d):
        err(".claude/skills missing")
        return names
    for sub in sorted(os.listdir(d)):
        p = os.path.join(d, sub, "SKILL.md")
        if not os.path.isfile(p):
            err("%s: SKILL.md missing" % rel(os.path.join(d, sub)))
            continue
        text = read(p)
        fm = parse_front_matter(text)
        if fm is None:
            err("%s: missing front matter" % rel(p))
            continue
        if fm.get("name") != sub:
            err("%s: name %r does not match folder" % (rel(p), fm.get("name")))
        if not fm.get("description"):
            err("%s: missing description" % rel(p))
        names.add(sub)
        if sub in REQUIRED_COMMANDS:
            for sec in ("## Inputs", "## Agents involved", "## Allowed changes",
                        "## Procedure", "## Expected outputs", "## Validation",
                        "## Stop conditions"):
                if sec not in text:
                    err("%s: command skill missing section %s" % (rel(p), sec))
        else:
            for sec in ("## When to use", "## Procedure", "## Outputs", "## Validation", "## References"):
                if sec not in text:
                    err("%s: task skill missing section %s" % (rel(p), sec))
    for c in REQUIRED_COMMANDS:
        if c not in names:
            err("required command skill missing: %s" % c)
    ok("skills: %d found (%d commands)" % (len(names), len([n for n in names if n in REQUIRED_COMMANDS])))
    return names


def check_rules():
    d = os.path.join(ROOT, ".claude", "rules")
    n = 0
    if not os.path.isdir(d):
        err(".claude/rules missing")
        return
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".md"):
            continue
        n += 1
        text = read(os.path.join(d, fn))
        if text.startswith("---\n"):
            fm = parse_front_matter(text)
            if fm is None or "paths" not in fm:
                err(".claude/rules/%s: front matter must define paths" % fn)
    ok("rules: %d found" % n)


def check_claude_md(agent_names, skill_names):
    p = os.path.join(ROOT, "CLAUDE.md")
    if not os.path.isfile(p):
        err("CLAUDE.md missing")
        return
    text = read(p)
    for m in re.finditer(r"^@(\S+)\s*$", text, re.M):
        target = os.path.join(ROOT, m.group(1))
        if not os.path.isfile(target):
            err("CLAUDE.md: import not found: %s" % m.group(1))
    for a in REQUIRED_AGENTS:
        if a not in text:
            err("CLAUDE.md does not mention agent %s" % a)
    for c in REQUIRED_COMMANDS:
        if "`/%s`" % c not in text:
            err("CLAUDE.md does not list command /%s" % c)
    ok("CLAUDE.md imports and catalogue checked")


def check_links():
    pat = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
    n = 0
    for p in walk():
        if not p.endswith(".md"):
            continue
        in_fence = False
        for line in read(p).split("\n"):
            if line.strip().startswith("```"):
                in_fence = not in_fence
            if in_fence:
                continue
            for m in pat.finditer(line):
                target = m.group(1)
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target = target.split("#")[0]
                if not target:
                    continue
                n += 1
                full = os.path.normpath(os.path.join(os.path.dirname(p), target))
                if not os.path.exists(full):
                    err("%s: broken link %s" % (rel(p), m.group(1)))
    ok("relative Markdown links checked: %d" % n)


def check_text_hygiene():
    n = 0
    for p in walk():
        ext = os.path.splitext(p)[1]
        if ext not in TEXT_EXT and os.path.basename(p) != ".gitignore":
            continue
        if rel(p) == "scripts/validate-workspace.py":
            continue
        try:
            text = read(p)
        except UnicodeDecodeError:
            err("%s: not UTF-8" % rel(p))
            continue
        n += 1
        if WIN_ABS.search(text):
            err("%s: machine-specific absolute Windows path" % rel(p))
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                err("%s: possible secret (%s)" % (rel(p), pat.pattern[:30]))
    ok("text files scanned for absolute paths and secrets: %d" % n)


def check_local_settings_not_committed():
    gi = os.path.join(ROOT, ".gitignore")
    if not os.path.isfile(gi) or ".claude/settings.local.json" not in read(gi):
        err(".gitignore must ignore .claude/settings.local.json")
    if os.path.isfile(os.path.join(ROOT, ".claude", "settings.local.json")):
        ok("note: .claude/settings.local.json exists locally (ignored by Git)")
    ok(".gitignore covers local settings")


def check_settings():
    p = os.path.join(ROOT, ".claude", "settings.json")
    if not os.path.isfile(p):
        err(".claude/settings.json missing")
        return
    s = json.loads(read(p))
    perm = s.get("permissions", {})
    if perm.get("defaultMode") in ("bypassPermissions",):
        err("settings.json: bypassPermissions must not be the default")
    for rule in perm.get("allow", []):
        if rule in ("Bash", "PowerShell", "Bash(*)", "PowerShell(*)", "WebFetch", "WebSearch"):
            err("settings.json: overly broad allow rule %r" % rule)
    if not any(".env" in r for r in perm.get("deny", [])):
        err("settings.json: deny rules must cover .env files")
    ok("settings.json permissions are least-privilege")


def check_hooks_and_ci():
    p = os.path.join(ROOT, ".claude", "settings.json")
    s = json.loads(read(p))
    n = 0
    for event, groups in s.get("hooks", {}).items():
        for g in groups:
            if event in ("PreToolUse", "PostToolUse") and g.get("matcher") in (None, "", "*"):
                err("settings.json: %s hook must have a narrow matcher" % event)
            for h in g.get("hooks", []):
                n += 1
                if h.get("type") != "command":
                    err("settings.json: unexpected hook type in %s" % event)
                if not isinstance(h.get("timeout"), int) or h["timeout"] > 60:
                    err("settings.json: hook in %s needs a timeout of 60 s or less" % event)
                if h.get("command") in ("sh", "bash", "powershell", "pwsh", "cmd"):
                    err("settings.json: hooks must use exec form with a script, not a shell (%s)" % event)
                for a in h.get("args", []):
                    if a.startswith("${CLAUDE_PROJECT_DIR}/"):
                        if not os.path.isfile(os.path.join(ROOT, a[len("${CLAUDE_PROJECT_DIR}/"):])):
                            err("settings.json: hook script missing: %s" % a)
    if n and not os.path.isfile(os.path.join(ROOT, ".claude", "hooks", "tests", "test_hooks.py")):
        err("hooks configured but .claude/hooks/tests/test_hooks.py is missing")
    ok("hook configuration checked: %d hook(s)" % n)
    wf = os.path.join(ROOT, ".github", "workflows")
    m = 0
    if os.path.isdir(wf):
        for fn in sorted(os.listdir(wf)):
            for line in read(os.path.join(wf, fn)).split("\n"):
                mm = re.match(r"\s*-?\s*uses:\s*(\S+)", line)
                if mm:
                    m += 1
                    if not re.search(r"@[0-9a-f]{40}$", mm.group(1)):
                        err(".github/workflows/%s: action not pinned to a commit SHA: %s" % (fn, mm.group(1)))
    ok("workflow action pinning checked: %d action(s)" % m)
    if os.path.isfile(os.path.join(ROOT, ".mcp.json")):
        mj = json.loads(read(os.path.join(ROOT, ".mcp.json")))
        for name, cfg in mj.get("mcpServers", {}).items():
            blob = json.dumps(cfg)
            for val in re.findall(r'"(?:Authorization|[A-Z_]*(?:TOKEN|KEY|SECRET)[A-Z_]*)":\s*"([^"]*)"', blob):
                if val and "${" not in val:
                    err(".mcp.json: server %s has a literal credential value" % name)
        ok(".mcp.json servers checked: %d" % len(mj.get("mcpServers", {})))
    else:
        ok("no .mcp.json (no project MCP servers enabled)")


def main():
    check_json()
    agent_names = check_agents()
    skill_names = check_skills()
    check_rules()
    check_claude_md(agent_names, skill_names)
    check_links()
    check_text_hygiene()
    check_local_settings_not_committed()
    check_settings()
    check_hooks_and_ci()
    for c in checks:
        print("ok   " + c)
    for e in errors:
        print("FAIL " + e)
    if errors:
        print("RESULT: FAILED (%d problem(s))" % len(errors))
        return 1
    print("RESULT: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
