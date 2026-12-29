# VR comfort review

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Scene or feature: {{target}}. Locomotion mode: {{mode}}. Headset: Rift CV1.

## Objective
Assess comfort risk: motion, turning, UI placement, frame stability, play-area use.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- Follow `.claude/rules/performance-and-comfort.md`.

## Expected artefacts
- Comfort report with risks and mitigations
- Test protocol for the headset

## Acceptance criteria
- Each risk has a mitigation and a way to test it.

## Evidence required
- Static findings from code and scenes; headset results only if a session was recorded.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
- That comfort has been tested.
