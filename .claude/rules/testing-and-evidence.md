---
paths:
  - "UnityProject/**/Tests/**"
  - "scripts/**"
  - "docs/testing/**"
---
# Testing and test evidence

- Use Unity Test Framework. Edit Mode for pure logic, Play Mode for lifecycle, physics and scene wiring.
- Separate tests that run headless from tests that need a headset. Headset tests live in a manual checklist (`docs/testing/headset-smoke-test.md`).
- Report each result as PASSED, FAILED, INFRASTRUCTURE FAILURE, SKIPPED or NOT RUN, with the exact command and the real output summary. Never report headset tests as passed without a real device session recorded with date, headset, runtime version and tester.
- Batch-mode commands must read the Unity editor path from an environment variable or script parameter, never a fixed install directory.
- A test must fail when the behaviour is broken. Do not weaken or delete a test to make it pass; report it.
- New gameplay logic ships with Edit Mode tests where logic is separable from Unity objects.
- Cloud CI cannot run a VR headset test. Say so.
