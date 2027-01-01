# GDD to technical architecture

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Approved GDD at {{gdd_path}}. Unity version: {{unity_version_or_UNVERIFIED}}. Existing manifest: {{path_or_none}}.

## Objective
Define asmdefs, scene map, component map, input actions, XR rig, performance budgets, package plan and ADRs.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- PC VR profile only; keep Quest separate.
- Do not edit `manifest.json`.

## Expected artefacts
- `docs/architecture/unity-vr-architecture.md`
- ADRs in `docs/decisions/`
- Package proposal with source and licence

## Acceptance criteria
- Every GDD feature maps to a component or scene.
- Packages have source, licence and version provenance or are flagged UNVERIFIED.

## Evidence required
- Files read for versions; list of UNVERIFIED items.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
