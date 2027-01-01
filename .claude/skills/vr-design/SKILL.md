---
name: vr-design
description: Create or update a GDD, gameplay loop, player journey and acceptance criteria.
argument-hint: "<feature or whole-game scope>"
disable-model-invocation: true
---

# /vr-design

Arguments: `$ARGUMENTS`

## Inputs
- Approved plan or brief. Existing GDD path if updating.

## Agents involved
- vr-game-product-designer (lead)
- unity-ui-audio-engineer (comfort and accessibility review, read only input)

## Allowed changes
- Create or update files in `docs/design/` from `templates/design-document.md`.

## Procedure
1. Read existing design docs and the plan.
2. Define personas, core loop, mechanics, player journey, level flow and comfort/accessibility settings.
3. Write user stories with acceptance criteria tagged `headless` or `headset`.
4. List design risks and cut-lines.
5. Summarise changes and request approval of requirements.

## Expected outputs
- Updated `docs/design/gdd.md`
- Acceptance criteria list
- Change summary

## Validation
- No design item depends on hardware the Rift CV1 lacks.
- Every mechanic has a comfort note.

## Stop conditions
- Requirements unapproved: stop after presenting, do not hand to implementers.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
