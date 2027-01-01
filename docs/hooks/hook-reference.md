# Hook reference

Hooks are small Python 3 scripts (standard library only) in [`.claude/hooks/`](../../.claude/hooks/), wired in [`.claude/settings.json`](../../.claude/settings.json). Schema details were read from the official Claude Code hooks documentation on 2026-12-29 (see `docs/implementation-status.md` for what was verbatim and what was summary-only).

## Configured hooks

| Event | Matcher | Script | Timeout | Effect |
|---|---|---|---|---|
| SessionStart | `startup\|resume\|clear` | `session_start.py` | 10 s | Prints phase status, Git branch and safety reminders as context |
| UserPromptSubmit | all | `user_prompt_submit.py` | 10 s | Adds a one-line hint naming a matching `/vr-*` command. Never blocks |
| PreToolUse | `Bash\|PowerShell\|Read\|Edit\|Write` | `pre_tool_use.py` | 10 s | `deny` or `ask` for dangerous or risky operations; silent otherwise |
| PostToolUse | `Edit\|Write` | `post_tool_use.py` | 10 s | Checks only the edited file (JSON parses, agent/skill front matter) and adds a warning |
| Stop | all | `stop_check.py` | 15 s | Blocks once if files changed and the final message names no verification result |
| SubagentStop | all | `stop_check.py` | 15 s | Blocks once if the hand-off report headings are missing |

Notification is **not implemented**: its input schema was not verified, and a non-sensitive status line adds little over the checklist.

All hooks use exec form (`command: python`, script path in `args`, `${CLAUDE_PROJECT_DIR}`), so no shell quoting is involved. `python` must be on `PATH` (Python 3.8 or later).

## PreToolUse rules

Denied: recursive deletes, force push, `git reset --hard`, `git clean`, piping downloads into a shell or interpreter, `Invoke-Expression`, disk formatting, reading secret or credential files (including through Read, Edit and Write), dumping environment variables, tampering with hooks. Ask: `git push`, publish and release commands, package installs, network fetches, Unity batch-mode runs, history rewriting, writing outside the project. The rule ids are in the `RULES` tables in `pre_tool_use.py`.

These rules are a second layer. `.claude/settings.json` permission rules are the first. The hooks match text patterns, so they are a guard against mistakes, not a security boundary against a determined adversary.

## Failure behaviour

Every script catches its own errors and exits 0 with no output (fail open). A broken hook therefore never stops normal work, and the permission rules still apply. The trade-off is that a crashed guard silently allows. Check the audit log if behaviour looks wrong.

## Audit

Each non-silent decision appends one line to `.claude/logs/hooks.log` (gitignored): time, event, tool, rule id, decision. Commands, prompts and file contents are never logged. Read it with:

```powershell
Get-Content .claude/logs/hooks.log -Tail 20
```

## Disable or troubleshoot

1. Soft hooks (all but the PreToolUse guard): set `VR_HOOKS_DISABLE=1` in your own environment or `settings.local.json`.
2. All hooks: set `"disableAllHooks": true` in `.claude/settings.local.json` (gitignored). Leave it off normally.
3. Test a hook by hand: `'{"tool_name":"Bash","tool_input":{"command":"git clean -fd"}}' | python .claude/hooks/pre_tool_use.py` prints a `deny` decision.
4. If a legitimate command is blocked, run it yourself in a terminal, or adjust the rule in `pre_tool_use.py` and add a fixture test.

## Tests

```powershell
python -m unittest discover -s .claude/hooks/tests -v
```

Expected: `Ran 17 tests ... OK`. The tests feed JSON fixtures to each script through a subprocess and check exit code and output, in a temporary project folder. They prove the hook logic. Whether a live Claude Code session honours every output field is checked separately; the UserPromptSubmit hint was observed in the live session that built this workspace, the others are NOT RUN in a live session.

## Known limitations

- `permissionDecision` values and `PostToolUse` `additionalContext` come partly from summarised documentation. Fixture-tested only.
- `Stop` blocking relies on `git status`; in a folder that is not a Git repository it does nothing.
- Hooks do not see edits made by external tools or by the Unity Editor.
