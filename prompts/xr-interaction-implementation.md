# XR interaction implementation

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Interaction: {{interaction}}. Device: Oculus Rift CV1 with Touch controllers via OpenXR. XRI version: {{version_or_UNVERIFIED}}.

## Objective
Implement the interaction using actions and an input abstraction.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- Follow `.claude/rules/xr-openxr-input.md`.
- No Quest-only features.

## Expected artefacts
- Input actions plan
- Interface and implementation
- Tests with a fake input
- Manual headset checklist

## Acceptance criteria
- Works headless with the fake input.
- Disconnected controller handled.

## Evidence required
- Package component names you actually read; manual checks marked NOT RUN.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
- Rift CV1 and Rift S behave identically.
