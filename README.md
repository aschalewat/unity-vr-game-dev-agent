# Unity VR Game Development Agent Workspace

A Claude Code workspace for designing, building, testing, reviewing and releasing Unity VR games for **Windows PC VR** (initial headset: **Oculus Rift CV1**, OpenXR, Unity 6 LTS, XR Interaction Toolkit, URP).

## Status

Phase 2 (core workspace) is in place. See [docs/implementation-status.md](docs/implementation-status.md) for what is complete, what was tested and what is NOT RUN. In particular: **no Unity 6 editor is installed on the reference machine, so no Unity code has been compiled, and no headset test has been run.** Hooks, MCP and the Unity sample are later phases.

## Quick start

1. Open this folder in Claude Code (v2.1+ was inspected).
2. Read [CLAUDE.md](CLAUDE.md).
3. Run the workspace validator:

```powershell
python scripts/validate-workspace.py
```

Expected: `RESULT: PASSED` with a list of checks and no errors.

4. In Claude Code, run `/vr-status`, then `/vr-plan <your game idea>`.

## What is here

| Path | Purpose |
|---|---|
| `CLAUDE.md` | How the system is operated, precedence, command list |
| `.claude/settings.json` | Least-privilege permissions |
| `.claude/rules/` | Modular rules, some path-scoped |
| `.claude/agents/` | 12 specialist subagents |
| `.claude/skills/` | 14 `/vr-*` commands and 14 task skills |
| `prompts/` | Reusable prompt templates |
| `templates/` | Plan, design, review, test, release, register templates |
| `scripts/` | Deterministic validation |
| `docs/` | Status, decisions, later: architecture, setup, testing, release |

## Supported scope

Windows 10/11 x64 PC VR, Unity 6 LTS, C#. Quest/Android is out of scope by default; a future Quest profile must be added deliberately via an ADR.

## Safety

No secrets in Git. Dangerous commands are denied or require approval in `.claude/settings.json`. Publishing and new dependencies need explicit human approval.
