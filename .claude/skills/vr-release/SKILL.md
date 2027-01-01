---
name: vr-release
description: Prepare a release candidate, checklist, notes and artefact manifest. Distribution requires human approval.
argument-hint: "<version>"
disable-model-invocation: true
---

# /vr-release

Arguments: `$ARGUMENTS`

## Inputs
- Version and a passing `/vr-build` and `/vr-review`.

## Agents involved
- build-release-engineer (lead)
- vr-security-license-reviewer
- documentation-engineer

## Allowed changes
- Release docs and manifests. No tagging, publishing, uploading or distribution without explicit approval.

## Procedure
1. Complete `templates/release-checklist.md` with evidence for each gate.
2. Run the dependency and asset licence review.
3. Write release notes and rollback instructions.
4. Present the candidate and ask for approval to distribute; stop.

## Expected outputs
- Release candidate folder and manifest
- Checklist with real evidence
- Release notes

## Validation
- Every unchecked gate is stated; NOT RUN is never shown as passed.

## Stop conditions
- Any mandatory gate missing: state readiness level honestly and stop.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
