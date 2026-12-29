# Test design

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Target: {{feature_or_system}}. Unity Test Framework version: {{version}}.

## Objective
Design Edit Mode, Play Mode and manual tests with clear separation of headless and headset tests.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- Follow `.claude/rules/testing-and-evidence.md`.

## Expected artefacts
- `templates/test-plan.md` filled
- Test code
- Run commands

## Acceptance criteria
- Each acceptance criterion has a test or a manual check.
- Failures, infrastructure failures and not-run states are distinguished.

## Evidence required
- Exact commands, outputs and result counts.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
- Unity is installed or licensed.
