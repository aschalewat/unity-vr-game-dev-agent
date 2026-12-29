# Bug investigation and root-cause analysis

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Symptom: {{symptom}}. Reproduction: {{steps}}. Logs: {{logs}}. Recent changes: {{changes}}.

## Objective
Find the root cause with evidence and propose the smallest fix and a regression test.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- Do not fix before the cause is shown.

## Expected artefacts
- Cause analysis
- Fix proposal
- Regression test

## Acceptance criteria
- The cause is demonstrated by log, test or code path, not guessed.

## Evidence required
- Reproduction result, log excerpts, test results.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
- The bug is in the most recent change.
