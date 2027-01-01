---
name: vr-bootstrap
description: Inspect and initialise a Unity VR project safely.
argument-hint: "[existing project path]"
disable-model-invocation: true
---

# /vr-bootstrap

Arguments: `$ARGUMENTS`

## Inputs
- Path to an existing Unity project, or none to create a scaffold plan.

## Agents involved
- unity-vr-architect (lead)
- unity-test-automation-engineer
- vr-security-license-reviewer

## Allowed changes
- Read-only inspection first. Creating `UnityProject/` files only after the human approves the inspection report. Never overwrite existing projects.

## Procedure
1. Run the skill `unity-project-reconnaissance`.
2. Report Unity version, packages, render pipeline, XR settings, tests, Git state and gaps.
3. If no project exists, explain Unity Hub creation steps (Unity 6 LTS, URP template) and wait; do not fabricate Unity binary assets.
4. After approval, propose the minimal additive changes and apply them in small steps.
5. Run `/vr-test` static checks.

## Expected outputs
- Reconnaissance report
- Gap list
- Approved change list

## Validation
- No existing file overwritten.
- `git status` shows only intended additions.

## Stop conditions
- Unity editor missing: report, give installation steps, stop.
- Existing project uses another pipeline: keep it and ask.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
