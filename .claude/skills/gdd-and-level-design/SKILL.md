---
name: gdd-and-level-design
description: Produce a GDD and level design with testable acceptance criteria for a VR game.
---

# gdd-and-level-design

## When to use
- Starting or revising game design.

## Inputs
- Idea or plan.

## Procedure
1. Define pillars, audience, session length and comfort targets.
2. Write the core loop and moment-to-moment actions in terms of controller actions the Rift CV1 provides.
3. Define mechanics with rules, numbers (tunable via ScriptableObjects) and failure states.
4. Level flow: onboarding, difficulty ramp, rest points, play-area use.
5. User stories with acceptance criteria tagged headless or headset.
6. Accessibility: seated, one-handed, left-handed, subtitles, colour contrast, volume.
7. Risks and cut-lines.

## Outputs
- `docs/design/gdd.md`
- Level flow diagram or table

## Validation
- Every mechanic has an acceptance test or manual check.

## References
- `templates/design-document.md`
