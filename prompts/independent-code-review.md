# Independent code review

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Change: {{diff_or_files}}. Author: {{author_agent}}. Requirements: {{path}}.

## Objective
Review for correctness, lifecycle, null safety, allocations, async, references, XR input and testability.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- Read only. Do not review your own change.

## Expected artefacts
- `templates/review-report.md` with findings (severity, file:line, impact, fix)

## Acceptance criteria
- Every finding is reproducible from the code or labelled UNVERIFIED.

## Evidence required
- File and line for each finding; list of what was not verifiable.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
