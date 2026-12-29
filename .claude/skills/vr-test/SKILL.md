---
name: vr-test
description: Run appropriate static, Edit Mode, Play Mode and build tests and report headset-only tests separately.
argument-hint: "[static|editmode|playmode|build|all]"
disable-model-invocation: true
---

# /vr-test

Arguments: `$ARGUMENTS`

## Inputs
- Test scope. `UNITY_EDITOR_PATH` environment variable for Unity-based tests.

## Agents involved
- unity-test-automation-engineer (lead)
- unity-code-reviewer (read-only on failures)

## Allowed changes
- Test files and scripts only; no production code changes.

## Procedure
1. Always run `python scripts/validate-workspace.py` (static).
2. If a Unity project exists and `UNITY_EDITOR_PATH` is set, run the documented batch command from the skill `unity-test-framework`; otherwise mark Unity tests NOT RUN with the reason.
3. Classify each outcome: PASSED, FAILED, INFRASTRUCTURE FAILURE, SKIPPED, NOT RUN.
4. List headset tests from `docs/testing/headset-smoke-test.md` as NOT RUN unless a recorded session exists.
5. Summarise with exact commands and output.

## Expected outputs
- Test report using `templates/test-plan.md` results section

## Validation
- Counts reconcile: total = passed + failed + skipped + not run.
- Nothing reported passed that was not executed.

## Stop conditions
- Infrastructure failure: report evidence and stop; do not retry in a loop.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
