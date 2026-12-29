# Agent ownership and hand-off contract

## Report format (every subagent, concise)

1. Objective
2. Files inspected / changed
3. Decisions
4. Commands run
5. Results (PASSED / FAILED / INFRASTRUCTURE FAILURE / SKIPPED / NOT RUN)
6. Risks
7. Unresolved questions
8. Recommended next step

## Ownership

| Area | Owner (writes) | Reviewers (read only) |
|---|---|---|
| `docs/design/`, GDD | vr-game-product-designer | architect |
| `docs/decisions/`, architecture docs, asmdef layout | unity-vr-architect | code reviewer |
| `UnityProject/Assets/_Project/Scripts/Gameplay/**` | unity-gameplay-engineer | code reviewer |
| `.../Scripts/XR/**`, input actions, XR rig | unity-xr-interaction-engineer | code reviewer, architect |
| `.../Scripts/UI/**`, audio | unity-ui-audio-engineer | code reviewer |
| Materials, import settings, art conventions | unity-art-technical-artist | security-license reviewer |
| `**/Tests/**`, test scripts | unity-test-automation-engineer | code reviewer |
| Profiling reports, budgets | vr-performance-engineer | architect |
| Build scripts, release docs | build-release-engineer | security-license reviewer |
| `docs/**` (except those above) | documentation-engineer | any |
| Reviews | unity-code-reviewer, vr-security-license-reviewer (never edit code) | |

## Rules

- Only the owner edits an area. Others request changes through the Orchestrator.
- Shared files (`CLAUDE.md`, `.claude/settings.json`, `docs/implementation-status.md`, asmdefs, ProjectSettings) are edited by the Orchestrator only, sequentially.
- An implementer never approves its own work. Independent review is by a reviewer agent that did not write the change.
- The Orchestrator resolves conflicts and owns final acceptance and reporting.
- Subagents do not run arbitrary shell. Only the test and build agents have shell tools, and they use documented scripts.
