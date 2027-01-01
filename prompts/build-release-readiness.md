# Build and release readiness

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Version: {{version}}. Unity path via `UNITY_EDITOR_PATH`. Candidate commit: {{sha}}.

## Objective
Check every release gate and prepare the candidate pack.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- No distribution without human approval.

## Expected artefacts
- `templates/release-checklist.md` completed
- Manifest
- Release notes
- Rollback steps

## Acceptance criteria
- Each gate is PASSED with evidence, or stated NOT RUN or FAILED.

## Evidence required
- Logs, hashes, review records.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
- That any gate passed without evidence.
