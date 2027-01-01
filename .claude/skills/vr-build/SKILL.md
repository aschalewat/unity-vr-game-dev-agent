---
name: vr-build
description: Create a reproducible Windows PC VR build.
argument-hint: "[development|release]"
disable-model-invocation: true
---

# /vr-build

Arguments: `$ARGUMENTS`

## Inputs
- Build type. `UNITY_EDITOR_PATH`. Clean `git status` preferred.

## Agents involved
- build-release-engineer (lead)
- unity-test-automation-engineer

## Allowed changes
- Build output outside the repository tree or in the ignored `UnityProject/Builds/`. No tags, no uploads.

## Procedure
1. Confirm Unity version matches `ProjectSettings/ProjectVersion.txt`.
2. Run `/vr-test` static and Edit Mode first.
3. Ask the human to approve the build command before running it.
4. Run the documented batch build (skill `windows-build-packaging`).
5. Write the build manifest: Unity version, commit SHA, lock hash, command, file hashes.

## Expected outputs
- Build folder
- Manifest
- Log excerpt

## Validation
- Build log has no errors.
- The player starts without a headset and shows a graceful state (manual check; NOT RUN if skipped).

## Stop conditions
- Unity missing or licence unavailable: INFRASTRUCTURE FAILURE, stop.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
