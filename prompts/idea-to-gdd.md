# Idea to GDD

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Game idea: {{idea}}. Target: PC VR, Oculus Rift CV1, Unity 6 LTS. Audience: {{audience}}.

## Objective
Produce a GDD outline, scope, risks and acceptance criteria.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- Design only for Touch controllers and room-scale on Rift CV1.
- No production code.

## Expected artefacts
- `docs/design/gdd.md` from `templates/design-document.md`
- Risk list
- Open questions

## Acceptance criteria
- Core loop, mechanics, level flow, comfort and accessibility are defined.
- Each user story has testable acceptance criteria tagged headless or headset.

## Evidence required
- The files written and the sources of any claims about hardware.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
- Hand tracking, passthrough or Quest features.
