---
name: vr-plan
description: Turn a VR game idea into scope, a GDD outline, risks and a phased plan.
argument-hint: "<game idea or path to a brief>"
disable-model-invocation: true
---

# /vr-plan

Arguments: `$ARGUMENTS`

## Inputs
- A game idea (text or file). Target defaults to PC VR on Rift CV1.

## Agents involved
- vr-game-product-designer (lead)
- unity-vr-architect (feasibility notes)

## Allowed changes
- Create or update `docs/design/plan.md` from `templates/project-plan.md`. No code, no settings.

## Procedure
1. Read `docs/implementation-status.md` and any existing `docs/design/` files.
2. Restate the idea, target hardware and constraints; list assumptions.
3. Delegate scope, GDD outline and risks to vr-game-product-designer.
4. Ask unity-vr-architect for technical feasibility and unknowns (package, comfort, performance).
5. Merge into a phased plan with deliverables, dependencies, risks and acceptance criteria.
6. Present the plan and the minimum decisions needed from the human.

## Expected outputs
- `docs/design/plan.md`
- Risk list with owners
- Open questions

## Validation
- Every phase has testable acceptance criteria.
- Each criterion states whether it needs a headset.
- `python scripts/validate-workspace.py` passes if workspace files changed.

## Stop conditions
- Idea too vague to scope: ask up to three questions, then stop.
- Target conflicts with PC VR scope: stop and ask.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
