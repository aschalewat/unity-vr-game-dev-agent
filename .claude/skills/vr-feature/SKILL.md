---
name: vr-feature
description: Implement a feature from approved requirements and acceptance criteria.
argument-hint: "<feature name or requirement id>"
disable-model-invocation: true
---

# /vr-feature

Arguments: `$ARGUMENTS`

## Inputs
- Approved requirements and acceptance criteria. Relevant ADRs.

## Agents involved
- unity-gameplay-engineer
- unity-xr-interaction-engineer
- unity-ui-audio-engineer
- unity-test-automation-engineer
- unity-code-reviewer (independent)

## Allowed changes
- Only files in the feature's owner areas per `.claude/rules/agent-handoff.md`. Shared files by the Orchestrator, sequentially.

## Procedure
1. Confirm requirements are approved; if not, stop.
2. Write a short plan: files, owners, tests.
3. Implement in small steps, one owner per file; run the skill `unity-csharp-component` for new components.
4. Add Edit Mode tests; add Play Mode tests where lifecycle matters.
5. Run `/vr-test`.
6. Request `/vr-review` from a reviewer that did not write the code.
7. Update docs through documentation-engineer.

## Expected outputs
- Code and tests
- Test evidence
- Review report
- Doc updates

## Validation
- Compile status stated (verified only if Unity compiled it).
- Acceptance criteria mapped to tests or marked manual.

## Stop conditions
- Requirements missing or unapproved.
- Feature needs a new dependency: stop for approval.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
