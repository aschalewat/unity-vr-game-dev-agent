# Gameplay feature implementation

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Feature: {{feature}}. Approved requirements: {{path}}. ADRs: {{adrs}}.

## Objective
Implement the feature as small testable components with tests.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- Follow `.claude/rules/unity-csharp.md`.
- Edit only owner areas.

## Expected artefacts
- Code
- Edit Mode tests
- Play Mode tests where needed
- Editor wiring steps

## Acceptance criteria
- Acceptance criteria are mapped to tests or manual checks.
- No per-frame allocation in hot paths.

## Evidence required
- Test commands and results (or NOT RUN with reason); compile status.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
