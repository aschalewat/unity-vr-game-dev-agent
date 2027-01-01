---
name: vr-architecture
description: Create architecture, scene map, component map, package plan and ADRs.
argument-hint: "<scope or feature>"
disable-model-invocation: true
---

# /vr-architecture

Arguments: `$ARGUMENTS`

## Inputs
- Approved GDD or feature requirements. Installed Unity version if known.

## Agents involved
- unity-vr-architect (lead)
- vr-security-license-reviewer (package plan)
- unity-code-reviewer (read-only critique)

## Allowed changes
- `docs/architecture/**` and `docs/decisions/NNNN-*.md`. Do not edit `manifest.json`.

## Procedure
1. Read requirements, `Packages/manifest.json` if present, and existing ADRs.
2. Define asmdefs, namespaces, scene map, prefab strategy, event flow, input maps, XR rig and budgets.
3. List proposed packages with version, source and licence; mark versions UNVERIFIED unless read from an installed manifest or official source.
4. Write ADRs for each significant decision.
5. Have the reviewers critique; resolve or record findings.

## Expected outputs
- Architecture doc
- Scene and component map
- Package plan
- ADRs

## Validation
- Every package has source and licence recorded or flagged unknown.
- PC VR and any future Quest profile are separated.

## Stop conditions
- A package needs human approval: stop and ask.
- Unity not installed and version-specific facts needed: record UNVERIFIED and continue only on safe defaults.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
