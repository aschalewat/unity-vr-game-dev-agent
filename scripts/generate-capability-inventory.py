#!/usr/bin/env python3
"""Generate docs/agents/capability-inventory.json from the files on disk.

Deterministic (sorted, no timestamps) so it can be checked in CI:
  python scripts/generate-capability-inventory.py          # write the file
  python scripts/generate-capability-inventory.py --check  # exit 1 if it is out of date
Python 3.8+, standard library only.
"""
import importlib.util
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "docs", "agents", "capability-inventory.json")

spec = importlib.util.spec_from_file_location("vw", os.path.join(ROOT, "scripts", "validate-workspace.py"))
vw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vw)


def build():
    agents, skills = [], []
    ad = os.path.join(ROOT, ".claude", "agents")
    for fn in sorted(os.listdir(ad)):
        if fn.endswith(".md"):
            fm = vw.parse_front_matter(vw.read(os.path.join(ad, fn)))
            tools = [t.strip() for t in fm["tools"].split(",")]
            agents.append({
                "name": fm["name"], "model": fm.get("model", "inherit"), "tools": tools,
                "can_run_shell": any(t in ("Bash", "PowerShell") for t in tools),
                "can_write_files": any(t in ("Write", "Edit") for t in tools),
                "description": fm["description"],
            })
    sd = os.path.join(ROOT, ".claude", "skills")
    for sub in sorted(os.listdir(sd)):
        fm = vw.parse_front_matter(vw.read(os.path.join(sd, sub, "SKILL.md")))
        skills.append({
            "name": sub,
            "kind": "command" if sub in vw.REQUIRED_COMMANDS else "task-skill",
            "manual_only": fm.get("disable-model-invocation") == "true",
            "description": fm["description"],
        })
    settings = json.loads(vw.read(os.path.join(ROOT, ".claude", "settings.json")))
    hooks = []
    for event, groups in sorted(settings.get("hooks", {}).items()):
        for g in groups:
            for h in g.get("hooks", []):
                hooks.append({"event": event, "matcher": g.get("matcher", "*"),
                              "script": (h.get("args") or [""])[0].replace("${CLAUDE_PROJECT_DIR}/", ""),
                              "timeout_seconds": h.get("timeout")})
    perm = settings.get("permissions", {})
    mcp_path = os.path.join(ROOT, ".mcp.json")
    mcp = sorted(json.loads(vw.read(mcp_path)).get("mcpServers", {})) if os.path.isfile(mcp_path) else []
    return {
        "schema_version": 1,
        "generated_by": "scripts/generate-capability-inventory.py",
        "agents": agents,
        "skills": skills,
        "hooks": hooks,
        "permissions": {"default_mode": perm.get("defaultMode"),
                        "allow_rules": len(perm.get("allow", [])),
                        "ask_rules": len(perm.get("ask", [])),
                        "deny_rules": len(perm.get("deny", []))},
        "mcp_servers_enabled_in_project": mcp,
        "mcp_note": "No MCP server is enabled by default. See docs/mcp/mcp-catalogue.md.",
    }


def main():
    text = json.dumps(build(), indent=2, ensure_ascii=False) + "\n"
    if "--check" in sys.argv:
        cur = open(OUT, encoding="utf-8").read() if os.path.isfile(OUT) else ""
        if cur.replace("\r\n", "\n") != text:
            print("FAIL capability inventory is out of date; run: python scripts/generate-capability-inventory.py")
            return 1
        print("ok   capability inventory is current")
        return 0
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote " + os.path.relpath(OUT, ROOT).replace("\\", "/"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
