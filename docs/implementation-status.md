# Implementation status

Last updated: 2026-12-29. Spelling: British.

## Phase summary

| Phase | Status |
|---|---|
| 0 Reconnaissance | Complete (no files changed) |
| 1 Architecture and plan | Approved by the user (2026-12-29) |
| 2 Core workspace | Accepted by the user and committed locally (d8f0247) |
| 3 Hooks and MCP | Accepted by the user (2026-12-29) and committed locally |
| 4 Unity VR sample | Not started, deferred until Unity 6 LTS is installed |
| 5 Validation | Not started |
| 6 Independent review | Not started |
| 7 Handover | Not started |

## Decisions confirmed by the user

- Headset: Oculus Rift CV1 (PC VR, outside-in tracking, Touch controllers).
- Hosting and CI: GitHub (GitHub Actions).
- IDE: Visual Studio.
- Spelling: British.
- Order: workspace first, Unity sample after Unity 6 is installed (coordinator default, user did not object).

## Phase 0 findings (verified on the machine)

- Repository folder was empty and not under Git.
- Windows 11 Home, Windows PowerShell 5.1. `pwsh` and `jq` absent. Git 2.56.1, Node 24.15, Python 3.9.13, .NET SDK 5.0.402, `gh` present.
- Claude Code 2.1.354.
- Unity editors found under `D:\IMSTAALLATIONS\Unity`: 2017.4.27f1, 2017.4.35f1, 2020.3.16f1. No Unity 6.
- Visual Studio and Rider not found (IntelliJ IDEA and PyCharm only).
- Active OpenXR runtime: Oculus OpenXR (Meta Horizon Link, `OVRService` running). GPU RTX 2070 SUPER. Headset not tested.

## Claude Code schema, verified against official docs (code.claude.com, read 2026-12-29)

Items marked (S) came from a summary of the page, not verbatim text, and must be re-checked against the installed CLI behaviour before use.

- Subagents: `.claude/agents/*.md`; frontmatter `name`, `description` required; optional `tools`, `disallowedTools`, `model`, `permissionMode`, `maxTurns`, `skills`, `mcpServers`, `hooks`, `memory`, `background`, `effort`, `isolation: worktree`, `color`.
- Skills: `.claude/skills/<name>/SKILL.md` preferred; `.claude/commands/*.md` still works. Fields include `description`, `argument-hint`, `allowed-tools`, `disable-model-invocation`, `user-invocable`, `context: fork`, `agent`, `paths` (S). `$ARGUMENTS` supported (S).
- Rules: `.claude/rules/*.md`, optional `paths:` frontmatter (only field read). Path rules load on Read/Write/Edit, not on shell edits.
- CLAUDE.md `@path` imports, max four hops, forward slashes on Windows.
- Settings: `.claude/settings.json` (shared), `.claude/settings.local.json` (personal, gitignored). Precedence: managed, CLI, local, project, user. Permissions: `allow`, `ask`, `deny`, `defaultMode`; evaluation order deny, ask, allow.
- Hooks: 34 events listed in docs (we plan to use SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop, SubagentStop, Notification). Structure: event, matcher group, `hooks[]` with `type: command`, `command`, `args`, `timeout`, `onFailure`. Exit 2 blocks on PreToolUse. `${CLAUDE_PROJECT_DIR}` supported. `permissionDecision` values and the full PreToolUse output schema are (S) and must be fixture-tested.
- MCP: project `.mcp.json` with `mcpServers`; types `stdio`, `http`; `${VAR}` and `${VAR:-default}` expansion; interactive approval required for project servers.

## Proposed repository layout

```
CLAUDE.md  README.md  CONTRIBUTING.md  CHANGELOG.md  .gitignore  .mcp.json (optional, minimal)
.claude/{settings.json, settings.local.json.example, rules/, agents/, skills/, hooks/}
prompts/  templates/  scripts/  mcp/  docs/{architecture,setup,agents,commands,skills,hooks,mcp,security,testing,performance,release,troubleshooting,decisions}
.github/workflows/
UnityProject/            (Phase 4, after Unity 6 install)
```

## Design decisions proposed

1. **Commands as skills.** Each `/vr-*` command is `.claude/skills/<name>/SKILL.md` with `disable-model-invocation: true` for side-effecting ones. Task skills (reconnaissance, XR setup, profiling and so on) live alongside as model-invocable skills. No duplicate `.claude/commands/` folder, to avoid two sources of truth.
2. **Agents.** 12 files as specified. Read-only roles (designer, reviewers) get `tools: Read, Glob, Grep` plus a narrowly scoped write tool only where a document is their output. No agent gets `Bash` except test-automation and build-release, and those are constrained by settings rules and hooks.
3. **Precedence** (documented in CLAUDE.md): managed settings, user request in chat, `.claude/settings*.json` permissions and hooks, CLAUDE.md, path-scoped rules, agent and skill instructions. Safety rules cannot be relaxed by lower layers.
4. **Settings.** `defaultMode: default`. Deny reads of `.env*`, `*.pem`, `*.key`, credentials and `~/.ssh`. Deny `git push --force`, `git reset --hard`, `rm -rf`, `Remove-Item -Recurse` outside approved paths, `curl | sh` patterns. `ask` for installs, `git push`, network and builds. `allow` only read-only git and the validation scripts.
5. **Hooks** in Python 3 standard library (Python 3.9 is present, so no newer syntax), called with `command` plus `args`. Fixture tests via `unittest`. Matchers kept narrow. Disable with `disableAllHooks` in local settings.
6. **MCP.** Ship no MCP server by default. Document GitHub (via `gh` CLI first, MCP optional), docs search and a Unity-editor integration as optional candidates, each to be verified against its authoritative source before it is marked supported. No Unity MCP server is asserted to exist until verified.
7. **CI.** GitHub Actions running JSON/YAML validation, workspace validator, hook tests and a secret scan, with pinned action versions (commit SHAs looked up at implementation time). No Unity or headset steps until a Unity licensing strategy exists.
8. **Rift CV1 specifics.** Outside-in tracking needs sensors and a defined play area, uses Oculus Touch controllers, supports OpenXR through the Oculus runtime. Doc and rule text will say what is unverified (for example OpenXR feature groups and the controller profile Unity exposes for it) until checked in the installed Unity 6 packages.

## Quality gates per phase

Each phase ends with: files listed, validation command and real output recorded here, items NOT RUN stated, and explicit human approval before the next phase.

## Phase 2 file list and acceptance criteria

Files: `CLAUDE.md`, `.gitignore`, `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `.claude/settings.json`, `.claude/settings.local.json.example`, 10 rule files, 12 agent files, 14 command skills, 14 task skills, `prompts/` (13 templates), `templates/` (plan, design doc, review report, test plan, release checklist, dependency register, asset register), `scripts/validate-workspace.py`.

Acceptance: JSON parses, frontmatter parses, every agent, skill and rule reference resolves, no secrets or absolute machine paths, validator output recorded.

## Open items

- Unity 6 LTS and Visual Studio (with Unity workload) installation by the user before Phase 4.
- Confirm `git init` and whether to add a GitHub remote (not done).

## Phase 2 evidence (2026-12-29)

Created: local `git init` (branch `main`, no remote, nothing committed), `.gitignore`, `CLAUDE.md`, `.claude/settings.json`, `.claude/settings.local.json.example`, 11 rule files (10 topics plus the hand-off contract), 12 agents, 14 command skills, 14 task skills, 13 prompt templates, 7 document templates, `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `scripts/validate-workspace.py`.

Command: `python scripts/validate-workspace.py`
Result: PASSED (2 JSON files, 12 agents, 28 skills of which 14 commands, 11 rules, CLAUDE.md imports, 3 relative links, 78 text files scanned, settings permissions check).

Negative test (broken copy in a scratch folder: invalid JSON, mismatched agent name, broken link, absolute Windows path): validator reported FAILED with 5 problems, exit code 1.

NOT RUN / UNVERIFIED:
- Loading the agents, skills and rules in a fresh interactive Claude Code session was not exercised. The validator checks structure only, not that Claude Code accepts every field.
- Permission rule syntax for `PowerShell(...)` was taken from the docs examples; behaviour of each rule (for example bare `git status` versus `git status *`) has not been tested in a live session.
- All Unity, OpenXR, XRI, URP package names and menu paths in skills are instructions to verify against installed packages; none were checked (no Unity 6 installed).
- Hooks, MCP and CI are Phase 3. The documentation set under `docs/` (other than this file) is not yet written.

## Phase 3 evidence (2026-12-29)

Created: `.claude/hooks/` (`hooklib.py`, `pre_tool_use.py`, `session_start.py`, `user_prompt_submit.py`, `post_tool_use.py`, `stop_check.py`, `tests/test_hooks.py`), hook wiring in `.claude/settings.json`, `.gitattributes`, `.github/workflows/validate.yml`, `scripts/generate-capability-inventory.py`, `docs/agents/capability-inventory.json`, `docs/hooks/hook-reference.md`, `docs/mcp/mcp-catalogue.md`, `mcp/` examples, `docs/security/permissions-and-secrets.md`. Validator extended (hook wiring, timeouts, narrow matchers, workflow SHA pinning, MCP literal credentials).

| Command | Result |
|---|---|
| `python -m unittest discover -s .claude/hooks/tests` | PASSED, 17 tests |
| `python scripts/validate-workspace.py` | PASSED (6 hooks, 2 pinned actions, no `.mcp.json`) |
| `python scripts/generate-capability-inventory.py --check` | PASSED |
| Validator on a deliberately broken copy (wildcard matcher, 900 s timeout, unpinned action, literal MCP token) | FAILED with exactly those 4 problems |

Defect found and fixed during Phase 3: the first version of the `disable-hooks` rule matched substrings such as "rm" in ordinary text and blocked this workspace's own documentation edit in the live session. It now matches only real tampering commands, with a regression test.

Schema provenance: hook event names, exec form, exit codes, SessionStart/UserPromptSubmit context, Stop `decision: block` and `stop_hook_active` were read verbatim from the official hooks page. `permissionDecision` values and PostToolUse `additionalContext` were partly summary-sourced.

Observed in a live session: the UserPromptSubmit hint, the PreToolUse guard (the defect above) and SessionStart (on resume) all fired. Stop, SubagentStop and PostToolUse have not been observed live.

NOT RUN / UNVERIFIED:
- Stop, SubagentStop and PostToolUse behaviour in a live interactive session (fixture-tested only).
- GitHub Actions workflow has never run (no remote). Action SHAs for `actions/checkout` v7.0.1 and `actions/setup-python` v7.1.0 came from a page read; a human must confirm them on GitHub.
- No MCP server installed or connected. GitHub MCP read-only flag and the CoplayDev Unity MCP transport and code-execution behaviour are UNVERIFIED. No official Unity MCP was found.
- `gh` is not authenticated on this machine; no GitHub API calls were made.
- Docker availability not checked.

## Next step

Phase 4 waits for the user to confirm Unity 6 LTS (with Windows Build Support) and Visual Studio are installed. Then run `/vr-bootstrap` to inspect the install and agree the scaffold.
