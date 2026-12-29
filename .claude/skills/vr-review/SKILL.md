---
name: vr-review
description: Run independent code, design, security, performance and XR comfort reviews.
argument-hint: "[code|design|security|performance|all] [target]"
disable-model-invocation: true
---

# /vr-review

Arguments: `$ARGUMENTS`

## Inputs
- Change set (Git diff or file list) and the requirements.

## Agents involved
- unity-code-reviewer
- vr-security-license-reviewer
- vr-performance-engineer (review mode)
- vr-game-product-designer (design review)

## Allowed changes
- Reports only, written to `docs/reviews/` by the Orchestrator from reviewer output. Reviewers do not edit code.

## Procedure
1. Ensure each reviewer did not author the change.
2. Delegate each review with `prompts/` templates.
3. Collect findings with severity, file:line, impact, fix.
4. Orchestrator tracks resolution: fixed, accepted with rationale, or open.
5. Critical and High findings must be resolved before acceptance.

## Expected outputs
- Review report from `templates/review-report.md`
- Finding status table

## Validation
- No Critical or High finding open.
- Accepted Medium/Low findings have a rationale.

## Stop conditions
- Reviewer cannot verify a point: record UNVERIFIED rather than assume.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
