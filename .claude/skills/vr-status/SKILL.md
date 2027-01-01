---
name: vr-status
description: Report the current phase, tasks, blockers, risks, test evidence and next actions.
argument-hint: ""
---

# /vr-status

Arguments: `$ARGUMENTS`

## Inputs
- None.

## Agents involved
- Orchestrator only (no subagents needed).

## Allowed changes
- None. Read-only. Optionally update `docs/implementation-status.md` if the human asks.

## Procedure
1. Read `docs/implementation-status.md`.
2. Run `git status` and `python scripts/validate-workspace.py`.
3. Summarise: phase, done, not done, tested, NOT RUN, blockers, risks, approvals needed, next action.

## Expected outputs
- A short status report

## Validation
- Statements match the status file and command output.

## Stop conditions
- Status file missing: say so and offer to create it.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
