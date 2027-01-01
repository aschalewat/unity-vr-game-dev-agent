# Sprint planning and status reporting

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Sprint goal: {{goal}}. Backlog: {{items}}. Status file: `docs/implementation-status.md`.

## Objective
Plan the sprint or report status truthfully.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- Status uses PASSED, FAILED, INFRASTRUCTURE FAILURE, SKIPPED, NOT RUN.

## Expected artefacts
- Plan or status report
- Updated status file

## Acceptance criteria
- Each task has an owner, acceptance criteria and a verification command.

## Evidence required
- Latest command output for the claims made.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
- Work is done because it was written.
