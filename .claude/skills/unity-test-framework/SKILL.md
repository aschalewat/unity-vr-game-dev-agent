---
name: unity-test-framework
description: Write and run Unity Test Framework tests, including batch mode on Windows.
---

# unity-test-framework

## When to use
- Adding tests or running them from a script.

## Inputs
- Test target and `UNITY_EDITOR_PATH`.

## Procedure
1. Create `Tests/EditMode` and `Tests/PlayMode` asmdefs referencing the assembly under test and `UnityEngine.TestRunner`/`UnityEditor.TestRunner` as the installed Test Framework requires.
2. Write Edit Mode tests for pure logic; Play Mode tests for lifecycle and physics.
3. Run in batch mode, with `$env:UNITY_EDITOR_PATH` set: `& $env:UNITY_EDITOR_PATH -batchmode -nographics -projectPath UnityProject -runTests -testPlatform EditMode -testResults TestResults/editmode.xml -logFile TestResults/editmode.log`. UNVERIFIED until run against the installed Unity version; check the command-line argument names in the Unity manual for that version.
4. Exit code non-zero with no result file is INFRASTRUCTURE FAILURE; failing assertions are FAILED.
5. Parse the result XML and report counts.

## Outputs
- Tests
- Run command
- Result summary

## Validation
- Counts reconcile; no test skipped silently.

## References
- `.claude/rules/testing-and-evidence.md`
- Unity Manual and package documentation for the installed versions (open them from Package Manager, or the Unity documentation site for the exact version). Do not rely on memory of API names.
