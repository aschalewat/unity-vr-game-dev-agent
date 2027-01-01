---
name: vr-xr-setup
description: Inspect or configure OpenXR, XR Origin, input actions and controller profiles for PC VR.
argument-hint: "[inspect|configure]"
disable-model-invocation: true
---

# /vr-xr-setup

Arguments: `$ARGUMENTS`

## Inputs
- Unity project. Headset: Oculus Rift CV1 unless changed.

## Agents involved
- unity-xr-interaction-engineer (lead)
- unity-vr-architect

## Allowed changes
- `inspect`: read-only. `configure`: only Editor-script or text changes agreed in the plan; settings and scene wiring done in the Editor by the human with documented steps.

## Procedure
1. Run `unity-project-reconnaissance` for versions.
2. Run `xr-origin-openxr-setup` to compare actual settings with the target.
3. Run `xr-controller-input` to check actions and bindings (Oculus Touch profile).
4. Report deviations and the exact Editor steps to fix them.
5. Add a minimal headless test where possible; mark headset checks NOT RUN.

## Expected outputs
- XR configuration report
- Editor steps
- Updated `docs/setup/openxr-rift-setup.md` (via documentation-engineer)

## Validation
- Active OpenXR runtime check recorded (registry value or Hub setting) without secrets.
- No Android settings in the PC profile.

## Stop conditions
- Package or feature name not found in installed docs: mark UNVERIFIED and stop that item.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
